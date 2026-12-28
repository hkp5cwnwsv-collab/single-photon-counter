"""
Single Photon Counter

Desktop app for counting single photons and coincidences with an S-Fifteen
TDC1 timestamp unit. Shows live singles and coincidence rates, bar or line
charts of the counts, and an arrival-time histogram, and saves results to CSV.

Author:     Peter Krosniak (https://github.com/hkp5cwnwsv-collab)
Created:    December 2026
Version:    1.0.0

Requirements:
    Python 3.15, PySide6 6.12, pyqtgraph, numpy, pyS15 (S15lib)
    Exact versions: see requirements.txt
Hardware/Lab Setup:
    S-Fifteen TDC1 timestamp unit, Excelitas SPCM-EDU detectors (TTL output)
    
    For lab setups refer to the back of Beck, M. (2012). Quantum Mechanics: Theory and Experiment 
    with additional information at https://people.reed.edu/~beckm/QM/

Files:
    SinglePhotonCode.py   this file: program logic
    ui_SinglePhoton.py    window layout, generated from SinglePhoton.ui with
                          pyside6-uic SinglePhoton.ui -o ui_SinglePhoton.py
    theme.py              optional look (colors, buttons, checkboxes)
    SinglePhoton.ui       Qt editor file that generates ui_SinglePhoton.py
                          open with pyside6-designer  

Usage:
    python SinglePhotonCode.py
    Set DEMO_MODE = False before taking real data. DEMO_MODE is for testing the UI without needing to be connected to the device
    Results are saved to Documents/Coincidence Data.

Acknowledgments:
    Uses the pyS15 library by S-Fifteen Instruments.
    Claude (Anthropic) was used for debugging, code validation, and cross platform support.

License:
MIT License

Copyright (c) 2026 Peter Krosniak

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated 
documentation files (the "Software"), to deal in the Software without restriction, including without limitation 
the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, 
and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES 
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE 
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR 
IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

"""

#------------------------------------------------------------
#Import Packages 
#------------------------------------------------------------
#Standard library
import csv 
import datetime 
import sys 
import time 
from pathlib import Path 

# Third-party packages
import numpy as np 
import pyqtgraph as pg 
from PySide6.QtCore import Qt, QThread, QTimer, Signal, QStandardPaths 
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel, QMainWindow, QMessageBox,
                               QProgressBar, QTableWidgetItem, QVBoxLayout, QWidget
                               ,QDialog, QDialogButtonBox, QDoubleSpinBox, QFormLayout, QMenu)

# This Project
from theme import apply_theme #applies custom build theme, remove apply_theme(app) to go to default
from ui_SinglePhoton import Ui_MainWindow 
#------------------------------------------------------------
#Stationary Things 
#------------------------------------------------------------
Device_Path = None #None = find the timestamp unit automatically (works on macOS and Windows); or put its address here, e.g. "/dev/cu.usbmodem14101" or "COM3"
Detectors = ["A", "B", "A'","B'"]
G2CoincidenceGroups = ("A B", "A B B'", "A B'", "B B'") #Coincidence groups needed for g(2) experiment 
BellCoincidenceGroups = ("A B", "A' B", "A B'", "A' B'") #Coincidence groups needed for Bell's Inequality experiment 
TimingPairs = ("A B", "A B'", "A' B", "A' B'", "A A'", "B B'") #pairs the arrival time plot can show (right-click it to choose)


Save_Folder = Path(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation)) / "Coincidence Data"
Save_Folder.mkdir(parents=True, exist_ok=True)

#Plot colors
BAR_COLOR = "#257de0"
LINE_COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK = "#191919" #title and value label color
MUTED = "#666666" #axis, tick marks, boarders color
pg.setConfigOptions(antialias=True, background="w", foreground=MUTED) #changes global default plot style to have uniform plots

#------------------------------------------------------------
#Demo Mode (synthetic data, for testing without the timestamp unit)
#------------------------------------------------------------
DEMO_MODE = False #True = make up data instead of using the timestamp unit. Set to False for real measurements!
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


#---------------------------------------------------------------
#Time Counting
#---------------------------------------------------------------
#Takes device data and partitions it by channel
def event_times(times, patterns, channel):
    return np.sort(times[(patterns & (1 << (channel - 1))) != 0])

#group is a list with names of detectors, group_coincidences finds the coincidences of any chosen group
def group_coincidences(t, group, window_ns):
    ref = t[group[0]]
    hit = np.ones(len(ref), dtype=bool)
    for name in group[1:]:
        other = t[name]
        if len(other) == 0:
            return 0
        lo = np.searchsorted(other, ref-window_ns, side="left")
        hi = np.searchsorted(other, ref + window_ns, side="right")
        hit &= hi > lo
    return int(np.count_nonzero(hit))

#groups are coincidence pairs(ex: A B'), the same groups are used to name plots and in exporting CSV
def analyze(times, patterns, channel_of, groups, window_ns):
    t = {name: event_times(times, patterns, ch) for name, ch in channel_of.items()}
    singles = {name: len(t[name]) for name in Detectors}
    coincidences = {g: group_coincidences(t, g.split(), window_ns) for g in groups}
    return singles, coincidences

#Histogram showing 2nd detector(B) time minus 1st detector(A) time for event pairs within a few windows
def timing_histogram(times, patterns, channel_of, group, window_ns):
    first, second = group.split()[:2]
    t1 = event_times(times, patterns, channel_of[first])
    t2 = event_times(times, patterns, channel_of[second])
    span = max(40, 4 * window_ns)
    edges = np.arange(-span - 1, span + 2, 2)    #2 ns bins, centred on the 2 ns steps of time tagger
    lo = np.searchsorted(t2, t1 - span, side="left")
    hi = np.searchsorted(t2, t1 + span, side="right")
    n = hi - lo #same idea as event times  
    total = int(n.sum())
    if total == 0:
        return {"edges": edges, "counts": np.zeros(len(edges) - 1), "pair": (first, second)}
    partner = np.repeat(lo, n) + (np.arange(total) - np.repeat(np.cumsum(n) - n, n))
    differences = t2[partner] - np.repeat(t1, n)
    counts, _ = np.histogram(differences, bins=edges)
    return {"edges": edges, "counts": counts, "pair": (first, second)}

#Adds one row per detection in time order to the raw data CSV 
def save_detection_times(path, measurement, run_number, times, patterns, channel_of):
    all_times, all_names, all_channels = [], [], []
    for name in Detectors:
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

#------------------------------------------------------------
#Detector Class/Thread 
#------------------------------------------------------------
#Controls the connection to time tagger, which is set up so only the data acquisition thread can use it
class TimestampUnit:
    def __init__(self):
        self.device = None
        self.level = None
    #Time tagger collects data
    def collect(self, seconds, level):
        if DEMO_MODE: #made-up data instead of the timestamp unit
            time.sleep(seconds) #wait like a real collection, so the progress bar and Stop behave normally
            return fake_timestamps(seconds)
        
        if self.device is None:
            from S15lib.instruments import TimestampTDC1
            try:
                self.device = TimestampTDC1(device_path=Device_Path, level=level)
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

#------------------------------------------------------------
#Tiles and Progress Bar 
#------------------------------------------------------------
#Dynamic elements dont really work with Designer so they are made separately (same reason why code handles all the plotting and UI has a widget to place it in)
#If place in ui_SinglePhoton.py file it would delete it when recompiled
#Their characteristics are not in theme.py since if that file is removed they would be incorrect 

TILE_STYLE = f"""
QFrame#ReadoutTile {{ background: white; border: 1px solid #dde2e8; border-radius: 10px; }}
QLabel#TileName {{ color: {MUTED}; font-size: 13px; font-weight: 600; background: transparent; border: none; }}
QLabel#TileValue {{ color: {INK}; font-size: 26px; font-weight: 600; background: transparent; border: none; }}
QLabel#TileUnit {{ color: {MUTED}; font-size: 11px; background: transparent; border: none; }}
""" 
PROGRESS_STYLE = f"""
QProgressBar {{ background: #e3e7ec; border: none; border-radius: 4px; }}
QProgressBar::chunk {{ background: {BAR_COLOR}; border-radius: 4px; }}
"""
#Makes a box with a count rate, gives it a label and color codes it
#This is also why most of it is done in Designer, making it by hand is so laborious
class ReadoutTile(QFrame):
    def __init__(self, name, color, unit):
        super().__init__()
        self.setObjectName("ReadoutTile")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(0)
        top = QHBoxLayout()
        top.setSpacing(6)
        dot = QLabel() #colored dot to match it up with line chart
        dot.setFixedSize(8, 8)
        dot.setStyleSheet(f"background: {color}; border-radius: 4px; border: none;")
        title = QLabel(name)
        title.setObjectName("TileName")
        top.addWidget(dot)
        top.addWidget(title)
        top.addStretch()
        self.value = QLabel("—")
        self.value.setObjectName("TileValue")
        unit_label = QLabel(unit)
        unit_label.setObjectName("TileUnit")
        layout.addLayout(top)
        layout.addWidget(self.value)
        layout.addWidget(unit_label)

    #Sets value in box, numbers over 100 get rounded to an int, under 100 they get 1 decimal pts  
    def set_rate(self,rate):
        if rate is None:
            self.value.setText("—")
        elif rate >= 100:
            self.value.setText(f"{rate:,.0f}")
        else:
            self.value.setText(f"{rate:,.1f}")
#------------------------------------------------------------
#Main UI Class 
#------------------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Single Photon Counter")

        self.unit = TimestampUnit()
        self.acquisition = None #the running AcquisitionThread
        self.running = False
        self.settings = None #inputs frozen when Start or Next Measurement is pressed
        self.selected_groups = []
        self.csv_path = None
        self.times_path = None
        self.file_columns = None #groups and angle cols of current count file
        self.measurement_number = 0
        self.run_number = 0
        self.measurement_results = [] #each runs counts for most recent measurement, for average
        self.history = [] #every run since Start, for line charts
        self.last_data = None #raw data of last run, so it can be recounted
        self.last_results = None
        self.last_seconds = None #collection time of last run, to get counts/s
        self.singles_tiles = {}
        self.coinc_tiles = {}
        self.tile_groups = None #groups coincidence tiles were built for
        self.error_message = None
        self.run_start_time = None
        self.close_when_done = False
        self.timing_pair = "A B" #which two detectors the arrival time plot compares


        self.progress_timer = QTimer(self) #updates seconds left readout and progress bar
        self.progress_timer.setInterval(100)
        self.progress_timer.timeout.connect(self.update_progress)

        #setting up the functionality of the buttons
        self.ui.G2PushButton.clicked.connect(self.G2_Setup)
        self.ui.BellStatePushButton.clicked.connect(self.Bell_Setup)
        self.ui.CoincidenceGroupsSelectionPannel.itemSelectionChanged.connect(self.on_group_selection_changed)
        self.ui.ExportWaveCheckBox.toggled.connect(self.on_toggle)
        self.ui.StartPushButton.clicked.connect(self.start)
        self.ui.StopPushButton.clicked.connect(self.stop)
        self.ui.NextMeasurementPushButton.clicked.connect(self.next_measurement)
        self.ui.GraphTypeComboBox.currentIndexChanged.connect(self.on_graph_type_changed)
        self.ui.TimingWindowSpinBox.valueChanged.connect(self.redraw_last)
        self.ui.StopPushButton.setEnabled(False)

        #Stops user from selecting empty calls in table
        self.ui.CoincidenceGroupsSelectionPannel.blockSignals(True)
        self.lock_empty_cells()
        self.ui.CoincidenceGroupsSelectionPannel.blockSignals(False)

        #Sets up plot lotcations
        self.coinc_plot = self.ui.plotWidget_2
        self.singles_plot = self.ui.plotWidget_3
        self.timing_plot = self.ui.plotWidget
        for plot in (self.coinc_plot, self.singles_plot, self.timing_plot):
            self.setup_plot(plot)
        self.timing_plot.setToolTip("Scroll or drag to rescale the y axis.\nRight-click to choose which pair of detectors it shows,\nor to type a range. Double-click to auto-scale.\nYou can hide or show graph elements by pressing on its icons in the legend.")
        self.build_readouts()
        self.build_progress_bar()

        #Parameters Tool Tips
        self.ui.CollectionTimeSpinBox.setToolTip("Selects how long to gather data for each run.\nAllowed Values: 0.1 to 999.0 seconds")
        self.ui.TimingWindowSpinBox.setToolTip("Selects the plus/mins of the coincidence timing window.\nThe coincidence timing window is 2 times your selected value, which is what gets recorded in the coincidence CSV file.\nAllowed Values: 1 to 999 nanoseconds")
        self.ui.RunsSpinBox.setToolTip("Selects how many data acquisition runs to perform per measurement.\nAllowed Values: 1 to 999 runs")
        self.ui.SignalTypeComboBox.setToolTip("Selects the signal coming from your single photon counting module into the TDC1.\nAllowed Values: TTL or NIM")

        #Detector Tool Tips
        self.ui.AComboBox.setToolTip("Select which TDC1 channel detector A uses.\nAllowed Values: 1, 2, 3, or 4")
        self.ui.APrimeComboBox.setToolTip("Select which TDC1 channel detector A' uses.\nAllowed Values: 1, 2, 3, or 4")
        self.ui.BComboBox.setToolTip("Select which TDC1 channel detector B uses.\nAllowed Values: 1, 2, 3, or 4")
        self.ui.BPrimeComboBox.setToolTip("Select which TDC1 channel detector B' uses.\nAllowed Values: 1, 2, 3, or 4")
        self.ui.GraphTypeComboBox.setToolTip("Select what graph type you want to display. Bar chart shows the last recorded counts. Line chart shows all counts recorded in a measurement.\nChanging the graph does not impact the underlying data. When you press Start the previous graphs are no longer available.\nAllowed Values: Bar Chart or Line Chart")

        #Extra Bell Features Tool Tips
        self.ui.AHalfWavePlateDoubleSpinBox.setToolTip("Select the angle of your A half wave plate. To export this value make sure to select the Export Wave Plate Angles button.\nAllowed Values: -400.00 to 400.00 degrees")
        self.ui.BHalfWavePlateDoubleSpinBox.setToolTip("Select the angle of your B half wave plate. To export this value make sure to select the Export Wave Plate Angles button.\nAllowed Values: -400.00 to 400.00 degrees")
        self.ui.AverageRunsCheckBox.setToolTip("Takes the average number of counts from the runs within a given measurement.\nCoincidences CSV file contains how many runs were averaged. Each individual run is not exported when selected and the run entry for the data is is left blank.")
        self.ui.ExportWaveCheckBox.setToolTip("Adds two columns to the coincidences CSV file that contain the A and B half wave plate angles.\nIf you are exporting to the coincidences CSV actuating this switch after a measurement will stop Next Measurement from working until you press Start.")
        self.ui.NextMeasurementPushButton.setToolTip("Takes an additional measurement and appends the results to existing coincidences and raw data CSV files. Will automatically create new files if no files have been made during the current session.\nActuating Export Wave Plate Angles or Coincidence Groups after a measurement will not allow Next Measurement to be pressed when exporting coincidence CSV files.\nPress Start to make a new coincidence CSV file to use Next Measurement after changing coincidence groups or toggling Export Wave Plate Angles.")
        
        #Extra Options Tool Tips
        self.ui.RepeatContinouslyCheckBox.setToolTip("When selected Start and Next Measurement will continuously take measurements until you press Stop.\nIf exporting to a CSV, each additional measurement will be within the same CSV file, however, a Start input will still create a new CSV to export to before taking the first measurement.")
        self.ui.CoincidencesCheckBox.setToolTip("Creates a CSV file, in the documents folder, that contains run parameters, single counts, and chosen coincidence group counts.\nExported wave plate angles and chosen coincidence groups both change the index and the total number of columns exported to the CSV.\nThe coincidence groups are always exported from left to right, top to bottom.")
        self.ui.RawDataCheckBox.setToolTip("Generates a CSV file, in the documents folder, containing every detection, along with the TDC1's internal reference clock value at the time of each detection.\nThe data is in chronological order relative to the first detection. The TDC1's resolution is 2ns and detections that occur within the same window get identical detection times.\nIf 236 milliseconds elapses with no detections in any channel, equivalent to <50 counts per second across channels, the absolute timing could be off, however, relative detection times are unaffected.")
        self.ui.StartPushButton.setToolTip("Starts a new measurement and create a new CSV file if exporting data.\n Clears all previous graph data.")
        self.ui.StopPushButton.setToolTip("Stops the ongoing measurement after the current run finishes being processed.\nData from finished runs is unaffected and can still be exported.")

        #Coincidence Groups Tool Tips
        self.ui.G2PushButton.setToolTip("Sets the coincidence groups to those needed for a g(2) measurement.\nSelected Groups: AB, AB', BB', and ABB'")
        self.ui.BellStatePushButton.setToolTip("Sets the coincidence groups to those needed for a Bell State measurement.\nSelected Groups: AB, AB', A'B, and A'B'")
        self.ui.CoincidenceGroupsSelectionPannel.setToolTip("Click on any number of coincidence groups to select them. Selected groups are highlighted blue.\nAt least one group must be selected at all times. Selected groups are automatically plotted and exported.\nChanging your selection after a measurement updates the plots but not the CSV values.")

        #Demo mode label
        if DEMO_MODE:
            demo_label = QLabel("DEMO MODE · fake data")
            demo_label.setStyleSheet("color: white; background: #f47230; border-radius: 4px; padding: 2px 8px; font-weight: 600;")
            self.statusBar().addPermanentWidget(demo_label)

        #Creator tag
        if not DEMO_MODE:
            peter_label = QLabel("Made by Peter Krosniak")
            peter_label.setStyleSheet("color: #191919; background: #f3f5f8; border-radius: 4px; padding: 2px 8px; font-weight: 600;")
            self.statusBar().addPermanentWidget(peter_label)

        self.G2_Setup() #starts with g(2) groups pre-selected 
        self.statusBar().showMessage("Ready")

#---------------------------------------------------------------
#Reading inputs, starting the code, and controlling the outputs
#---------------------------------------------------------------
    #send warning message
    def show_problem(self,text):
        QMessageBox.warning(self, "Single Photon Counter", text)
    #Reads user inputs and sets up data structures 
    def read_inputs(self):
        seconds = self.ui.CollectionTimeSpinBox.value()   
        window = self.ui.TimingWindowSpinBox.value()
        runs = self.ui.RunsSpinBox.value()
        if not self.selected_groups:
            self.show_problem("Select at least one coincidence group.")
            return None
        angles = self.ui.ExportWaveCheckBox.isChecked()
        hwp = None
        if angles:
            hwp = {"A": self.ui.AHalfWavePlateDoubleSpinBox.value(), "B": self.ui.BHalfWavePlateDoubleSpinBox.value()}
        channel_of = {"A": int(self.ui.AComboBox.currentText()), "B": int(self.ui.BComboBox.currentText()),"A'": int(self.ui.APrimeComboBox.currentText()), "B'": int(self.ui.BPrimeComboBox.currentText())}
        if len(set(channel_of.values())) <4:
            reply = QMessageBox.question(self, "Confirm Action", "Two detectors are set to the same channel. Continue anyway?",  QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,  QMessageBox.StandardButton.No)
            if reply != QMessageBox.StandardButton.Yes:
                return None 
        return {"seconds": seconds, "window": window, "runs": runs, "channel_of": channel_of, "groups": list(self.selected_groups),
                "level": self.ui.SignalTypeComboBox.currentText(), "continuous": self.ui.RepeatContinouslyCheckBox.isChecked(),
                "save": self.ui.CoincidencesCheckBox.isChecked(), "save_times": self.ui.RawDataCheckBox.isChecked(),
                "angles": angles, "hwp": hwp, "average": self.ui.AverageRunsCheckBox.isChecked()}
    #Controlled by export half wave plate angles 
    def on_toggle(self, checked):
        if checked:
            self.statusBar().showMessage("Wave plate angles will be saved. Set the angles and press Start. For each new pair of angles, press Next Measurement.")
        else:
            self.statusBar().showMessage("Ready")

    #a new measurement in new CSV files
    def start(self):
        self.start_measurement(new_file=True)

    #a new measurement added to the current CSV files
    def next_measurement(self):
        self.start_measurement(new_file=False)

   #finish current run, then end measurement
    def stop(self):
        if self.acquisition is not None:
            self.acquisition.stop_requested = True
            self.ui.StopPushButton.setEnabled(False)
            self.update_progress()
    
    #starts the process of taking a new measurement 
    def start_measurement(self, new_file):
        if self.running:
            return
        settings=self.read_inputs()
        if settings is None:
            return
        columns = (tuple(settings["groups"]), settings["angles"])
        if new_file:
            self.csv_path = None
            self.times_path = None
            self.measurement_number = 0
            self.history = []
        elif settings["save"] and self.csv_path is not None and columns != self.file_columns:
            self.show_problem("The coincidence groups or the wave plate angle option changed since this CSV file was started, so the columns would not line up. Change them back, or press Start to begin a new file.")
            return
        self.settings = settings
        self.measurement_number += 1
        self.run_number = 0
        self.measurement_results = []
        self.error_message = None
        if settings["save"] or settings["save_times"]:
            stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            name = f"Number_Of_Runs_{settings['runs']}_Collection_Time_{settings['seconds']:g}_Window_Time(ns)_{2*settings['window']}"
            if DEMO_MODE: #so fake data files can't be mixed up with real ones
                name = "DEMO_" + name
            if settings["save"] and self.csv_path is None:
                self.csv_path = Save_Folder / f"{name}_counts_{stamp}.csv"
                self.file_columns = columns
            if settings["save_times"] and self.times_path is None:
                self.times_path = Save_Folder / f"{name}_detection_times_{stamp}.csv"
        self.running = True
        self.lock_inputs(True)
        times_path = self.times_path if settings["save_times"] else None
        self.acquisition = AcquisitionThread(self.unit, settings, self.measurement_number, times_path)
        self.acquisition.run_started.connect(self.on_run_started)
        self.acquisition.run_finished.connect(self.on_run_finished)
        self.acquisition.failed.connect(self.on_failed)
        self.acquisition.finished.connect(self.on_acquisition_finished)
        self.acquisition.start()
        self.progress_timer.start()

    #feedback to user on measurement progress
    def on_run_started(self, run_number):
        self.run_number = run_number
        self.run_start_time = time.monotonic()
        self.progress_bar.setValue(0)
        self.progress_bar.show()
        self.update_progress()

    #updates the progress
    def update_progress(self):
        if not self.running or self.run_start_time is None:
            return
        s = self.settings
        total = "continuous" if s["continuous"] else f"of {s['runs']}"
        elapsed = time.monotonic() - self.run_start_time
        left = max(0, s["seconds"] - elapsed)
        self.progress_bar.setValue(int(1000 * min(1, elapsed / s["seconds"])))
        decimals = 1 if s["seconds"] < 10 else 0 #tenths of a second for short runs, whole seconds for long ones
        message = f"Measurement {self.measurement_number}  ·  Run {self.run_number} {total}  ·  {left:.{decimals}f} s left"
        if self.acquisition is not None and self.acquisition.stop_requested:
            message += "  ·  stopping after this run"
        self.statusBar().showMessage(message)

    #when a run is finished updates the plots and writes to file
    def on_run_finished(self, run_number, result):
        s = self.settings
        times, patterns = result["raw"]
        self.last_data = (times, patterns, s["channel_of"])
        self.last_results = result
        self.last_seconds = s["seconds"]
        self.history.append({"measurement": self.measurement_number, "singles": result["singles"], "coincidences": result["coincidences"]})
        if s["average"]:
            self.measurement_results.append((result["singles"], result["coincidences"])) #averaged and saved when measurement ends
        elif s["save"]:
            try:
                self.save_row(result["singles"], result["coincidences"], run=run_number)
            except Exception as e:
                self.error_message = f"Could not save to the CSV file: {e}"
                self.stop()
        self.redraw_plots()

    #message about failed run
    def on_failed(self, message):
        self.error_message = f"Collection failed: {message}"

    #acquisition thread closing sequence when it fails, stops, or finishes
    def on_acquisition_finished(self):
        self.progress_timer.stop()
        self.acquisition.wait()
        self.acquisition.deleteLater()
        self.acquisition = None
        s = self.settings
        if self.error_message:
            message = "Stopped because of an error"
        else:
            stamp = datetime.datetime.now().strftime("%H:%M:%S")
            message = f"Measurement {self.measurement_number} finished at {stamp} ({self.run_number} run(s))."
            if s["save"] or s["save_times"]:
                message += "  Saved to Documents/Coincidence Data."
            if s["angles"]:
                message += "  For new angles, change them and press Next Measurement."
        self.end_measurement(message)
        if self.error_message:
            self.show_problem(self.error_message)
        if self.close_when_done:
            self.close() 

    #End of measurement (all runs finished), saves to file
    def end_measurement(self, message):
        s = self.settings
        if s["average"] and s["save"] and self.measurement_results:
            try:
                self.save_average()
            except Exception as e:
                self.error_message = self.error_message or f"Could not save to the CSV file: {e}"
                message = "Stopped: could not save to file"
        self.finish(message)

    #Updates UI and gives control back to user
    def finish(self, message):
        self.running = False
        self.lock_inputs(False)
        self.progress_bar.hide()
        self.statusBar().showMessage(message)

    #locked=True greys out everything that must not change during a measurement
    def lock_inputs(self,locked): 
        for widget in (self.ui.ParametersPannel, self.ui.AComboBox, self.ui.BComboBox, self.ui.APrimeComboBox,
                       self.ui.BPrimeComboBox, self.ui.CoincidenceGroupsPannel, self.ui.BellPannel,
                       self.ui.RepeatContinouslyCheckBox, self.ui.CoincidencesCheckBox, self.ui.RawDataCheckBox,
                       self.ui.StartPushButton):
            widget.setEnabled(not locked)
        self.ui.StopPushButton.setEnabled(locked) 

    #Lets the program close properly instead of crashing
    def closeEvent(self, event): 
        if self.running: #finish the current run first, then close
            self.close_when_done = True
            self.stop()
            self.statusBar().showMessage("Finishing the current run, then closing...")
            event.ignore()
            return
        self.unit.disconnect()
        event.accept()

#------------------------------------------------------------
#Coincidence Group Control 
#------------------------------------------------------------

    #Selects exactly these groups in the table
    def select_groups(self, groups): 
        CoincidenceTable=self.ui.CoincidenceGroupsSelectionPannel
        CoincidenceTable.blockSignals(True)
        CoincidenceTable.clearSelection()
        for group in groups:
            for item in CoincidenceTable.findItems(group, Qt.MatchFlag.MatchExactly):
                item.setSelected(True)
        CoincidenceTable.blockSignals(False)
        self.on_group_selection_changed()

    #Sets up g2 coincidence groups from button
    def G2_Setup(self): 
        self.select_groups(G2CoincidenceGroups)

    #Sets up Bell coincidence groups from button
    def Bell_Setup(self): 
        self.select_groups(BellCoincidenceGroups)

    #Automatically updates the selected groups when they change
    def on_group_selection_changed(self): 
        selected_items = self.ui.CoincidenceGroupsSelectionPannel.selectedItems()
        selected_items = sorted(selected_items, key=lambda item: (item.row(), item.column()))
        self.selected_groups = [item.text() for item in selected_items if item.text().strip()]
        self.redraw_last()

    #Locks the blank coincidence group panels so only the useful ones can be selected
    def lock_empty_cells(self): 
        CoincidenceTable=self.ui.CoincidenceGroupsSelectionPannel
        for row in range(CoincidenceTable.rowCount()):
            for col in range(CoincidenceTable.columnCount()):
                item=CoincidenceTable.item(row,col)
                if item is None:
                    item = QTableWidgetItem()
                    CoincidenceTable.setItem(row, col, item)
                if item.text().strip():
                    item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
                else:
                    item.setFlags(Qt.ItemFlag.NoItemFlags)
 
#------------------------------------------------------------
#Plots and Data Output 
#------------------------------------------------------------
   
    #Sets up plot, plot is static, only displayed data changes
    def setup_plot(self,plot): 
        plot.setBackground("w")
        plot.setMouseEnabled(x=False, y=True) #scroll or drag on a plot to rescale its y axis (x stays fixed)
        plot.setLimits(yMin=0) #counts can't be negative, so never scroll below 0
        plot.manual_y = False #becomes True once the user rescales this plot, so new data doesn't undo it
        plot.hidden = set() #names hidden by clicking their legend entry
        plot.getViewBox().sigRangeChangedManually.connect(lambda axes, p=plot: self.on_manual_y(p))
        plot.scene().sigMouseClicked.connect(lambda event, p=plot: self.on_plot_clicked(p, event))
        plot.setToolTip("Scroll or drag to rescale the y axis.\nRight-click to type a range, double-click to auto-scale.\nYou can hide or show graph element by pressing on its icons in the legend.")
        plot.setMenuEnabled(False)
        plot.hideButtons()
        plot.showGrid(x=False, y=True, alpha=0.12)
        for side in ("left", "bottom"):
            axis = plot.getAxis(side)
            axis.setTextPen(MUTED)
            axis.setPen(pg.mkPen("#d0d0d0"))
        plot.addLegend(offset=(12, 4), labelTextColor=INK, brush=pg.mkBrush(255, 255, 255, 235))

    #draws the labels on the plots
    def start_plot(self, plot, title, x_label, y_label): 
        plot.clear() #clears a plot before drawing
        plot.setTitle(title, color=INK, size="12pt")
        plot.setLabel("left", y_label, color=MUTED)
        plot.setLabel("bottom", x_label, color=MUTED)
        plot.getPlotItem().showLabel("bottom", bool(x_label))
        plot.getAxis("bottom").setTicks(None)
        plot.getPlotItem().legend.clear() #empty the legend; each chart adds its own entries
        plot.getPlotItem().legend.setVisible(False)

    #Bar chart with a sqrt(N) error bar and the value on top of each bar
    #Each bar is drawn on its own, in the same color as its line in the line chart, with its own legend entry
    def bar_draw_charts(self, plot, labels, values, title, y_label="Counts"):
        self.start_plot(plot, title, "", y_label)
        values = np.asarray(values, dtype=float)
        if len(values) == 0:
            return
        errors = np.sqrt(values)
        legend = plot.getPlotItem().legend
        visible_tops = [] #heights of the bars that are showing, for the automatic scale
        for i, (name, value, error) in enumerate(zip(labels, values, errors)):
            color = LINE_COLORS[i] if i < len(LINE_COLORS) else "#9aa3ad" #same colors as the line chart and the tiles
            bar = pg.BarGraphItem(x=[i], height=[value], width=0.6, brush=pg.mkBrush(color), pen=pg.mkPen(None))
            error_bar = pg.ErrorBarItem(x=np.array([i]), y=np.array([value]), top=np.array([error]), bottom=np.array([error]),
                                        beam=0.12, pen=pg.mkPen(INK, width=1))
            text = f"{value:,.0f}" if value == int(value) else f"{value:,.1f}"
            value_label = pg.TextItem(text, color=INK, anchor=(0.5, 1.1))
            value_label.setPos(i, value + error)
            for item in (bar, error_bar, value_label):
                plot.addItem(item)
            legend.addItem(bar, name) #bars don't get legend entries automatically, so add them
            self.watch_legend(plot, bar, name, extras=(error_bar, value_label))
            if name not in plot.hidden:
                visible_tops.append(value + error)
        plot.getAxis("bottom").setTicks([list(enumerate(labels))])
        legend.setColumnCount(max(1, len(labels))) #legend in one row across the top
        legend.setVisible(len(labels) > 1)
        #room above the tallest bar, in pixels, for the legend row and the bar's number, whatever the plot's size
        height = plot.getViewBox().height() #plot area height in pixels
        reserve = (legend.boundingRect().height() + 34) if legend.isVisible() else 28
        headroom = max(1.12, height / (height - reserve)) if height > reserve + 40 else 1.8
        top = max(max(visible_tops, default=0), 1) * headroom
        plot.setXRange(-0.6, len(values) - 0.4, padding=0)
        self.set_y_range(plot, 0, top)

    #Clicking an item's legend entry hides or shows it. Which ones are hidden is remembered (plot.hidden),
    #so new runs keep them hidden, and the plot rescales to fit what is still showing.
    def watch_legend(self, plot, item, name, extras=()):
        showing = name not in plot.hidden
        for thing in (item, *extras): #set this before listening for clicks, so it doesn't count as one
            thing.setVisible(showing)
        def clicked():
            if item.isVisible():
                plot.hidden.discard(name)
            else:
                plot.hidden.add(name)
            QTimer.singleShot(0, self.redraw_plots) #redraw just after the click is handled
        item.visibleChanged.connect(clicked)

    #Line chart of every run since Start, one line per name, with dashed lines where a new measurement began
    def line_draw_charts(self, plot, key, names, title, y_label="Counts"):
        self.start_plot(plot, title, "Run", y_label)
        if not self.history:
            return
        names = names[:len(LINE_COLORS)] #at most 8 lines stay readable
        x = np.arange(1, len(self.history) + 1)
        many = len(x) > 40
        all_y = []
        shown = 0 #how many lines actually get drawn
        for i, name in enumerate(names):
            y = np.array([entry[key].get(name, np.nan) for entry in self.history], dtype=float)
            if not np.isfinite(y).any(): #no data for this group yet (it was selected after these runs), so nothing to draw
                continue
            shown += 1
            if name not in plot.hidden: #hidden lines don't count for the automatic scale
                all_y.append(y)
            color = LINE_COLORS[i] #color stays tied to the group's position, matching its readout tile
            line = plot.plot(x, y, name=name, pen=pg.mkPen(color, width=2), connect="finite",
                      symbol=None if many else "o", symbolSize=8, symbolBrush=color, 
                      symbolPen=pg.mkPen("w", width=1.5))
            self.watch_legend(plot, line, name) #remember hidden lines across runs, like the bars
        for i in range(1, len(self.history)):
            if self.history[i]["measurement"] != self.history[i - 1]["measurement"]:
                plot.addItem(pg.InfiniteLine(pos=i + 0.5, angle=90, pen=pg.mkPen("#b0b0b0", width=1, style=Qt.PenStyle.DashLine),
                                             label=f"M{self.history[i]['measurement']}", labelOpts={"color": MUTED, "position": 0.82}))
        step = max(1, int(np.ceil(len(x) / 10))) #whole-number run ticks
        plot.getAxis("bottom").setTicks([[(int(v), str(int(v))) for v in x[::step]]])
        plot.setXRange(0.5, len(x) + 0.5, padding=0.02)
        values = np.concatenate(all_y) if all_y else np.array([])
        values = values[np.isfinite(values)]
        if len(values):
            low, high = float(values.min()), float(values.max())
            spread = max(high - low, 0.05 * high, 1)
            self.set_y_range(plot, max(0, low - 0.1 * spread), high + 0.35 * spread)

        legend = plot.getPlotItem().legend
        legend.setColumnCount(max(1, shown)) #legend in one row across the top, above the lines
        legend.setVisible(shown > 1)

    #Draws histogram
    def draw_timing_histogram(self, plot, histogram, window):
        if histogram is None:
            self.start_plot(plot, "Arrival time difference", "Δt (ns)", "Pairs")
            return
        first, second = histogram["pair"]
        self.start_plot(plot, f"Arrival time difference ({second} − {first})", "Δt (ns)", "Pairs")
        region = pg.LinearRegionItem(values=(-window, window), movable=False, brush=pg.mkBrush(37, 125, 224, 35), pen=pg.mkPen(None))
        region.setZValue(-10)
        plot.addItem(region)
        plot.plot(histogram["edges"], histogram["counts"], stepMode="center", fillLevel=0,
                  brush=pg.mkBrush(37, 125, 224, 150), pen=pg.mkPen(BAR_COLOR, width=1.5))
        edges = histogram["edges"]
        plot.setXRange(edges[0], edges[-1], padding=0.02)
        self.set_y_range(plot, 0, max(float(np.max(histogram["counts"])), 1) * 1.15)
    #----------------------
    #Rescaling y axis
    #   set_y_range, on_manual_y, on_plot_clicked, auto_scale, and ask_y_range are for allowing the user
    #   to change the y-axis on the plots
    #----------------------
    #automatic scale, unless the user has rescaled this plot
    def set_y_range(self, plot, low, high): 
        if not plot.manual_y:
            plot.setYRange(low, high, padding=0)

    #called when the user scrolls or drags a plot
    def on_manual_y(self, plot): 
        plot.manual_y = True

    #Sets up behavior when user clicks the plots 
    def on_plot_clicked(self, plot, event):
        if event.double(): #double-click: back to automatic scaling
            self.auto_scale(plot)
        elif event.button() == Qt.MouseButton.RightButton: #right-click: small menu
            menu = QMenu(self)
            menu.addAction("Set y-axis range...", lambda: self.ask_y_range(plot))
            menu.addAction("Auto-scale y-axis", lambda: self.auto_scale(plot))
            if plot is self.timing_plot: #extra submenu to pick which two detectors to compare
                pairs = menu.addMenu("Show pair")
                for pair in TimingPairs:
                    first, second = pair.split()
                    action = pairs.addAction(f"{second} − {first}", lambda p=pair: self.set_timing_pair(p))
                    action.setCheckable(True)
                    action.setChecked(pair == self.timing_pair) #tick next to the pair being shown
            menu.exec(event.screenPos().toPoint())

    #Auto scales the chosen plot
    def auto_scale(self, plot):
        plot.manual_y = False
        self.redraw_plots()

    #User can type in specific y range
    def ask_y_range(self, plot): #a small window to type the exact minimum and maximum
        low, high = plot.getViewBox().viewRange()[1]
        dialog = QDialog(self)
        dialog.setWindowTitle("Set y-axis range")
        form = QFormLayout(dialog)
        boxes = []
        for label, value in (("Minimum", low), ("Maximum", high)):
            box = QDoubleSpinBox()
            box.setRange(0, 1e9)
            box.setDecimals(0)
            box.setGroupSeparatorShown(True) #shows 23,000 instead of 23000
            box.setValue(max(0, value))
            form.addRow(label, box)
            boxes.append(box)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        form.addRow(buttons)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        low, high = boxes[0].value(), boxes[1].value()
        if high <= low:
            self.show_problem("The maximum must be larger than the minimum.")
            return
        plot.manual_y = True
        plot.setYRange(low, high, padding=0)

    #Histogram timing pairs
    def set_timing_pair(self, pair): #chosen from the arrival time plot's right-click menu; works during runs too
        self.timing_pair = pair
        self.timing_plot.manual_y = False #a different pair needs a different scale
        self.redraw_plots()

    #When user changes what graph type is selected
    def on_graph_type_changed(self): #bar and line charts need different scales, so go back to automatic
        self.coinc_plot.manual_y = False
        self.singles_plot.manual_y = False
        self.redraw_plots()

    #draws all three plots from the latest data
    def redraw_plots(self): 
        groups = self.settings["groups"] if self.running else self.selected_groups
        window = self.settings["window"] if self.running else self.ui.TimingWindowSpinBox.value()
        if self.ui.GraphTypeComboBox.currentText() == "LineChart":
            self.line_draw_charts(self.coinc_plot, "coincidences", groups, "Coincidences")
            self.line_draw_charts(self.singles_plot, "singles", Detectors, "Singles")
        else:
            results = self.last_results or {}
            coincidences = results.get("coincidences", {})
            singles = results.get("singles", {})
            self.bar_draw_charts(self.coinc_plot, groups, [coincidences.get(g, 0) for g in groups], "Coincidences")
            self.bar_draw_charts(self.singles_plot, Detectors, [singles.get(d, 0) for d in Detectors], "Singles")

        histogram = None #worked out here from the last run, so changing the pair redraws it straight away
        if self.last_data is not None:
            times, patterns, channel_of = self.last_data
            histogram = timing_histogram(times, patterns, channel_of, self.timing_pair, window)
        
        self.draw_timing_histogram(self.timing_plot, histogram, window)
        self.update_readouts(groups)

    #Puts a panel of readout tiles above the big plot: the detectors in the first row,
    #the selected coincidence groups below (rebuilt whenever the groups change)
    def build_readouts(self):
        self.readout_panel = QWidget()
        self.readout_panel.setStyleSheet(TILE_STYLE)
        self.readout_grid = QGridLayout(self.readout_panel)
        self.readout_grid.setContentsMargins(0, 0, 0, 0)
        self.readout_grid.setSpacing(8)
        for i, name in enumerate(Detectors):
            tile = ReadoutTile(name, LINE_COLORS[i], "counts/s")
            self.readout_grid.addWidget(tile, 0, i)
            self.singles_tiles[name] = tile
        holder = QWidget() #the big plot's spot in the window now holds the tiles and the plot
        column = QVBoxLayout(holder)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(8)
        self.ui.horizontalLayout_3.replaceWidget(self.coinc_plot, holder)
        column.addWidget(self.readout_panel)
        column.addWidget(self.coinc_plot, 1)

    #update the values for readout boxes
    def update_readouts(self, groups):
        if groups != self.tile_groups:  #rebuild the coincidence tiles for the new groups
            for tile in self.coinc_tiles.values():
                self.readout_grid.removeWidget(tile)
                tile.hide() #hide it right away; deleteLater only removes it a moment later
                tile.deleteLater()
            self.coinc_tiles = {}
            per_row = max(len(Detectors), 6)
            for i, group in enumerate(groups):
                color = LINE_COLORS[i] if i < len(LINE_COLORS) else "#9aa3ad"
                tile = ReadoutTile(group, color, "coincidences/s")
                self.readout_grid.addWidget(tile, 1 + i // per_row, i % per_row)
                self.coinc_tiles[group] = tile
            self.tile_groups = list(groups)
        results = self.last_results or {}
        singles = results.get("singles", {})
        coincidences = results.get("coincidences", {})
        for name, tile in self.singles_tiles.items():
            tile.set_rate(singles[name] / self.last_seconds if name in singles and self.last_seconds else None)
        for group, tile in self.coinc_tiles.items():
            tile.set_rate(coincidences[group] / self.last_seconds if group in coincidences and self.last_seconds else None)

    #A thin bar on the right of the status bar that fills up during each run
    def build_progress_bar(self):
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 1000)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedSize(240, 8)
        self.progress_bar.setStyleSheet(PROGRESS_STYLE)
        self.statusBar().addPermanentWidget(self.progress_bar)
        self.progress_bar.hide()

    #recounts the last run with the current groups and window (only when not collecting)
    #So after taking data you can plot different coincidence groups and timing windows without taking more data
    def redraw_last(self): 
        if self.running:
            return
        if self.last_data is not None:
            times, patterns, channel_of = self.last_data
            window = self.ui.TimingWindowSpinBox.value()
            singles, coincidences = analyze(times, patterns, channel_of, self.selected_groups, window)
            self.last_results = {"singles": singles, "coincidences": coincidences}
        self.redraw_plots()

    #Save one line to the counts CSV. run is blank on an averaged line.
    def save_row(self, singles, coincidences, run="", runs_averaged=1):
        s = self.settings
        new_file = not self.csv_path.exists()
        with open(self.csv_path, "a", newline="") as f:
            writer = csv.writer(f)
            if new_file:
                header = ["Measurement", "Run", "Runs Averaged", "Collection_Time(s)", "Coincidence Window(s)"]
                if s["angles"]:
                    header += ["A HWP Angle(deg)", "B HWP Angle(deg)"]
                writer.writerow(header + list(singles) + list(coincidences))
            values = [self.measurement_number, run, runs_averaged, s["seconds"], 2*s["window"]*1e-9]
            if s["angles"]:
                values += [s["hwp"]["A"], s["hwp"]["B"]]
            writer.writerow(values + list(singles.values()) + list(coincidences.values()))

    #one line with the average counts of all the runs in this measurement
    def save_average(self): 
        results = self.measurement_results
        n = len(results)
        avg_singles = {name: round(sum(r[0][name] for r in results) / n, 3) for name in results[0][0]}
        avg_coincidences = {name: round(sum(r[1][name] for r in results) / n, 3) for name in results[0][1]}
        self.save_row(avg_singles, avg_coincidences, runs_averaged=n)


#------------------------------------------------------------
#We gotta start the code somehow, and end it too
#------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    apply_theme(app)
    window = MainWindow()
    if sys.platform == "darwin":   #macOS: full screen
        window.showFullScreen()
    else:                          #Windows (and Linux): maximized, so the title bar and close button stay visible
        window.showMaximized()
    sys.exit(app.exec())