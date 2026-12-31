"""The main window, used the way a person would: set the boxes, press the buttons, look at the result."""

import csv

import pytest

from extra_features.automation.controls import CONTROLS, get_control
from single_photon import config, hardware

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def test_starts_with_g2_groups(window):
    assert set(window.selected_groups) == set(config.G2CoincidenceGroups)

def test_every_setting_has_a_widget(window): #catches a widget renamed in Designer
    for name in CONTROLS:
        get_control(window, name)

def test_known_photons_reach_the_window_and_the_file(window, measure, known_photons): #the whole app, start to finish
    window.ui.CoincidencesCheckBox.setChecked(True)
    measure()
    assert window.last_results["singles"] == {"A": 4, "B": 3, "A'": 0, "B'": 1}
    assert window.last_results["coincidences"] == {"A B": 2, "A B'": 1, "B B'": 1, "A B B'": 1}
    assert window.singles_tiles["B"].value.text() == "30.0" #3 counts in 0.1 s
    row = read(window.csv_path)[0]
    assert [row[name] for name in ("A", "B", "A'", "B'", "A B", "A B'", "B B'", "A B B'")] == ["4", "3", "0", "1", "2", "1", "1", "1"]

def test_takes_every_run_then_unlocks(window, measure):
    window.ui.RunsSpinBox.setValue(3)
    window.ui.StartPushButton.click()
    assert not window.ui.ParametersPannel.isEnabled() #locked while running
    assert window.ui.StopPushButton.isEnabled()
    measure() #already running, so this only waits
    assert len(window.history) == 3
    assert window.ui.StartPushButton.isEnabled()
    assert not window.ui.StopPushButton.isEnabled()

def test_stop_ends_a_continuous_measurement(window, measure, qtbot):
    window.ui.RepeatContinouslyCheckBox.setChecked(True)
    window.ui.StartPushButton.click()
    qtbot.waitUntil(lambda: len(window.history) >= 2, timeout=10000)
    measure("StopPushButton")
    assert not window.running

def test_next_measurement_adds_to_the_same_file(window, measure):
    window.ui.CoincidencesCheckBox.setChecked(True)
    window.ui.RunsSpinBox.setValue(2)
    measure()
    measure("NextMeasurementPushButton")
    assert [(row["Measurement"], row["Run"]) for row in read(window.csv_path)] == [("1", "1"), ("1", "2"), ("2", "1"), ("2", "2")]

def test_next_measurement_refuses_changed_groups(window, measure, popups):
    window.ui.CoincidencesCheckBox.setChecked(True)
    measure()
    window.ui.BellStatePushButton.click()
    measure("NextMeasurementPushButton")
    assert "would not line up" in popups[0]
    assert len(read(window.csv_path)) == 1

def test_averaging_saves_one_row(window, measure, known_photons):
    window.ui.CoincidencesCheckBox.setChecked(True)
    window.ui.AverageRunsCheckBox.setChecked(True)
    window.ui.RunsSpinBox.setValue(3)
    measure()
    rows = read(window.csv_path)
    assert len(rows) == 1
    assert (rows[0]["Run"], rows[0]["Runs Averaged"], rows[0]["A"]) == ("", "3", "4.0")

def test_no_groups_selected_shows_a_message(window, measure, popups):
    window.ui.CoincidenceGroupsSelectionPannel.clearSelection()
    measure()
    assert popups == ["Select at least one coincidence group."]

def test_changing_groups_recounts_the_last_run(window, measure, known_photons):
    measure()
    window.ui.BellStatePushButton.click()
    assert window.last_results["coincidences"] == {"A B": 2, "A B'": 1, "A' B": 0, "A' B'": 0}

@pytest.mark.parametrize("graph", ["BarChart", "LineChart"])
def test_both_chart_types_draw(window, measure, graph):
    window.ui.GraphTypeComboBox.setCurrentText(graph)
    measure()
    measure("NextMeasurementPushButton")
    for pair in config.TimingPairs:
        window.set_timing_pair(pair)
    assert len(window.coinc_plot.getPlotItem().legend.items) == 4

def test_save_problem_is_reported(window, measure, popups, monkeypatch, tmp_path):
    monkeypatch.setattr(config, "Save_Folder", tmp_path / "missing folder")
    window.ui.CoincidencesCheckBox.setChecked(True)
    measure()
    assert "Could not save" in popups[0]
    assert window.ui.StartPushButton.isEnabled() #still usable afterwards

def test_works_again_after_a_hardware_problem(window, measure, popups, monkeypatch):
    def unplugged(seconds):
        raise RuntimeError("cable out")
    with monkeypatch.context() as m: #only broken inside this block
        m.setattr(hardware, "fake_timestamps", unplugged)
        measure()
    assert popups == ["Collection failed: cable out"]
    measure()
    assert window.error_message is None
    assert len(window.history) == 1

def test_closing_waits_for_the_run_to_finish(window, qtbot):
    window.show()
    window.ui.StartPushButton.click()
    qtbot.waitUntil(lambda: window.run_number == 1, timeout=10000) #run 1 has started
    window.close()
    assert window.isVisible() #still open, finishing the run
    qtbot.waitUntil(lambda: not window.isVisible(), timeout=10000)
    assert len(window.history) == 1 #the run wasn't lost
