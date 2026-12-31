"""Every setting in the window, by name, so other code can read and change them.
Remote control (remote.py) uses these names, and a settings file can use the same ones later."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDoubleSpinBox

from single_photon import config 
#BellCoincidenceGroups, G2CoincidenceGroups, TimingPairs

#name: (widget name from Designer, kind of control)
CONTROLS = { 
    #Parameters
    "collection_time": ("CollectionTimeSpinBox", "number"),
    "timing_window":    ("TimingWindowSpinBox", "number"),
    "runs": ("RunsSpinBox", "number"),
    "signal_type":  ("SignalTypeComboBox", "choice"),
    #Detector Channel
    "channel_A":    ("AComboBox", "channel"),
    "channel_B":    ("BComboBox", "channel"),
    "channel_A'":   ("APrimeComboBox", "channel"),
    "channel_B'":   ("BPrimeComboBox", "channel"),
    "graph_type":   ("GraphTypeComboBox", "choice"),
    #Coincidence groups and timing pair
    "groups":   (None, "groups"),
    "timing_pair":  (None, "pair"),
    #Extra Bell Features
    "a_hwp_angle":  ("AHalfWavePlateDoubleSpinBox", "number"),
    "b_hwp_angle":     ("BHalfWavePlateDoubleSpinBox", "number"),
    "average_runs": ("AverageRunsCheckBox", "switch"),
    "export_wave_plate_angles": ("ExportWaveCheckBox", "switch"),
    #Export Options
    "repeat_continuously":  ("RepeatContinouslyCheckBox", "switch"),
    "save_coincidences":    ("CoincidencesCheckBox", "switch"),
    "save_raw_data":    ("RawDataCheckBox", "switch")
}

#Changes what plots are shown, its independent of measurement process. everything else gets locked during measurement
CHANGE_WHILE_RUNNING = {"graph_type","timing_pair"}

#Gets current val of any widget
def get_control(window,name):
    if name in window.feature_controls: #a feature's setting: (get, set)
        return window.feature_controls[name][0]()
    if name not in CONTROLS:
        raise ValueError(f"Unknown setting '{name}'. Settings: {', '.join([*CONTROLS, *window.feature_controls])}")
    widget_name, kind = CONTROLS[name]
    if kind == "groups":
        return list(window.selected_groups)
    if kind == "pair":
        return window.timing_pair
    widget = getattr(window.ui, widget_name)
    if kind == "number":
        return widget.value()
    if kind == "channel":
        return int(widget.currentText())
    if kind == "choice":
        return widget.currentText()
    return widget.isChecked()

#Changes window setting, raises ValueError + reason if val not allowed
def set_control(window, name, value):
    if name in window.feature_controls:
        window.feature_controls[name][1](value)
        return
    if name not in CONTROLS:
        raise ValueError(f"Unknown setting '{name}'. Settings: {', '.join([*CONTROLS, *window.feature_controls])}")
    widget_name, kind = CONTROLS[name]
    widget = getattr(window.ui, widget_name) if widget_name else None

    if kind == "number": #spin boxes: must be in box range (runs and window require ints)
        if isinstance(value, bool) or not isinstance(value, (int,float)):
            raise ValueError(f"{name} must be a number")
        if not widget.minimum() <= value <= widget.maximum():
            raise ValueError(f"{name} must be between {widget.minimum():g} and {widget.maximum():g}")
        if isinstance(widget, QDoubleSpinBox):
            widget.setValue(value)
        elif value !=int(value):
            raise ValueError(f"{name} must be a whole number")
        else:
            widget.setValue(int(value))

    elif kind in ("choice", "channel"): #drop down
        index = widget.findText(str(value))
        if index <0:
            options = [widget.itemText(i) for i in range(widget.count())]
            raise ValueError(f"{name} must be one of {', '.join(options)}")
        widget.setCurrentIndex(index)

    elif kind == "switch": #checkboxes
        if not isinstance(value, bool):
            raise ValueError(f"{name} must be true or false")
        widget.setChecked(value)

    elif kind == "groups": #g2, bell, or any list from table
        if value == "g2":
            value = config.G2CoincidenceGroups
        elif value == "bell":
            value = config.BellCoincidenceGroups
        table = window.ui.CoincidenceGroupsSelectionPannel
        if isinstance(value, str) or not isinstance(value, (list, tuple)) or not value:
            raise ValueError('groups must be "g2", "bell", or a list of groups such as ["A B", "A\' B\'"]')
        unknown = [g for g in value if not isinstance(g,str) or not table.findItems(g, Qt.MatchFlag.MatchExactly)]
        if unknown:
            raise ValueError(f"Unknown coincidence group(s): {unknown}")
        window.select_groups(value)

    elif kind == "pair": #arrival time plot
        if value not in config.TimingPairs:
            raise ValueError(f"timing_pair must be one of {', '.join(config.TimingPairs)}")
        window.set_timing_pair(value)