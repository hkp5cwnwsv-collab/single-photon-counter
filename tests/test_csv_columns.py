"""The order of the CSV columns, compared with the README. Matters to anyone who reads the files by position."""

import csv

import numpy as np

from single_photon.export import save_counts_row, save_detection_times

SETTINGS = {"seconds": 1.0, "window": 5, "runs": 1, "angles": False, "hwp": None}
SINGLES = {"A": 10, "B": 20, "A'": 30, "B'": 40}
FIRST_COLUMNS = ["Measurement", "Run", "Runs Averaged", "Collection_Time(s)", "Coincidence Window(s)"]

def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.reader(f)) #a plain list per row, so the order is checked too

def test_counts_columns(tmp_path):
    path = tmp_path/"counts.csv"
    save_counts_row(path, SETTINGS, 1, SINGLES, {"A B": 5})
    assert read_rows(path)[0] == FIRST_COLUMNS + ["A", "B", "A'", "B'", "A B"]

def test_angle_columns_go_before_the_singles(tmp_path):
    path = tmp_path/"counts.csv"
    save_counts_row(path, {**SETTINGS, "angles": True, "hwp": {"A": 22.5, "B": -45.0}}, 1, SINGLES, {"A B": 5})
    assert read_rows(path)[0] == FIRST_COLUMNS + ["A HWP Angle(deg)", "B HWP Angle(deg)", "A", "B", "A'", "B'", "A B"]

def test_raw_data_columns(tmp_path):
    path = tmp_path / "raw.csv"
    save_detection_times(path, 1, 1, np.array([10]), np.array([1]), {"A": 1, "B": 2, "A'": 3, "B'": 4})
    assert read_rows(path) == [["Measurement", "Run", "Detector", "Channel", "Time(ns)"], ["1", "1", "A", "1", "10"]]

def test_bell_groups_are_in_table_order(window):
    window.ui.BellStatePushButton.click()
    assert window.selected_groups == ["A B", "A B'", "A' B", "A' B'"]

def test_g2_file_is_in_table_order(window, measure, known_photons): 
    window.ui.G2PushButton.click()
    window.ui.CoincidencesCheckBox.setChecked(True)
    measure()
    header, row = read_rows(window.csv_path)
    assert header[-4:] == ["A B", "A B'", "B B'", "A B B'"]
    assert row[-8:] == ["4", "3", "0", "1", "2", "1", "1", "1"] #A, B, A', B', then the four groups


