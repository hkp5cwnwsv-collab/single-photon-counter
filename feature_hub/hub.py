"""The features hub: the only thing the main window has to talk to.
It finds the features, turns them on and off, hands them the data, and turns off any that crash or fall behind."""

import copy
import datetime
import importlib
import traceback
from dataclasses import replace

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QWidget

from feature_hub.worker import FeatureWorker

MAX_WAITING = 20 #jobs a feature may have in line before hub decides it cant keep up
CHECK_EVERY = 500 #ms between checks for stuck

class FeatureHub(QObject):
    feature_changed=Signal(str) #feature name: it was turned on or off
    feature_failed = Signal(str, str) #feature name, what went wrong. The hub has already turned it off
    result_ready = Signal(str, object) #feature name, its new result
    flag_changed = Signal(str, object) #flag name, value (None = removed)
    file_saved = Signal(str, str) #feature name, path of the file it finished writing
    demo_data_changed = Signal(object) #function(seconds) to make the fake data with, None = the usual fake data
    caught_up = Signal(str) #feature name: it has used all the data it had when tell_when_caught_up was called
    _job_done = Signal(object, object) #private: brings results from a feature's thread to the main thread
    _job_failed = Signal(object, str) #brings report on what happened from a feature's thead to main thread

    #save_folder is a function that returns the folder, so it is looked up fresh for every file
    def __init__(self, save_folder, parent=None):
        super().__init__(parent)
        self.save_folder = save_folder
        self.features = {} #name: the feature object. only the ones needed in config.FEATURES
        self.problems = {} #name: why it was turned off or not loaded
        self.workers = {} #name: its thread, only while the feature is on
        self.old_workers = {} #name: its last thread, which may still be finishing a job
        self.runs = [] #every run since Start, without timestamps
        self.flags = {} #short message that any feature can read
        self.demo_preset = None #name of the chosen demo data, None = the usual
        self.measuring = False 
        self._job_done.connect(self.on_job_done)
        self._job_failed.connect(self.on_job_failed)
        self.check_timer = QTimer(self)
        self.check_timer.setInterval(CHECK_EVERY)
        self.check_timer.timeout.connect(self.check_workers)

    #------------------------------------------------------------
    #Finding features, and turning them on and off
    #------------------------------------------------------------
    #names are folder names inside package. A feature that can't load is skipped, the others still work
    def load(self, names, package="extra_features"):
        if isinstance(names, str): #("one") is only text in Python, ("one",) is a list with one name
            names = [names]
        for name in names:
            try:
                module = importlib.import_module(f"{package}.{name}.feature")
                self.features[name] = module.FEATURE(name, self)
            except Exception as e:
                traceback.print_exc()
                self.report_problem(name, f"Could not load: {type(e).__name__}: {e}")

    def is_on(self,name):
        return name in self.workers

    #returns True if it worked. If not, the reason is in problems[name]
    def turn_on(self,name):
        if self.is_on(name):
            return True
        if name not in self.features:
            self.problems[name] = self.problems.get(name, "This feature is not in this version of the app.")
            return False
        old = self.old_workers.pop(name, None)
        if old is not None:
            old.thread.join(0.5) #usually done already
            if old.thread.is_alive():
                self.old_workers[name] = old
                self.problems[name] = "Still finishing its last job. Try again in a moment."
                return False
        feature = self.features[name]
        feature.latest = None
        self.problems.pop(name, None)
        self.workers[name] = FeatureWorker(name, self._job_done.emit, self._job_failed.emit)
        self.workers[name].add(feature.on_turned_on, copy.deepcopy(self.runs))
        self.check_timer.start()
        self.feature_changed.emit(name)
        return True

    def turn_off(self, name):
        if not self.is_on(name):
            return
        worker = self.workers.pop(name)
        worker.cancel()
        self.old_workers[name] = worker
        if not self.workers:
            self.check_timer.stop()
        for flag in [f for f in self.flags if f.startswith(name + ".")]: #its messages no longer count
            self.set_flag(flag, None)
        try:
            self.features[name].on_turned_off()
        except Exception as e:
            traceback.print_exc()
            self.report_problem(name, f"{type(e).__name__}: {e}")
        self.feature_changed.emit(name)

    #turns a broken feature off and says why
    def fail(self, name, message):
        self.problems[name] = message #first, so anyone who hears it was turned off can read why
        self.turn_off(name)
        self.report_problem(name, message)
    
    def report_problem(self, name, message):
        self.problems[name] = message
        self.feature_failed.emit(name, message)

    #the feature's tab contents, made the first time it is asked for. None = it has no tab
    def widget(self, name):
        feature = self.features[name]
        if feature.widget is None:
            try:
                feature.widget = feature.create_widget()
                if feature.widget is not None:
                    for widget_name, text in feature.tooltips.items():
                        feature.widget.findChild(QWidget, widget_name).setToolTip(text)
                    if feature.latest is not None:
                        feature.show_result(feature.latest)
            except Exception as e:
                traceback.print_exc()
                feature.widget = None
                self.fail(name, f"{type(e).__name__}: {e}")
        return feature.widget

    #waits a moment so features can finish saving. Called when app closes
    def close(self, wait=2):
        self.check_timer.stop()
        for worker in self.workers.values():
            worker.finish()
        for worker in self.workers.values():
            worker.thread.join(wait)

    #------------------------------------------------------------
    #Data from the main window to the features
    #------------------------------------------------------------
    def measurement_started(self, info):
        self.measuring = True
        if info.new_file:
            self.runs = []
        self.set_flag("demo", info.demo)
        self.send_to_all("on_measurement_started", info)

    #run comes with its timestamps, when asked for
    def run_finished(self, run):
        counts_only = replace(run, timestamps=None)
        self.runs.append(copy.deepcopy(counts_only)) #a copy, so nothing that changes later can change this
        timestamps = run.timestamps
        if timestamps is not None:
            times, patterns = timestamps.times.view(), timestamps.patterns.view() #a view shares the memory, so this is quick
            times.flags.writeable = patterns.flags.writeable = False
            timestamps = replace(timestamps, times=times, patterns=patterns, channel_of=dict(timestamps.channel_of))
        for name in list(self.workers):
            data = copy.deepcopy(counts_only)
            if self.features[name].needs_timestamps:
                data = replace(data, timestamps=timestamps)
            self.send(name, "on_run", data)

    def measurement_ended(self, info):
        self.measuring = False
        self.send_to_all("on_measurement_ended", info)

    def send_to_all(self, method, info):
        for name in list(self.workers): #list(): a feature may be turned off during the loop
            self.send(name, method, copy.deepcopy(info))

    def send(self, name, method, data):
        worker = self.workers[name]
        if worker.jobs.qsize() >= MAX_WAITING:
            self.fail(name, f"It couldn't keep up: {MAX_WAITING} jobs were waiting. Try a longer collection time.")
            return
        worker.add(getattr(self.features[name], method), data)

    #------------------------------------------------------------
    #Results from the features to the rest of the app
    #------------------------------------------------------------
    #which feature a thread belongs to, None if it was turned off since (its result is ignored)
    def owner(self, worker):
        return next((name for name, w in self.workers.items() if w is worker), None)

    def on_job_done(self, worker, result):
        name = self.owner(worker)
        if name is None:
            return
        feature = self.features[name]
        feature.latest = result
        if feature.widget is not None:
            try:
                feature.show_result(result)
            except Exception as e:
                traceback.print_exc()
                self.fail(name, f"{type(e).__name__}: {e}")
                return
        self.result_ready.emit(name, result)

    def on_job_failed(self, worker, message):
        name = self.owner(worker)
        if name is not None:
            self.fail(name, message)

    def check_workers(self):
        for name, worker in list(self.workers.items()):
            limit = self.features[name].time_limit
            if worker.busy_for() > limit:
                self.fail(name, f"It got stuck: one job took longer than {limit:g} s.")

    #puts a last job in the feature's line that sends caught_up. By then its earlier results have arrived
    def tell_when_caught_up(self, name):
        def report(name):
            self.caught_up.emit(name) #no return: a returned value would count as the feature's result
        self.workers[name].add(report,name)

    #a short message for the rest of the app. Features put their own name in front: "outliers.suspicious"
    #call this from main thread only (show_result, or a button), not from an on_... method
    def set_flag(self, flag, value):
        if self.flags.get(flag) == value:
            return
        if value is None:
            del self.flags[flag]
        else:
            self.flags[flag] = value
        self.flag_changed.emit(flag, value)

    #where a feature's new CSV file goes. kind says what is in it, such as "totals"
    def new_file_path(self, name, kind, demo):
        stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        start = f"{'DEMO_' if demo else ''}{name}_{kind}_{stamp}"
        path = self.save_folder()/f"{start}.csv"
        copy_number = 2
        while path.exists():
            path = self.save_folder()/f"{start}_{copy_number}.csv"
            copy_number += 1
        return path

    #------------------------------------------------------------
    #Demo data and remote control
    #------------------------------------------------------------
    #every demo data preset, as "feature name: preset name"
    def demo_presets(self):
        return {f"{name}: {label}": make for name, feature in self.features.items() for label, make in feature.demo_presets.items()}

    #None goes back to the usual fake data
    def choose_demo_preset(self, preset):
        if self.measuring:
            raise ValueError("The demo data can't change during a measurement.")
        if preset is not None and preset not in self.demo_presets():
            raise ValueError(f"Unknown demo data '{preset}'. Options: {', '.join(self.demo_presets())}")
        self.demo_preset = preset
        self.demo_data_changed.emit(self.demo_presets().get(preset))

    #a feature's commands in the shape remote.py uses: function(client, rest)
    def remote_commands(self, name):
        feature = self.features[name]
        def ready(function):
            def command(client, rest):
                return self.guarded(name, function, feature, rest)
            command.__doc__= function.__doc__ #the help text
            return command
        return {word: ready(function) for word, function in feature.commands.items()}

    #a feature's settings in the same shape remote.py uses: (get(, set(value)))
    def remote_settings(self, name):
        feature = self.features[name]
        return {word: (lambda get=get: self.guarded(name, get, feature), lambda value, change=change: self.guarded(name, change, feature, value))
                for word, (get, change) in feature.remote_settings.items()}

    #ValueError means "you asked for something that is not allowed". Anything else is a bug, so the feature is turned off
    def guarded(self, name, function, *values):
        try:
            return function(*values)
        except ValueError:
            raise
        except Exception as e:
            traceback.print_exc()
            message = f"{type(e).__name__}: {e}"
            self.fail(name, message)
            raise ValueError(f"{name} was turned off: {message}") from None
        