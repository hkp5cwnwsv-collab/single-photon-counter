import json
import os
import secrets

from PySide6.QtCore import QTimer
from PySide6.QtNetwork import QHostAddress, QTcpServer
from PySide6.QtWidgets import QLabel

from single_photon import config
from single_photon.analysis import timing_histogram
from extra_features.automation.controls import CHANGE_WHILE_RUNNING, CONTROLS, get_control, set_control

WAIT = object() #command returns this when reply comes later 

#a command that can't be done send message back to sending program
class RemoteError(Exception):
    pass

#------------------------------------------------------------
#Remote Control (part of the main window; MainWindow inherits these methods)
#------------------------------------------------------------
class RemoteMixin:
    #starts listening for programs, gets called once at end of MainWindow.__init__
    def start_remote(self):
        self.remote_quiet = False #Trie when remote command runs so popups become text
        self.remote_problems = []
        self.remote_server = None
        self.remote_buffers = {} #connected program texts
        self.remote_trusted = set() #programs that send right token
        self.remote_waiting_finish = [] #prog wait for measurement end
        self.remote_waiting_run = [] #prog wait for run end
        self.feature_commands = {} #commands added by features, such as {"fourier.analyze": function}
        self.feature_controls = {} #settings added by features, such as {"fourier.window": (get, set)}
        self.feature_files = {} #last files each feature saved
        self.remote_waiting_feature = [] ##(prog, feature name): prog waits until the feature has used all its data
        if not config.REMOTE_ENABLED:
            return
        server = QTcpServer(self)
        if not server.listen(QHostAddress(QHostAddress.SpecialAddress.LocalHost), config.REMOTE_PORT):
            self.statusBar().showMessage(f"Remote control is off: port {config.REMOTE_PORT} is already in use. Is the app open twice?")
            return
        try:
            self.remote_token = self.make_remote_token()
        except OSError as e:
            server.close()
            self.statusBar().showMessage(f"Remote control is off: couldn't write the token file: {e}")
            return
        server.newConnection.connect(self.on_remote_connection)
        self.remote_server = server
        label = QLabel(f"Remote: port {config.REMOTE_PORT}")
        label.setToolTip("Other programs on this computer can control the app through this port.\nSee automation/README.md.")
        label.setStyleSheet("color: #666666; padding: 2px 8px;")
        self.statusBar().addPermanentWidget(label)
        hub = getattr(self, "hub", None) #None if command does not work
        if hub is not None:
            hub.feature_changed.connect(self.on_remote_feature_changed)
            hub.caught_up.connect(self.on_remote_feature_caught_up)
            hub.file_saved.connect(self.feature_files.__setitem__) #same as feature_files[name] = path

    #makes a new rand token and saves it where only this user's programs can read it
    def make_remote_token(self):
        token = secrets.token_hex(16) #32 random char
        config.REMOTE_TOKEN_FILE.unlink(missing_ok=True) #so the new file gets the permissions below
        file = os.open(config.REMOTE_TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600) #0o600 = only the owner can read or write
        with os.fdopen(file, "w") as f:
            f.write(token)
        return token

    #adds one feature's commands and settings, call it when the feature is turned on
    #commands: {"analyze": function(client, rest)}   settings: {"window": (get(), set(value))}
    def add_remote_feature(self, feature, commands=None, settings=None):
        self.remove_remote_feature(feature) #turning feature on twice is fine
        for name, function in (commands or {}).items():
            self.feature_commands[f"{feature}.{name}".lower()] = function
        for name, get_and_set in (settings or {}).items():
            self.feature_controls[f"{feature}.{name}"] = get_and_set

    #takes them away again, call it when feature is turned off
    def remove_remote_feature(self, feature):
        for names in (self.feature_commands, self.feature_controls):
            for name in [n for n in names if n.lower().startswith(f"{feature}.".lower())]:
                del names[name]

    #the hub turned a feature on or off (also after crash), so its commands appear/disappear
    def on_remote_feature_changed(self, name):
        if self.hub.is_on(name):
            self.add_remote_feature(name, self.hub.remote_commands(name), self.hub.remote_settings(name))
            return
        self.remove_remote_feature(name)
        self.answer_waiting_feature(name, {"ok": False, "error": f"{name} was turned off. {self.hub.problems.get(name, '')}".strip()})

    #the hub says a feature has used all the data it was given
    def on_remote_feature_caught_up(self,name):
        self.answer_waiting_feature(name, {"ok": True, "feature":name, "last_file": self.feature_files.get(name)})

    #replies to every prog waiting for this feature
    def answer_waiting_feature(self, name, reply):
        waiting, self.remote_waiting_feature = self.remote_waiting_feature, []
        for client, wanted in waiting:
            if wanted == name:
                self.remote_reply(client, reply)
            else:
                self.remote_waiting_feature.append((client,wanted))

    #the hub, or an error if this version of the app doesn't have one
    def remote_hub(self):
        if getattr(self, "hub", None) is None:
            raise RemoteError("This version of the app has no extra features.")
        return self.hub

    #Stop listening and disconnect all prog, called on window close
    def stop_remote(self):
        if self.remote_server is not None:
            self.remote_server.close()
            self.remote_server = None
        for client in list(self.remote_buffers):
            client.disconnectFromHost()

    #a prog connected
    def on_remote_connection(self):
        while self.remote_server.hasPendingConnections():
            client = self.remote_server.nextPendingConnection()
            self.remote_buffers[client] = b""
            client.readyRead.connect(lambda c=client: self.on_remote_data(c))
            client.disconnected.connect(lambda c=client: self.on_remote_gone(c))

    #prog disconnected 
    def on_remote_gone(self, client):
        self.remote_buffers.pop(client, None)
        self.remote_trusted.discard(client)
        for waiting in (self.remote_waiting_finish, self.remote_waiting_run):
            if client in waiting:
                waiting.remove(client)
        self.remote_waiting_feature = [(c, name) for c, name in self.remote_waiting_feature if c is not client]
        client.deleteLater()

    #text arrived, run every complete line as command
    def on_remote_data(self, client):
        if client not in self.remote_buffers:
            return
        self.remote_buffers[client] += bytes(client.readAll())
        while b"\n" in self.remote_buffers.get(client, b""):
            line, self.remote_buffers[client] = self.remote_buffers[client].split(b"\n", 1)
            text = line.decode("utf-8", errors="replace").strip()
            if text and client not in self.remote_trusted: #first line has to be the token 
                self.check_remote_token(client,text)
            elif text:
                reply = self.run_remote_command(client,text)
                if reply is not WAIT:
                    self.remote_reply(client,reply)
   
    #right token: trust this prog. Anything else, says why denied and hang up
    def check_remote_token(self, client, text):
        if secrets.compare_digest(text.encode("utf-8"), f"token {self.remote_token}".encode("utf-8")): #with == can stop at first wrong letter
            self.remote_trusted.add(client)
            self.remote_reply(client, {"ok": True})
            return
        self.remote_reply(client, {"ok": False, "error": "Wrong or missing token. The first line must be: token <text in the token file>"})
        self.remote_buffers.pop(client) #forget the rest so it does not run
        client.disconnectFromHost()
    
    #sends a JSON line back
    def remote_reply(self, client, reply):
        if client in self.remote_buffers: #still connected
            client.write((json.dumps(reply) + "\n").encode("utf-8"))

    #runs one command and returns reply. "word rest of line" runs method remote_cmd_word(rest)
    def run_remote_command(self, client, text):
        word, _, rest = text.partition(" ")
        method = getattr(self, "remote_cmd_" + word.lower(), None) or self.feature_commands.get(word.lower())
        if method is None:
            return {"ok": False, "error": f"Unknown command '{word}'. Send help for the list of commands."}
        self.remote_quiet = True #problem goes back to program not pop up
        self.remote_problems = []
        try:
            result = method(client, rest.strip())
        except (RemoteError, ValueError) as e:
            return {"ok": False, "error": str(e)}
        except Exception as e: #omg you found a bug
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}
        finally:
            self.remote_quiet = False
        if result is WAIT:
            return WAIT
        return {"ok": True, **(result or {})}

    #----------------------
    #Hooks: main_window.py calls these when a run or a measurement ends
    #----------------------
    def remote_run_ended(self, run_number):
        waiting, self.remote_waiting_run = self.remote_waiting_run, []
        for client in waiting:
            self.remote_reply(client, {"ok": True, **self.remote_counts()})

    def remote_measurement_ended(self):
        waiting, self.remote_waiting_finish = self.remote_waiting_finish, []
        for client in waiting:
            self.remote_reply(client, {"ok": True, **self.remote_summary()})
        for client in self.remote_waiting_run: #no more runs coming
            self.remote_reply(client, {"ok": False, "error": "The measurement ended before another run finished."})
        self.remote_waiting_run = []

    #----------------------
    #What some replies contain
    #----------------------
    def remote_counts(self): #counts and rate of last finished run
        if not self.last_results:
            raise RemoteError("No data yet. Take a measurement first.")
        seconds = self.last_seconds
        singles, coincidences = self.last_results["singles"], self.last_results["coincidences"]
        measurement, run = self.last_run #not run_number, which may be next run already
        return {"measurement": measurement, "run": run, "seconds": seconds,
                "singles": singles, "coincidences": coincidences,
                "singles_rate": {k: v / seconds for k, v in singles.items()},
                "coincidences_rate": {k: v / seconds for k, v in coincidences.items()}}

    def remote_summary(self): #how last measurement went
        s = self.settings or {}
        return {"measurement": self.measurement_number, "runs_done": self.run_number, "error": self.error_message,
                "counts_file": str(self.csv_path) if s.get("save") and self.csv_path else None,
                "raw_data_file": str(self.times_path) if s.get("save_times") and self.times_path else None}

    #starts a measurement and reports if it could not
    def remote_begin(self, new_file):
        if self.running:
            raise RemoteError("A measurement is already running. Send wait_finished or stop first.")
        self.start_measurement(new_file=new_file)
        if not self.running:
            raise RemoteError(" ".join(self.remote_problems) or "The measurement didn't start.")
        return {"measurement": self.measurement_number}

    #----------------------
    #Commands. Each one is a method named remote_cmd_<command>; its docstring is its help text
    #----------------------
    def remote_cmd_help(self, client, rest):
        """help: lists the commands"""
        commands = [getattr(self, name).__doc__.strip() for name in sorted(dir(self)) if name.startswith("remote_cmd_")]
        commands += [name.partition(".")[0] + "." + (function.__doc__ or name.partition(".")[2]).strip() for name, function in sorted(self.feature_commands.items())]
        return {"commands": commands, "settings": [*CONTROLS, *self.feature_controls]}

    def remote_cmd_ping(self, client,rest):
        """ping: checks the connection (replies with pong)"""
        return {"reply": "pong"}

    def remote_cmd_get(self, client, rest):
        """get [name]: one setting's value, or every setting if no name is given"""
        if rest:
            return{"name": rest, "value": get_control(self, rest)}
        return {"settings": {name: get_control(self, name) for name in [*CONTROLS, *self.feature_controls]}}

    def remote_cmd_set(self,client, rest):
        """set name value: changes a setting, e.g. set a_hwp_angle 22.5, set groups bell, set save_coincidences true """
        name, _, value_text = rest.partition(" ")
        if not name or not value_text.strip():
            raise RemoteError("Use: set name value")
        try:
            value = json.loads(value_text) #numbers, true/false, "text", ["lists"]
        except ValueError:
            value = value_text.strip() #plain words such as NIM or bell
        if self.running and name in CONTROLS and name not in CHANGE_WHILE_RUNNING: #a feature's set() decides for itself
            raise RemoteError (f"{name} can't change during a measurement. Send wait_finished or stop first.") 
        set_control(self, name, value)
        return {"name": name, "value": get_control(self, name)}

    def remote_cmd_start(self, client, rest):
        """start: starts a new measurement in new CSV files (like the Start button)"""
        return self.remote_begin(new_file=True)

    def remote_cmd_next_measurement(self, client, rest):
        """next_measurement: starts a measurement added to the current CSV files (like Next Measurement)"""
        return self.remote_begin(new_file=False)

    def remote_cmd_stop(self, client, rest):
        """stop: ends the measurement after the current run (like the Stop button)"""
        was_running = self.running
        self.stop()
        return {"stopping": was_running}

    def remote_cmd_status(self, client, rest):
        """status: whether a measurement is running, and how far along it is"""
        reply = {"running": self.running, "measurement": self.measurement_number, "run": self.run_number}
        if self.running:
            s = self.settings
            reply["runs"] = "continuous" if s["continuous"] else s["runs"]
            reply["stopping"] = bool(self.acquisition and self.acquisition.stop_requested)
        reply["last_error"] = self.error_message
        return reply

    def remote_cmd_wait_finished(self, client, rest):
        """wait_finished: replies when the measurement ends (straight away if none is running)"""
        if not self.running:
            return self.remote_summary()
        self.remote_waiting_finish.append(client)
        return WAIT

    def remote_cmd_wait_run(self, client, rest):
        """wait_run: replies with the counts when the next run ends"""
        if not self.running:
            raise RemoteError("No measurement is running.")
        self.remote_waiting_run.append(client)
        return WAIT

    def remote_cmd_last_counts(self, client, rest):
        """last_counts: singles and coincidences (counts and per second) from the last run"""
        return self.remote_counts()

    def remote_cmd_histogram(self, client, rest):
        """histogram: the arrival time histogram of the last run (bin centers in ns, and counts)"""
        if self.last_data is None:
            raise RemoteError("No data yet. Take a measurement first.")
        times, patterns, channel_of = self.last_data
        window = self.settings["window"] if self.running else self.ui.TimingWindowSpinBox.value()
        h = timing_histogram(times, patterns, channel_of, self.timing_pair, window)
        centers = (h["edges"][:-1] + 1).tolist()
        return {"pair": self.timing_pair, "dt_ns": centers, "counts": [int(c) for c in h["counts"]]}

    def remote_cmd_features(self, client, rest):
        """features: the extra features in this version of the app, whether each is on, and anything that went wrong"""
        hub = self.remote_hub()
        return {"features": {name: {"title": feature.title, "on": hub.is_on(name), "last_file": self.feature_files.get(name)}
                             for name, feature in hub.features.items()}, "problems": dict(hub.problems)}

    def remote_cmd_feature_on(self, client, rest):
        """feature_on name: turns an extra feature on, which adds its commands and settings"""
        hub, name = self.remote_hub(), rest.lower()
        if not hub.turn_on(name):
            raise RemoteError(hub.problems[name])
        return {"feature": name, "on": True}

    def remote_cmd_feature_off(self, client, rest):
        """feature_off name: turns an extra feature off"""
        hub, name = self.remote_hub(), rest.lower()
        if name not in hub.features:
            raise RemoteError(f"There is no feature called '{rest}'. Send features for the list.")
        hub.turn_off(name)
        return {"feature": name, "on": False}

    def remote_cmd_wait_feature(self, client, rest):
        """wait_feature name: replies when a feature has used all the data it was given, with the last file it saved"""
        hub, name = self.remote_hub(), rest.lower()
        if not hub.is_on(name):
            raise RemoteError(f"'{rest}' isn't on. Send feature_on {rest} first.")
        self.remote_waiting_feature.append((client, name))
        hub.tell_when_caught_up(name)
        return WAIT
    
    def remote_cmd_quit(self, client, rest):
        """quit: closes the app (after the current run, if one is running)"""
        QTimer.singleShot(100, self.close) #after this reply has been sent
        return {"closing": True}

