"""Saving results: names the CSV files and writes the counts file and the raw data file."""

import csv

import numpy as np

from single_photon import config
from single_photon.analysis import event_times


#Where a new CSV file goes. kind is "counts" or "detection_times", stamp is the start date and time
def new_file_path(settings, kind, stamp):
    name = f"Number_Of_Runs_{settings['runs']}_Collection_Time_{settings['seconds']:g}_Window_Time(ns)_{2*settings['window']}"
    if config.DEMO_MODE: #so fake data files can't be mixed up with real ones
        name = "DEMO_" + name
    path = config.Save_Folder / f"{name}_{kind}_{stamp}.csv"
    copy = 2
    while path.exists(): #two measurements started within a second get numbered _2, _3 etc
        path = config.Save_Folder / f"{name}_{kind}_{stamp}_{copy}.csv"
        copy += 1
    return path

#Adds one row per detection in time order to the raw data CSV 
def save_detection_times(path, measurement, run_number, times, patterns, channel_of):
    all_times, all_names, all_channels = [], [], []
    for name in config.Detectors:
        ch = channel_of[name]
        t = event_times(times, patterns, ch)
        all_times.append(t)
        all_names += [name]*len(t)
        all_channels += [ch]*len(t)
    all_times = np.concatenate(all_times)
    order = np.argsort(all_times, kind="stable")

    new_file = not path.exists()
    with open(path, "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["Measurement", "Run", "Detector", "Channel", "Time(ns)"])
        writer.writerows([measurement, run_number, all_names[i], all_channels[i], int(all_times[i])] for i in order)

#Save one line to the counts CSV. run is blank on an averaged line.
def save_counts_row(path, settings, measurement, singles, coincidences, run="", runs_averaged=1):
    s = settings
    new_file = not path.exists()
    with open(path, "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            header = ["Measurement", "Run", "Runs Averaged", "Collection_Time(s)", "Coincidence Window(s)"]
            if s["angles"]:
                header += ["A HWP Angle(deg)", "B HWP Angle(deg)"]
            writer.writerow(header + list(singles) + list(coincidences))
        values = [measurement, run, runs_averaged, s["seconds"], 2*s["window"]*1e-9]
        if s["angles"]:
            values += [s["hwp"]["A"], s["hwp"]["B"]]
        writer.writerow(values + list(singles.values()) + list(coincidences.values()))

#The average counts of a list of runs, each run being (singles, coincidences)
def average_counts(results):
    n = len(results)
    avg_singles = {name: round(sum(r[0][name] for r in results) / n, 3) for name in results[0][0]}
    avg_coincidences = {name: round(sum(r[1][name] for r in results) / n, 3) for name in results[0][1]}
    return avg_singles, avg_coincidences