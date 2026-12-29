"""Tooltip text for the Main Window: what appears when you hover over each control.
To change a tooltip, edit its text here. The names on the left are the widget names from Designer."""

#General Plot Tool Tip     
PLOT_TOOLTIP = "Scroll or drag to rescale the y axis.\nRight-click to type a range, double-click to auto-scale.\nYou can hide or show graph element by pressing on its icons in the legend."

#Timing Plot Tool Tip
TIMING_PLOT_TOOLTIP = "Scroll or drag to rescale the y axis.\nRight-click to choose which pair of detectors it shows,\nor to type a range. Double-click to auto-scale.\nYou can hide or show graph elements by pressing on its icons in the legend."
#Controls in the window
TOOLTIPS = {
    #Parameters Tool Tips
    "CollectionTimeSpinBox": "Selects how long to gather data for each run.\nAllowed Values: 0.1 to 999.0 seconds",
    "TimingWindowSpinBox": "Selects the plus/mins of the coincidence timing window.\nThe coincidence timing window is 2 times your selected value, which is what gets recorded in the coincidence CSV file.\nAllowed Values: 1 to 999 nanoseconds",
    "RunsSpinBox": "Selects how many data acquisition runs to perform per measurement.\nAllowed Values: 1 to 999 runs",
    "SignalTypeComboBox": "Selects the signal coming from your single photon counting module into the TDC1.\nAllowed Values: TTL or NIM",

    #Detector Tool Tips
    "AComboBox": "Select which TDC1 channel detector A uses.\nAllowed Values: 1, 2, 3, or 4",
    "APrimeComboBox": "Select which TDC1 channel detector A' uses.\nAllowed Values: 1, 2, 3, or 4",
    "BComboBox": "Select which TDC1 channel detector B uses.\nAllowed Values: 1, 2, 3, or 4",
    "BPrimeComboBox": "Select which TDC1 channel detector B' uses.\nAllowed Values: 1, 2, 3, or 4",
    "GraphTypeComboBox": "Select what graph type you want to display. Bar chart shows the last recorded counts. Line chart shows all counts recorded in a measurement.\nChanging the graph does not impact the underlying data. When you press Start the previous graphs are no longer available.\nAllowed Values: Bar Chart or Line Chart",

    #Extra Bell Features Tool Tips
    "AHalfWavePlateDoubleSpinBox": "Select the angle of your A half wave plate. To export this value make sure to select the Export Wave Plate Angles button.\nAllowed Values: -400.00 to 400.00 degrees",
    "BHalfWavePlateDoubleSpinBox": "Select the angle of your B half wave plate. To export this value make sure to select the Export Wave Plate Angles button.\nAllowed Values: -400.00 to 400.00 degrees",
    "AverageRunsCheckBox": "Takes the average number of counts from the runs within a given measurement.\nCoincidences CSV file contains how many runs were averaged. Each individual run is not exported when selected and the run entry for the data is is left blank.",
    "ExportWaveCheckBox": "Adds two columns to the coincidences CSV file that contain the A and B half wave plate angles.\nIf you are exporting to the coincidences CSV actuating this switch after a measurement will stop Next Measurement from working until you press Start.",
    "NextMeasurementPushButton": "Takes an additional measurement and appends the results to existing coincidences and raw data CSV files. Will automatically create new files if no files have been made during the current session.\nActuating Export Wave Plate Angles or Coincidence Groups after a measurement will not allow Next Measurement to be pressed when exporting coincidence CSV files.\nPress Start to make a new coincidence CSV file to use Next Measurement after changing coincidence groups or toggling Export Wave Plate Angles.",
        
    #Extra Options Tool Tips
    "RepeatContinouslyCheckBox": "When selected Start and Next Measurement will continuously take measurements until you press Stop.\nIf exporting to a CSV, each additional measurement will be within the same CSV file, however, a Start input will still create a new CSV to export to before taking the first measurement.",
    "CoincidencesCheckBox": "Creates a CSV file, in the documents folder, that contains run parameters, single counts, and chosen coincidence group counts.\nExported wave plate angles and chosen coincidence groups both change the index and the total number of columns exported to the CSV.\nThe coincidence groups are always exported from left to right, top to bottom.",
    "RawDataCheckBox": "Generates a CSV file, in the documents folder, containing every detection, along with the TDC1's internal reference clock value at the time of each detection.\nThe data is in chronological order relative to the first detection. The TDC1's resolution is 2ns and detections that occur within the same window get identical detection times.\nIf 236 milliseconds elapses with no detections in any channel, equivalent to <50 counts per second across channels, the absolute timing could be off, however, relative detection times are unaffected.",
    "StartPushButton": "Starts a new measurement and create a new CSV file if exporting data.\n Clears all previous graph data.",
    "StopPushButton": "Stops the ongoing measurement after the current run finishes being processed.\nData from finished runs is unaffected and can still be exported.",

    #Coincidence Groups Tool Tips
    "G2PushButton": "Sets the coincidence groups to those needed for a g(2) measurement.\nSelected Groups: AB, AB', BB', and ABB'",
    "BellStatePushButton": "Sets the coincidence groups to those needed for a Bell State measurement.\nSelected Groups: AB, AB', A'B, and A'B'",
    "CoincidenceGroupsSelectionPannel": "Click on any number of coincidence groups to select them. Selected groups are highlighted blue.\nAt least one group must be selected at all times. Selected groups are automatically plotted and exported.\nChanging your selection after a measurement updates the plots but not the CSV values.",
}