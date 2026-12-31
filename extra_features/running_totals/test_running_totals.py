"""Running Totals: first the arithmetic by itself, then the whole feature inside a hub without the main window."""

import csv

import pytest

from extra_features.running_totals.demo_data import steady_pairs
from extra_features.running_totals.logic import add_run, average_rates
from feature_hub.hub import FeatureHub
from feature_hub.testing import make_info, make_run
from single_photon.analysis import analyze

@pytest.fixture
def hub(qtbot, tmp_path): #qtbot keeps Qt running, so signals arrive
    hub = FeatureHub(save_folder=lambda: tmp_path)
    hub.load(["running_totals"])
    yield hub
    hub.close()

@pytest.fixture
def totals(hub, qtbot): #turned on and ready
    with qtbot.waitSignal(hub.result_ready):
        assert hub.turn_on("running_totals")
    return hub.features["running_totals"]

def test_adding_does_not_change_the_old_totals():
    old = {"A": [1, 1]}
    assert add_run(old, {"A": 2, "B": 5}, 2) == {"A": [3, 3], "B": [5, 2]}
    assert old == {"A": [1, 1]}

def test_a_group_added_later_gets_the_right_average():
    totals = add_run({}, {"A": 100}, 1)
    totals = add_run(totals, {"A": 100, "A B": 10}, 1)
    assert average_rates(totals) == {"A": 100, "A B": 10} #not 5, "A B" was only counted for 1 s

def test_adds_up_runs(hub, totals, qtbot):
    hub.run_finished(make_run(run=1))
    hub.run_finished(make_run(run=2))
    qtbot.waitUntil(lambda: totals.latest["runs"] == 2)
    assert totals.latest["totals"] == {"A": 200, "B": 100, "A B": 20}

def test_start_begins_again_but_next_measurement_carries_on(hub, totals, qtbot):
    hub.run_finished(make_run())
    hub.measurement_started(make_info(measurement=2, new_file=False))
    hub.run_finished(make_run(measurement=2))
    qtbot.waitUntil(lambda: totals.latest["runs"] == 2)
    hub.measurement_started(make_info(new_file=True))
    qtbot.waitUntil(lambda: totals.latest["runs"] == 0)

def test_catches_up_when_turned_on_late(hub, qtbot):
    hub.run_finished(make_run())
    with qtbot.waitSignal(hub.result_ready):
        hub.turn_on("running_totals")
    assert hub.features["running_totals"].latest["runs"] == 1

def test_saves_its_own_file(hub, totals, qtbot):
    hub.run_finished(make_run(demo=True, save=True))
    with qtbot.waitSignal(hub.file_saved) as saved:
        hub.measurement_ended(make_info(demo=True, save=True, runs_done=1))
    name, path = saved.args
    assert "DEMO_running_totals" in path
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows[2] == {"Name": "A B", "Total Counts": "10", "Total Time(s)": "1.0", "Average Rate(counts/s)": "10.0"}

def test_remote_command(hub, totals, qtbot):
    hub.run_finished(make_run())
    qtbot.waitUntil(lambda: totals.latest["runs"] == 1)
    assert hub.remote_commands("running_totals")["totals"](None, "")["totals"]["A"] == 100

def test_demo_data_has_the_counts_it_promises():
    singles, coincidences = analyze(*steady_pairs(0.5), {"A": 1, "B": 2, "A'": 3, "B'": 4}, ["A B"], 5)
    assert singles == {"A": 500, "B": 500, "A'": 0, "B'": 0}
    assert coincidences == {"A B": 500}
