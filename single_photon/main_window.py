"""The main window: reads the inputs, starts and stops measurements, saves results,
and handles the coincidence group table. Plotting is in plots.py, readout tiles in readouts.py."""

import datetime
import time

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QLabel, QMainWindow, QMessageBox, QTableWidgetItem

from feature_hub.feature import MeasurementInfo, RunData, Timestamps
from feature_hub.hub import FeatureHub
from feature_hub.watermark import set_watermark
from single_photon import config
from single_photon.export import average_counts, new_file_path, save_counts_row
from single_photon.hardware import AcquisitionThread, TimestampUnit
from single_photon.plots import PlotsMixin
from single_photon.readouts import ReadoutsMixin
from extra_features.automation.remote import RemoteMixin
from single_photon.tooltips import TIMING_PLOT_TOOLTIP, TOOLTIPS
from ui_windows.ui_singlephoton_docks import Ui_MainWindow #in the main folder, made from singlephoton_docks.ui

#------------------------------------------------------------
#Main UI Class 
#------------------------------------------------------------
#The plotting methods (plots.py) and readout tile methods (readouts.py), and remote control (remote.py) are inherited from the Mixin classes
class MainWindow(PlotsMixin, ReadoutsMixin, RemoteMixin, QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.AlignmentDock.hide() #hides the alignment tab until turned on from menu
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
        self.last_run = None #(measurement number, run number) that last_results came from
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

        #Sets up plot locations
        self.coinc_plot = self.ui.plotWidget_2
        self.singles_plot = self.ui.plotWidget_3
        self.timing_plot = self.ui.plotWidget
        for plot in (self.coinc_plot, self.singles_plot, self.timing_plot):
            self.setup_plot(plot)
            set_watermark(plot, config.DEMO_MODE)
        self.timing_plot.setToolTip(TIMING_PLOT_TOOLTIP)
        self.build_readouts()
        self.build_progress_bar()

        #Tool tips for every control (the text is in tooltips.py)
        for name, text in TOOLTIPS.items():
            getattr(self.ui, name).setToolTip(text)

        #Demo mode label
        if config.DEMO_MODE:
            demo_label = QLabel("DEMO MODE · fake data")
            demo_label.setStyleSheet("color: white; background: #f47230; border-radius: 4px; padding: 2px 8px; font-weight: 600;")
            self.statusBar().addPermanentWidget(demo_label)

        #Creator tag
        if not config.DEMO_MODE:
            peter_label = QLabel("Made by Peter Krosniak")
            peter_label.setStyleSheet(f"color: {config.INK}; background: {config.PLOT_BACKGROUND}; border-radius: 4px; padding: 2px 8px; font-weight: 600;")
            self.statusBar().addPermanentWidget(peter_label)

        #Features hub: everything the extra features need goes through here
        self.hub = FeatureHub(lambda: config.Save_Folder, self)
        self.hub.feature_failed.connect(self.on_feature_failed, Qt.ConnectionType.QueuedConnection) #Queued: wait until the window is ready before showing a pop-up
        self.hub.demo_data_changed.connect(self.on_demo_data_changed)
        self.hub.load(config.FEATURES)

        self.G2_Setup() #starts with g(2) groups pre-selected 
        self.statusBar().showMessage("Ready")
        self.start_remote() #lets other programs control the app through remote.py

#---------------------------------------------------------------
#Reading inputs, starting the code, and controlling the outputs
#---------------------------------------------------------------
    #send warning message
    def show_problem(self,text):
        if self.remote_quiet:
            self.remote_problems.append(text)
            return
        QMessageBox.warning(self, "Single Photon Counter", text)
    #asks yes/no question, remote command gets "no" plus the question as its error
    def ask_yes_no(self,text):
        if self.remote_quiet:
            self.remote_problems.append(text)
            return False
        reply = QMessageBox.question(self, "Confirm Action", text, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        return reply == QMessageBox.StandardButton.Yes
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
            if not self.ask_yes_no("Two detectors are set to the same channel. Continue anyway?"):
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
            if settings["save"] and self.csv_path is None:
                self.csv_path = new_file_path(settings, "counts", stamp)
                self.file_columns = columns
            if settings["save_times"] and self.times_path is None:
                self.times_path = new_file_path(settings, "detection_times", stamp)
        self.running = True
        self.lock_inputs(True)
        times_path = self.times_path if settings["save_times"] else None
        self.acquisition = AcquisitionThread(self.unit, settings, self.measurement_number, times_path)
        self.acquisition.run_started.connect(self.on_run_started)
        self.acquisition.run_finished.connect(self.on_run_finished)
        self.acquisition.failed.connect(self.on_failed)
        self.acquisition.finished.connect(self.on_acquisition_finished)
        self.hub.measurement_started(MeasurementInfo(self.measurement_number, new_file, settings, demo=config.DEMO_MODE))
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
        self.last_run = (self.measurement_number, run_number)
        self.last_seconds = s["seconds"]
        self.history.append({"measurement": self.measurement_number, "singles": result["singles"], "coincidences": result["coincidences"]})
        if s["average"]:
            self.measurement_results.append((result["singles"], result["coincidences"])) #averaged and saved when measurement ends
        elif s["save"]:
            try:
                save_counts_row(self.csv_path, s, self.measurement_number, result["singles"], result["coincidences"], run=run_number)
            except Exception as e:
                self.error_message = f"Could not save to the CSV file: {e}"
                self.stop()
        self.redraw_plots()
        self.hub.run_finished(RunData(self.measurement_number, run_number, s["seconds"], s["window"], result["singles"], result["coincidences"],
                                      s, demo=config.DEMO_MODE, timestamps=Timestamps(times, patterns, s["channel_of"])))
        self.remote_run_ended(run_number) 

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
        self.hub.measurement_ended(MeasurementInfo(self.measurement_number, self.measurement_number == 1, s, demo=config.DEMO_MODE,
                                                   runs_done=self.run_number, error=self.error_message))
        self.remote_measurement_ended()
        if self.error_message:
            self.show_problem(self.error_message)
        if self.close_when_done:
            self.close() 

    #End of measurement (all runs finished), saves to file
    def end_measurement(self, message):
        s = self.settings
        if s["average"] and s["save"] and self.measurement_results:
            try:
                avg_singles, avg_coincidences = average_counts(self.measurement_results) #one line with the average counts of all the runs in this measurement
                save_counts_row(self.csv_path, s, self.measurement_number, avg_singles, avg_coincidences, runs_averaged=len(self.measurement_results))
            except Exception as e:
                self.error_message = self.error_message or f"Could not save to the CSV file: {e}"
                message = "Stopped: could not save to file"
        self.finish(message)

    #a feature crashed or got stuck, and the hub has already turned it off
    def on_feature_failed(self, name, message):
        title = self.hub.features[name].title if name in self.hub.features else name
        self.show_problem(f"{title} was turned off. Counting is not affected.\n\n{message}")

    #the fake data to use from the next run on
    def on_demo_data_changed(self, make_data):
        self.unit.demo_source = make_data
    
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
                       self.ui.StartPushButton, self.ui.NextMeasurementPushButton, self.ui.AverageRunsCheckBox):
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
        self.stop_remote()
        self.hub.close()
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
        self.select_groups(config.G2CoincidenceGroups)

    #Sets up Bell coincidence groups from button
    def Bell_Setup(self): 
        self.select_groups(config.BellCoincidenceGroups)

    #Automatically updates the selected groups when they change
    def on_group_selection_changed(self): 
        selected_items = self.ui.CoincidenceGroupsSelectionPannel.selectedItems()
        selected_items = sorted(selected_items, key=lambda item: (item.column(), item.row()))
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