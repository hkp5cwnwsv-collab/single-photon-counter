"""The arithmetic for Running Totals. No Qt and no hub in here, so it is easy to test and to reuse."""

import csv

#totals is {name: [counts, seconds]}. Returns a new one with this run added, the old one is not changed
def add_run(totals, counts, seconds):
    new = {name: list(pair) for name, pair in totals.items()}
    for name, count in counts.items():
        pair = new.setdefault(name, [0,0])
        pair[0] += count
        pair[1] += seconds #kept per name, because a group added later was counted for less time
    return new

def average_rates(totals):
    return {name: counts/seconds for name, (counts, seconds) in totals.items()}

#writes the whole file again each time, so it always holds the latest totals
def save_totals(path, totals):
    rates = average_rates(totals)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Total Counts", "Total Time(s)", "Average Rate(counts/s)"])
        for name, (counts, seconds) in totals.items():
            writer.writerow([name, counts, round(seconds, 6), round(rates[name], 3)])
            