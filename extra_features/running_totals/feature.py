"""Running Totals: adds up the counts of every run since Start was pressed.
This is the example feature. It is small on purpose, so it can be copied to start a new one. 
Use its folder as a template for making new features"""

from extra_features.running_totals.demo_data import DEMO_PRESETS
from extra_features.running_totals.logic import add_run, average_rates, save_totals
from extra_features.running_totals.remote_commands import COMMANDS, SETTINGS
from extra_features.running_totals.tooltips import TOOLTIPS
from feature_hub.feature import Feature

class RunningTotals(Feature):
    title = "Running Totals"
    description = "Adds up the counts of every run since Start and show the average rates."
    beck_labs = "Any lab with several runs"
    tooltips = TOOLTIPS
    demo_presets = DEMO_PRESETS
    commands = COMMANDS
    remote_settings = SETTINGS

    def __init__(self, name, hub):
        super().__init__(name,hub)
        self.clear()

    def clear(self):
        self.runs=0
        self.totals = {}
        self.path = None

    def add(self, run):
        self.runs += 1
        self.totals = add_run(self.totals, {**run.singles, **run.coincidences}, run.seconds)

    #a new dictionary every time, because the main thread reads the last one while this thread makes the next
    def result(self):
        return {"runs": self.runs, "totals": {name: counts for name, (counts, seconds) in self.totals.items()},
                "average_rates": average_rates(self.totals)}

    def on_turned_on(self, past_runs): #catch up on the runs that were taken before it was turned on
        self.clear()
        for run in past_runs:
            self.add(run)
        return self.result()

    def on_measurement_started(self, info):
        if info.new_file:
            self.clear()
            return self.result()

    def on_run(self, run):
        self.add(run)
        return self.result()

    def on_measurement_ended(self, info):
        if info.settings["save"] and self.totals: #follows the main window's save checkbox
            if self.path is None:
                self.path = self.hub.new_file_path(self.name, "totals", info.demo)
            save_totals(self.path, self.totals)
            self.hub.file_saved.emit(self.name, str(self.path))

FEATURE = RunningTotals #the hub looks for this name
