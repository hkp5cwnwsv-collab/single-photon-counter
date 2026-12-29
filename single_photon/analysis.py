"""Counting: splits the TDC1's data by channel, counts singles and coincidences,
and makes the arrival time histogram. Pure numpy, no Qt."""

import numpy as np

from single_photon import config
#---------------------------------------------------------------
#Time Counting
#---------------------------------------------------------------

#Takes device data and partitions it by channel
def event_times(times, patterns, channel):
    return np.sort(times[(patterns & (1 << (channel - 1))) != 0])

#group is a list with names of detectors, group_coincidences finds the coincidences of any chosen group
def group_coincidences(t, group, window_ns):
    ref = t[group[0]]
    hit = np.ones(len(ref), dtype=bool)
    for name in group[1:]:
        other = t[name]
        if len(other) == 0:
            return 0
        lo = np.searchsorted(other, ref-window_ns, side="left")
        hi = np.searchsorted(other, ref + window_ns, side="right")
        hit &= hi > lo
    return int(np.count_nonzero(hit))

#groups are coincidence pairs(ex: A B'), the same groups are used to name plots and in exporting CSV
def analyze(times, patterns, channel_of, groups, window_ns):
    t = {name: event_times(times, patterns, ch) for name, ch in channel_of.items()}
    singles = {name: len(t[name]) for name in config.Detectors}
    coincidences = {g: group_coincidences(t, g.split(), window_ns) for g in groups}
    return singles, coincidences

#Histogram showing 2nd detector(B) time minus 1st detector(A) time for event pairs within a few windows
def timing_histogram(times, patterns, channel_of, group, window_ns):
    first, second = group.split()[:2]
    t1 = event_times(times, patterns, channel_of[first])
    t2 = event_times(times, patterns, channel_of[second])
    span = max(40, 4 * window_ns)
    edges = np.arange(-span - 1, span + 2, 2)    #2 ns bins, centred on the 2 ns steps of time tagger
    lo = np.searchsorted(t2, t1 - span, side="left")
    hi = np.searchsorted(t2, t1 + span, side="right")
    n = hi - lo #same idea as event times  
    total = int(n.sum())
    if total == 0:
        return {"edges": edges, "counts": np.zeros(len(edges) - 1), "pair": (first, second)}
    partner = np.repeat(lo, n) + (np.arange(total) - np.repeat(np.cumsum(n) - n, n))
    differences = t2[partner] - np.repeat(t1, n)
    counts, _ = np.histogram(differences, bins=edges)
    return {"edges": edges, "counts": counts, "pair": (first, second)}