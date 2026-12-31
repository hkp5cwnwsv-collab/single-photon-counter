"""Counting (analysis.py). Small made-up arrays where the right answer is known."""

import numpy as np
import pytest

from single_photon.analysis import analyze, event_times, group_coincidences, timing_histogram

CHANNELS = {"A": 1, "B": 2, "A'": 3, "B'": 4}

def test_event_time_picks_out_one_channel():
    times = np.array([10,20,30])
    patterns = np.array([0b0001, 0b0010, 0b0011])
    assert event_times(times, patterns, 1).tolist() == [10,30]
    assert event_times(times, patterns, 2).tolist() == [20,30]
    assert event_times(times, patterns, 3).tolist() == []

#parametrize runs the same test once per line, with these values 
@pytest.mark.parametrize("b_time, expected", [
    (1000, 1), #same time
    (1010, 1), #exactly on the edge counts
    (990, 1),  #the window goes both ways
    (1012, 0), #just outside
    (988, 0),  #outside
])
def test_coincidence_window_edges(b_time, expected):
    t = {"A": np.array([1000]), "B": np.array([b_time])}
    assert group_coincidences(t, ["A", "B"], 10) == expected

def test_three_fold_needs_all_three():
    t = {"A": np.array([1000,2000]), "B": np.array([1002,2002]), "B'": np.array([1004])}
    assert group_coincidences(t,["A", "B", "B'"], 5) == 1

def test_one_photon_with_two_partners_counts_once():
    t = {"A": np.array([1000]), "B": np.array([998, 1002])}
    assert group_coincidences (t, ["A", "B"], 5) == 1

def test_empty_channel_gives_zero():
    t = {"A": np.array([1000]), "B": np.array([], dtype=np.int64)}
    assert group_coincidences(t, ["A", "B"], 5) == 0

def test_analyze_uses_the_chosen_channels():
    times, patterns = np.array([100,102]), np.array([1 << 2, 1 << 1])
    singles, coincidences = analyze(times, patterns, {"A": 3, "B": 2, "A'": 1, "B'": 4}, ["A B"], 5)
    assert singles == {"A": 1, "B": 1, "A'": 0, "B'": 0}
    assert coincidences == {"A B": 1}

def test_histogram_shows_the_delay_in_the_right_bin():
    a = np.arange(1,51)*1000
    times, patterns = np.concatenate([a, a + 6]), np.concatenate([np.full(50, 1), np.full(50, 2)])
    h = timing_histogram(times, patterns, CHANNELS, "A B", 5)
    centers = (h["edges"][:-1] + h["edges"][1:])/2
    assert h["counts"].sum() == 50
    assert centers[h["counts"].argmax()] == 6