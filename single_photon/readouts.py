"""The readout tiles above the big plot (counts per second for each detector and group)
and the progress bar in the status bar."""

from PySide6.QtWidgets import QFrame, QGridLayout, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from single_photon import config

#------------------------------------------------------------
#Tiles and Progress Bar 
#------------------------------------------------------------
#Dynamic elements dont really work with Designer so they are made separately (same reason why code handles all the plotting and UI has a widget to place it in)
#If place in ui_SinglePhoton.py file it would delete it when recompiled
#Their characteristics are not in theme.py since if that file is removed they would be incorrect 

TILE_STYLE = f"""
QFrame#ReadoutTile {{ background: {config.PLOT_BACKGROUND}; border: 1px solid {config.CARD_BORDER}; border-radius: 10px; }}
QLabel#TileName {{ color: {config.MUTED}; font-size: 13px; font-weight: 600; background: transparent; border: none; }}
QLabel#TileValue {{ color: {config.INK}; font-size: 26px; font-weight: 600; background: transparent; border: none; }}
QLabel#TileUnit {{ color: {config.MUTED}; font-size: 11px; background: transparent; border: none; }}
""" 
PROGRESS_STYLE = f"""
QProgressBar {{ background: {config.CARD_BORDER}; border: none; border-radius: 4px; }}
QProgressBar::chunk {{ background: {config.BAR_COLOR}; border-radius: 4px; }}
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
#Readout Panel and Progress Bar (part of the main window; MainWindow inherits these methods)
#------------------------------------------------------------
class ReadoutsMixin:
    #Puts a panel of readout tiles above the big plot: the detectors in the first row,
    #the selected coincidence groups below (rebuilt whenever the groups change)
    def build_readouts(self):
        self.readout_panel = QWidget()
        self.readout_panel.setStyleSheet(TILE_STYLE)
        self.readout_grid = QGridLayout(self.readout_panel)
        self.readout_grid.setContentsMargins(0, 0, 0, 0)
        self.readout_grid.setSpacing(8)
        for i, name in enumerate(config.Detectors):
            tile = ReadoutTile(name, config.LINE_COLORS[i], "counts/s")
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
            per_row = max(len(config.Detectors), 6)
            for i, group in enumerate(groups):
                color = config.LINE_COLORS[i] if i < len(config.LINE_COLORS) else "#9aa3ad"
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