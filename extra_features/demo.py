"""Fake timestamp data for demo mode, shaped exactly like the TDC1's.
Turn demo mode on or off with DEMO_MODE in config.py."""
import numpy as np

DEMO_BACKGROUND_RATE = 20000 #random counts per second on each channel
DEMO_PAIRS = {(1, 2): 3000, (3, 4): 3000, (1, 4): 400, (3, 2): 400} #(channel, channel): photon pairs per second
DEMO_DELAY_NS = 2 #extra cable delay on the second channel of each pair (shows up in the arrival time plot)
DEMO_JITTER_NS = 1 #timing spread of the pairs

#Makes data shaped exactly like the timestamp unit's: event times in ns and channel patterns, in time order
def fake_timestamps(seconds):
    rng = np.random.default_rng()
    duration = seconds * 1e9 #in ns
    times, patterns = [], []
    for channel in (1, 2, 3, 4): #random background on every channel
        n = rng.poisson(DEMO_BACKGROUND_RATE * seconds)
        times.append(rng.uniform(0, duration, n))
        patterns.append(np.full(n, 1 << (channel - 1)))
    for (first, second), rate in DEMO_PAIRS.items(): #photon pairs: one detection on each channel at nearly the same time
        n = rng.poisson(rate * seconds)
        t = rng.uniform(0, duration, n)
        times += [t, t + DEMO_DELAY_NS + rng.normal(0, DEMO_JITTER_NS, n)]
        patterns += [np.full(n, 1 << (first - 1)), np.full(n, 1 << (second - 1))]
    times = np.concatenate(times)
    patterns = np.concatenate(patterns)
    order = np.argsort(times) #the real unit sends events in time order
    times = (times[order] // 2 * 2).astype(np.int64) #round down to the unit's 2 ns steps
    return times, patterns[order].astype(np.int64)