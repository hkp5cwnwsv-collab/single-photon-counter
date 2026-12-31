"""Control the Single Photon Counter app from your own Python scripts.

The app has to be open, with REMOTE_ENABLED = True in single_photon/config.py. This file only uses Python's standard library, so it works with any Python 3,
in or out of the app's virtual environment. Put it next to your script (or add this folder to the path), then:

    from photon_counter_client import PhotonCounter

    with PhotonCounter() as counter:
        counter.set("collection_time", 2.0)
        counter.start()
        result = counter.wait_finished()
        print(counter.last_counts())

Run this file by itself to type commands by hand:  python photon_counter_client.py
"""

import json
import socket
from pathlib import Path

DEFAULT_PORT = 50025 #must match REMOTE_PORT in photon_counter/config.py
TOKEN_FILE = Path.home() / ".single_photon_counter_token" #must match REMOTE_TOKEN_FILE in config
 

#raised when app says cmd did not work
class CounterError(RuntimeError):
    pass

class PhotonCounter:
    def __init__(self, host="127.0.0.1", port=DEFAULT_PORT, timeout=None):
        try:
            self.sock = socket.create_connection((host,port), timeout=5)
        except OSError:
            raise CounterError(f"Couldn't connect on port {port}. Is the Single Photon Counter app open, with REMOTE_ENABLED = True in config.py?") from None
        self.sock.settimeout(timeout) #None = wait as long as it takes
        self.reader = self.sock.makefile("r", encoding="utf-8", newline="\n")
        try:
            token = TOKEN_FILE.read_text().strip()
        except OSError:
            self.close()
            raise CounterError(f"Couldn't read the token file {TOKEN_FILE}. Is the app running as the same user as this script?") from None
        try:
            self.command(f"token {token}") #the app only listens if prog sends this first
        except CounterError:
            self.close()
            raise

    #sends one command line and returns the app's reply as a dictionary (without "ok")
    def command(self, text):
        self.sock.sendall((text.strip() + "\n").encode("utf-8"))
        line = self.reader.readline()
        if not line:
            raise CounterError("the app closed the connection.")
        reply = json.loads(line)
        if not reply.pop("ok"):
            raise CounterError(reply.get("error", "Unknown error"))
        return reply

    # Settings
    def set(self, name, value):
        """Change a setting, e.g. set("a_hwp_angle", 22.5), set("groups", "bell"), set("save_coincidences", True)."""
        return self.command(f"set {name} {json.dumps(value)}")["value"]

    def get(self, name=None):
        """One setting's value, or a dictionary of all of them"""
        if name is None:
            return self.command("get")["settings"]
        return self.command(f"get {name}")["value"]

    #measurements
    def start(self):
        """New measurement in new CSV files (like start button)."""
        return self.command("start")

    def next_measurement(self):
        """New measurement added to the current CSV files (like Next Measurement button)"""
        return self.command("next_measurement")

    def stop(self):
        """End the measurement after the current run."""
        return self.command("stop")

    def wait_finished(self):
        """Wait until the measurement ends. Returns its summary; raises CounterError if it failed."""
        summary = self.command("wait_finished")
        if summary.get("error"):
            raise CounterError(summary["error"])
        return summary
    def wait_run(self):
        """Wait for the next run to end and return its counts."""
        return self.command("wait_run")

    def measure(self, new_file=False):
        """Take one who measurement and return the last run's counts. new_file=True is like Start."""
        self.start() if new_file else self.next_measurement()
        self.wait_finished()
        return self.last_counts()

    #results
    def status(self):
        return self.command("status")

    def last_counts(self):
        """Singles and coincidences of the last run, as counts and per second."""
        return self.command("last_counts")

    def histogram(self):
        """Arrival time histogram of the last run: {"pair", "dt_ns", "counts"}."""
        return self.command("histogram")
    
    #extra features. Their own commands go through command()
    def features(self):
        """The extra features in this version of the app: {"features": {name: {"title", "on", "last_file"}}, "problems"}."""
        return self.command("features")

    def feature_on(self,name):
        """Turn an extra feature on, which adds its commands and settings."""
        return self.command(f"feature_on {name}")

    def feature_off(self,name):
        return self.command(f"feature_off {name}")

    def wait_feature(self,name):
        """Wait until a feature has used all the data it was given. Returns the last file it saved."""
        return self.command(f"wait_feature {name}")["last_file"]
    
    def help(self):
        return self.command("help")

    #connection
    def close(self):
        self.reader.close()
        self.sock.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

#Type commands by hand: python photon_counter_client.py
if __name__ == "__main__":
    with PhotonCounter() as counter:
        print("Connected. Type a command (help lists them), or press Enter on an empty line to quit.")
        while True:
            text = input("> ").strip()
            if not text:
                break
            try:
                print(json.dumps(counter.command(text), indent=2))
            except CounterError as e:
                print("Error:", e)
