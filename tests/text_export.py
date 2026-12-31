"""Saving files (export.py). Files go to a temporary folder."""

import csv
import numpy as np

from single_photon import config
from single_photon.export import average_counts, new_file_path, save_counts_row, save_detection_times

SETTINGS = {"seconds": 1.0, "window": 5, "runs": 2, "angles": False, "hwp": None}
SINGLES = {"A": 10, "B": 20, "A'": 30, "B'": 40}

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f)) #one dictionary per row, using the header for the names

def test_counts_row_lands_under_the_right_headers(tmp_path):
    path = tmp_path/"counts.csv"
    save_counts_row(path, SETTINGS, 1, SINGLES, {"A B": 5, "A B'": 6}, run=3)
    row = read(path)[0]
    assert (row["Measurement"], row["Run"], row["Runs Averaged"]) == ("1", "3", "1")
    assert (row["A"], row["B"], row["A'"], row["B'"]) == ("10", "20", "30", "40")
    assert (row["A B"], row["A B'"]) == ("5", "6")
    assert float(row["Coincidence Window(s)"]) == 10e-9

def test_angles_are_saved_when_asked(tmp_path):
    path = tmp_path/"counts.csv"
    save_counts_row(path, {**SETTINGS, "angles": True, "hwp": {"A": 22.5, "B": -45.0}}, 1, SINGLES, {"A B": 5})
    row = read(path)[0]
    assert (row["A HWP Angle(deg)"], row["B HWP Angle(deg)"], row["A"], row["A B"]) == ("22.5", "-45.0", "10", "5")

def test_header_is_written_once(tmp_path):
    path = tmp_path/"counts.csv"
    for run in (1,2,3):
        save_counts_row(path, SETTINGS, 1, SINGLES, {"A B": 5}, run=run)
    assert [row["Run"] for row in read(path)] == ["1", "2", "3"]

def test_same_second_gets_a_new_file(): #if run time <1 s and you request more than 1 start in a sec
    first = new_file_path(SETTINGS, "counts", "2026-12-30_10-00-00") 
    first.touch()
    second = new_file_path(SETTINGS, "counts", "2026-12-30_10-00-00")
    assert first != second

def test_demo_files_are_marked(monkeypatch):
    assert new_file_path(SETTINGS, "counts", "stamp").name.startswith("DEMO_")
    monkeypatch.setattr(config, "DEMO_MODE", False)
    assert not new_file_path(SETTINGS, "counts", "stamp").name.startswith("DEMO_")

def test_raw_data_is_in_time_order_with_the_right_detector(tmp_path):
    path = tmp_path/"counts.csv"
    save_detection_times(path, 1, 1, np.array([10, 20, 30]), np.array([2, 1, 2]), {"A": 1, "B": 2, "A'": 3, "B'": 4})
    assert [(row["Detector"], row["Time(ns)"]) for row in read(path)] == [("B", "10"), ("A", "20"), ("B", "30")]

def test_average():
    runs = [({"A": 10}, {"A B": 1}), ({"A": 20}, {"A B": 2})]
    assert average_counts(runs) == ({"A": 15}, {"A B": 1.5})
