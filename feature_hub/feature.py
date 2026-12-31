"""What a feature is, and what the hub gives it. Every feature's class starts from Feature below.
Nothing here knows about this app, so the feature_hub folder can be copied into other projects."""

from dataclasses import dataclass

#------------------------------------------------------------
#Hub data packets
#------------------------------------------------------------
#Every detection of one run. read-only, all features share one copy 
@dataclass(frozen=True, eq=False)
class Timestamps:
    times: object #np array of detection times
    patterns: object #np array oc channel patterns, same length as times
    channel_of: dict #detector name: channel num

#One finished run
@dataclass(frozen=True, eq=False)
class RunData:
    measurement: int
    run: int
    seconds: float #collection time
    window: int #coincidence window, + or - this many ns
    singles: dict #detector name: counts
    coincidences: dict #group name: counts
    settings: dict #every input that was set when the measurement started
    demo: bool = False #True = made-up data
    source: str = "live" #"live" = just measured. Import Data will use "imported"
    timestamps: Timestamps | None = None #only used for features with needs_timestamps = True

#One measurement, sent when it starts and at the end
@dataclass(frozen=True, eq=False)
class MeasurementInfo:
    measurement: int
    new_file: bool #True = Start was pressed, False = Next Measurement
    settings: dict
    demo: bool = False
    source: str = "live"
    runs_done: int = 0 #0 when it starts
    error: str | None = None #why it stopped early, if it did

#------------------------------------------------------------
#The starting point for every feature
#------------------------------------------------------------
class Feature:
    title = "" #name shown to user, can be used on tab
    description = "" #one sentence on its function
    beck_labs = "" #which labs in Beck (2012) it helps with
    needs_timestamps = False #True = every run comes with its detection times too
    time_limit = 10 #seconds one on_... methods may take before hub disables feature to protect main UI
    tooltips = {} #widget name: hover text (tooltips.py)
    demo_presets = {} #name: function(seconds) that returns (times, patterns) (demo_data.py)
    commands = {} #word: function(feature, rest) (remote_commands.py)
    remote_settings = {} #name: (get(feature), set(feature, values)) (remote_commands.py)

    def __init__(self, name, hub):
        self.name = name #feature's folder name
        self.hub = hub
        self.widget = None #made by create_widget the first time the pop-up window asks for it
        self.latest = None #the last result a on_... methods returned

    #----------------------
    #These run in the feature's OWN THREAD, one at a time and in order. Never touch a widget here.
    #Whatever they return (except None) becomes self.latest and goes to show_result
    #----------------------
    def on_turned_on(self, past_runs): #past_runs: every run since Start, no timestamps
        pass

    def on_measurement_started(self, info):
        pass

    def on_run(self, run):
        pass

    def on_measurement_ended(self, info):
        pass

    #----------------------
    #These run in the MAIN THREAD, together with the window. Widgets are fine here, but be quick
    #----------------------
    def create_widget(self): #returns what goes in feature's tab, or None if it has no tab
        return None

    def show_result(self, result): #only called once widget exists
        pass

    def on_turned_off(self):
        pass