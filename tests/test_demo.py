"""Demo mode (demo.py): the fake data has to look like the TDC1's, and contain the photon pairs it promises."""

import numpy as np

from extra_features.demo_mode import demo
from single_photon.analysis import analyze, timing_histogram

CHANNELS = {"A": 1, "B": 2, "A'": 3, "B'": 4}

def test_looks_like_tdc1_data():
    times, patterns = demo.fake_timestamps(0.5)
    assert times.dtype == patterns.dtype == np.int64
    assert len(times) == len(patterns)
    assert (np.diff(times) >= 0).all() #in time order
    assert (times % 2 == 0).all() #2 ns steps
    assert set(patterns.tolist()) == {1, 2, 4, 8} #one bit per channel

#The data is random, so this checks a range and not an exact number. The limits are far wider than chance ever reaches
def test_rates_match_the_settings():
    times, patterns = demo.fake_timestamps(1)
    singles, coincidences = analyze(times, patterns, CHANNELS, ["A B", "A B'"], 5)
    assert 22000 < singles["A"] < 24800 #20,000 background + 3,000 + 400 from pairs
    assert 2600 < coincidences["A B"] < 3400
    assert 250 < coincidences["A B'"] < 600

def test_arrival_time_peak_is_at_the_demo_delay():
    times, patterns = demo.fake_timestamps(1)
    h = timing_histogram(times, patterns, CHANNELS, "A B", 5)
    centers = (h["edges"][:-1] + h["edges"][1:]) / 2
    assert abs(centers[h["counts"].argmax()] - demo.DEMO_DELAY_NS) <= 2 #within one bin
