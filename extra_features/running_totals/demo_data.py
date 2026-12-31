"""Fake data made for Running Totals: the same counts in every run, so the totals are easy to check by hand."""

import numpy as np

#per second: 1000 pairs on channels 1 and 2, and nothing on channels 3 and 4
def steady_pairs(seconds):
    pairs = round(1000*seconds)
    pair_times = np.arrange(pairs, dtype=np.int64)* 1_000_000 #one pair every ever millisecond, in ns
    times = np.repeat(pair_times, 2) #each time twice:once for channel 1, once for channel 2
    patterns = np.tile(np.array([1,2], dtype=np.int64), pairs) #1 = channel 1, 2 = channel 2
    return times, patterns

DEMO_PRESETS = {"Steady pairs": steady_pairs}