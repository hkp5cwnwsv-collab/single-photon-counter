"""Makes pretend data for testing features, so a test doesn't need the main window."""

from feature_hub.feature import MeasurementInfo, RunData

def make_run(measurement=1, run=1, seconds=1.0, singles=None, coincidences=None, demo=False, save=False, timestamps=None):
    return RunData(measurement, run, seconds, 5, singles or {"A": 100, "B": 50}, coincidences or {"A B": 10},
                   {"seconds": seconds, "window": 5, "save": save}, demo=demo, timestamps=timestamps)

def make_info(measurement=1, new_file=True, demo=False, save=False, runs_done=0, error=None):
    return MeasurementInfo(measurement, new_file, {"seconds": 1.0, "window": 5, "save": save}, demo=demo, runs_done=runs_done, error=error)
