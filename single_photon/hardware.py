"""The connection to the TDC1, and the background thread that takes the runs."""

import time

import numpy as np
from PySide6.QtCore import QThread, Signal

from single_photon import config
from single_photon.analysis import analyze
from single_photon.export import save_detection_times
from extra_features.demo_mode.demo import fake_timestamps

#------------------------------------------------------------
#Detector Class/Thread
#------------------------------------------------------------
#Controls the connection to time tagger, which is set up so only the data acquisition thread can use it
class TimestampUnit:
    def __init__(self):
        self.device = None
        self.level = None
        self.demo_source = None #a feature's fake data, chosen through the hub. None = the usual fake data
    #Time tagger collects data
    def collect(self, seconds, level):
        if config.DEMO_MODE: #made-up data instead of the timestamp unit
            time.sleep(seconds) #wait like a real collection, so the progress bar and Stop behave normally
            make_data = self.demo_source or fake_timestamps
            return make_data(seconds)

        if self.device is None:
            from S15lib.instruments import TimestampTDC1
            try:
                self.device = TimestampTDC1(device_path=config.Device_Path, level=level)
            except IndexError: #pyS15's saying it found no timestamp unit
                raise RuntimeError("No timestamp unit found. Check the USB cable, and make sure no other program is using the unit.") from None
            self.level = level
        elif self.level != level:
            self.device.level = level #sets device to level
            self.level = level #updates level when user changes
        times, patterns = self.device.get_timestamps(t_acq=seconds, legacy=False)
        return np.asarray(times), np.asarray(patterns)

    #frees USB port so next run can reconnect cleanly
    def disconnect(self):
        if self.device is not None:
            try:
                self.device._com.close()
            except Exception:
                pass
        self.device = None
        self.level = None

#Allows for measurements to be done in a background thread so window does not freeze
#Does not touch window, that could break something or slow things down, so it send back with signals
class AcquisitionThread(QThread):
    run_started = Signal(int) #run number
    run_finished = Signal(int, object) #run number, results dictionary
    failed = Signal(str) #error message

    def __init__(self, unit, settings, measurement, times_path):
        super().__init__()
        self.unit = unit
        self.settings = settings
        self.measurement = measurement
        self.times_path = times_path
        self.stop_requested = False #sent by stop button, checked between runs
    #Takes the data from time tagger and sends it to main window
    def run(self):
        s = self.settings
        run_number = 0
        while not self.stop_requested:
            run_number += 1
            self.run_started.emit(run_number)
            try:
                times, patterns = self.unit.collect(s["seconds"], s["level"])
                singles, coincidences = analyze(times, patterns, s["channel_of"], s["groups"], s["window"])
                if self.times_path is not None:
                    save_detection_times(self.times_path, self.measurement, run_number, times, patterns, s["channel_of"])
            except Exception as e:
                self.unit.disconnect()
                self.failed.emit(str(e) or type(e).__name__)
                return
            self.run_finished.emit(run_number, {"singles": singles, "coincidences": coincidences, "raw": (times, patterns)})
            if not s["continuous"] and run_number >= s["runs"]:
                break
