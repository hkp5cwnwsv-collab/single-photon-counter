"""The features hub: turning features on and off, handing out data, and surviving features that go wrong."""

import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np
import pytest

from extra_features.running_totals.demo_data import steady_pairs
from feature_hub import hub as hub_module
from feature_hub.feature import Feature, Timestamps
from feature_hub.hub import FeatureHub
from feature_hub.testing import make_info, make_run
from single_photon import config
from single_photon.main_window import MainWindow

MAIN_FOLDER = Path(__file__).parent.parent

#A feature for the tests: returns each run it gets, along with the thread it was in
class Echo(Feature):
    def on_run(self, run):
        return run, threading.current_thread()

@pytest.fixture
def hub(qtbot, tmp_path):
    hub = FeatureHub(save_folder=lambda: tmp_path)
    hub.failures = []
    hub.feature_failed.connect(lambda name, message: hub.failures.append((name, message)))
    yield hub
    hub.close()

#puts a feature class straight into the hub, without a folder, and turns it on
def add(hub, feature_class, name="echo"):
    hub.features[name] = feature_class(name, hub)
    assert hub.turn_on(name)
    return hub.features[name]

#----------------------
#Finding features
#----------------------
def test_only_named_features_are_loaded(hub):
    hub.load([])
    assert hub.features == {}
    hub.load(["running_totals"])
    assert list(hub.features) == ["running_totals"]
    assert not hub.is_on("running_totals") #starts off

def test_one_name_without_a_comma_still_works(hub):
    hub.load("running_totals")
    assert list(hub.features) == ["running_totals"]

def test_a_missing_feature_does_not_stop_the_others(hub):
    hub.load(["no_such_feature", "running_totals"])
    assert list(hub.features) == ["running_totals"]
    assert "Could not load" in hub.problems["no_such_feature"]

def test_hub_does_not_import_any_feature(): #a fresh Python, because this one has already imported them
    code = "import sys, feature_hub.hub; print([m for m in sys.modules if m.startswith(('extra_features', 'single_photon'))])"
    result = subprocess.run([sys.executable, "-c", code], cwd=MAIN_FOLDER, capture_output=True, text=True, check=True)
    assert result.stdout.strip() == "[]"

#----------------------
#Handing out data
#----------------------
def test_features_work_in_their_own_thread(hub, qtbot):
    echo = add(hub, Echo)
    with qtbot.waitSignal(hub.result_ready):
        hub.run_finished(make_run())
    run, thread = echo.latest
    assert run.singles == {"A": 100, "B": 50}
    assert thread is not threading.main_thread()

def test_timestamps_only_go_to_features_that_ask(hub, qtbot):
    class NeedsTimes(Echo):
        needs_timestamps = True
    plain, wants = add(hub, Echo, "plain"), add(hub, NeedsTimes, "wants")
    times = np.array([10, 20])
    hub.run_finished(make_run(timestamps=Timestamps(times, np.array([1, 2]), {"A": 1, "B": 2})))
    qtbot.waitUntil(lambda: plain.latest is not None and wants.latest is not None)
    assert plain.latest[0].timestamps is None
    given = wants.latest[0].timestamps.times
    assert np.shares_memory(given, times) #not a second copy of a large array
    assert not given.flags.writeable and times.flags.writeable #the feature can't change it, the main window still can
    assert hub.runs[0].timestamps is None

def test_a_feature_cannot_change_another_ones_counts(hub, qtbot):
    class Vandal(Feature):
        def on_run(self, run):
            run.singles["A"] = -1
            return "done"
    add(hub, Vandal, "vandal")
    echo = add(hub, Echo)
    run = make_run()
    hub.run_finished(run)
    qtbot.waitUntil(lambda: echo.latest is not None and hub.features["vandal"].latest is not None)
    assert echo.latest[0].singles["A"] == run.singles["A"] == hub.runs[0].singles["A"] == 100

def test_turned_off_features_get_nothing(hub, qtbot):
    echo = add(hub, Echo)
    hub.turn_off("echo")
    hub.run_finished(make_run())
    qtbot.wait(50)
    assert echo.latest is None

def test_start_forgets_old_runs_and_next_measurement_keeps_them(hub):
    hub.run_finished(make_run())
    hub.measurement_started(make_info(new_file=False))
    assert len(hub.runs) == 1
    hub.measurement_started(make_info(new_file=True))
    assert hub.runs == []

#----------------------
#Features that go wrong
#----------------------
def test_a_crash_turns_off_only_that_feature(hub, qtbot):
    class Broken(Feature):
        def on_run(self, run):
            return 1 / 0
    add(hub, Broken, "broken")
    echo = add(hub, Echo)
    hub.run_finished(make_run())
    qtbot.waitUntil(lambda: not hub.is_on("broken") and echo.latest is not None)
    assert hub.failures == [("broken", "ZeroDivisionError: division by zero")]
    assert hub.is_on("echo")

def test_a_stuck_feature_is_turned_off_without_blocking(hub, qtbot):
    let_go = threading.Event()
    class Stuck(Feature):
        time_limit = 0.1
        def on_run(self, run):
            let_go.wait(10)
            return "too late"
    stuck = add(hub, Stuck, "stuck")
    before = time.monotonic()
    hub.run_finished(make_run())
    assert time.monotonic() - before < 0.1 #handing over the data didn't wait for it
    qtbot.waitUntil(lambda: hub.failures != [])
    assert "got stuck" in hub.failures[0][1]
    assert not hub.turn_on("stuck") #its old thread is still busy
    let_go.set()
    qtbot.waitUntil(lambda: hub.turn_on("stuck"))
    assert stuck.latest is None #the late result was ignored

def test_a_feature_that_falls_behind_is_turned_off(hub, qtbot, monkeypatch):
    monkeypatch.setattr(hub_module, "MAX_WAITING", 3)
    let_go = threading.Event()
    class Slow(Feature):
        def on_run(self, run):
            let_go.wait(10)
    add(hub, Slow, "slow")
    for number in range(6):
        hub.run_finished(make_run(run=number))
    let_go.set()
    assert "couldn't keep up" in hub.failures[0][1]

def test_the_reason_is_known_when_the_feature_goes_off(hub, qtbot): #remote control reads it at that moment
    class Broken(Feature):
        def on_run(self, run):
            raise RuntimeError("oops")
    add(hub, Broken, "broken")
    reasons = []
    hub.feature_changed.connect(lambda name: reasons.append(hub.problems.get(name)))
    hub.run_finished(make_run())
    qtbot.waitUntil(lambda: reasons != [])
    assert reasons == ["RuntimeError: oops"]

def test_caught_up_comes_after_the_results(hub, qtbot):
    echo = add(hub, Echo)
    for number in (1, 2, 3):
        hub.run_finished(make_run(run=number))
    with qtbot.waitSignal(hub.caught_up) as signal:
        hub.tell_when_caught_up("echo")
    assert signal.args == ["echo"]
    assert echo.latest[0].run == 3

def test_a_bad_remote_command_turns_the_feature_off(hub):
    def refuse(feature, rest):
        raise ValueError("not allowed")
    def crash(feature, rest):
        """crash: help text"""
        raise KeyError("bug")
    class Remote(Feature):
        commands = {"refuse": refuse, "crash": crash}
        remote_settings = {"limit": (lambda feature: feature.limit, lambda feature, value: setattr(feature, "limit", value))}
    add(hub, Remote, "remote")
    get, change = hub.remote_settings("remote")["limit"]
    change(3)
    assert get() == 3
    commands = hub.remote_commands("remote")
    assert commands["crash"].__doc__ == "crash: help text"
    with pytest.raises(ValueError, match="not allowed"):
        commands["refuse"](None, "")
    assert hub.is_on("remote")
    with pytest.raises(ValueError, match="was turned off"):
        commands["crash"](None, "")
    assert not hub.is_on("remote")

#----------------------
#Flags and demo data
#----------------------
def test_flags_disappear_with_their_feature(hub):
    add(hub, Echo)
    hub.set_flag("echo.suspicious", True)
    hub.set_flag("demo", True)
    hub.turn_off("echo")
    assert hub.flags == {"demo": True}

def test_demo_preset_can_be_chosen_between_measurements(hub, qtbot):
    hub.load(["running_totals"])
    with qtbot.waitSignal(hub.demo_data_changed) as chosen:
        hub.choose_demo_preset("running_totals: Steady pairs")
    assert chosen.args == [steady_pairs]
    hub.measurement_started(make_info())
    with pytest.raises(ValueError, match="during a measurement"):
        hub.choose_demo_preset(None)

#----------------------
#Together with the main window
#----------------------
@pytest.fixture
def window_with_totals(monkeypatch, request):
    monkeypatch.setattr(config, "FEATURES", ["running_totals"])
    return request.getfixturevalue("window") #made after the line above, so it sees the new setting

def test_main_window_feeds_the_hub(window_with_totals, measure, qtbot, tmp_path):
    window = window_with_totals
    window.hub.choose_demo_preset("running_totals: Steady pairs")
    window.hub.turn_on("running_totals")
    window.ui.CoincidencesCheckBox.setChecked(True)
    window.ui.RunsSpinBox.setValue(3)
    with qtbot.waitSignal(window.hub.file_saved):
        measure()
    latest = window.hub.features["running_totals"].latest
    assert latest["runs"] == 3
    assert latest["totals"]["A"] == 300 #1000 per second, 3 runs of 0.1 s
    assert window.hub.flags["demo"] is True

def test_counting_carries_on_after_a_feature_crashes(window, measure, popups, qtbot):
    class Broken(Feature):
        title = "Broken Feature"
        def on_run(self, run):
            raise RuntimeError("oops")
    add(window.hub, Broken, "broken")
    window.ui.RunsSpinBox.setValue(3)
    measure()
    qtbot.waitUntil(lambda: popups != [])
    assert len(window.history) == 3
    assert "Broken Feature" in popups[0] and "oops" in popups[0]

def test_app_works_without_any_features(monkeypatch, request):
    monkeypatch.setattr(config, "FEATURES", [])
    window = request.getfixturevalue("window")
    request.getfixturevalue("measure")()
    assert window.hub.features == {}
    assert len(window.history) == 1

def test_watermark_only_in_demo_mode(window, measure, qtbot, monkeypatch):
    measure() #drawing a chart clears the plot first, the watermark has to stay
    assert window.coinc_plot.demo_watermark.isVisibleTo(None) or window.coinc_plot.demo_watermark.scene() is not None
    monkeypatch.setattr(config, "DEMO_MODE", False)
    real = MainWindow()
    qtbot.addWidget(real)
    assert not hasattr(real.coinc_plot, "demo_watermark")

#----------------------
#Every feature folder has its standard files
#----------------------
FEATURE_FOLDERS = [path.parent for path in sorted((MAIN_FOLDER / "extra_features").glob("*/feature.py"))]

@pytest.mark.parametrize("folder", FEATURE_FOLDERS, ids=lambda folder: folder.name)
def test_feature_folder_is_complete(hub, folder):
    for name in ("__init__.py", "logic.py", "tooltips.py", "demo_data.py", "remote_commands.py", "README.md", f"test_{folder.name}.py"):
        assert (folder / name).exists(), f"{folder.name} has no {name}"
    assert folder.name == folder.name.lower() #remote commands are lowercase
    hub.load([folder.name])
    assert hub.problems == {}
    feature = hub.features[folder.name]
    assert feature.title and feature.description
