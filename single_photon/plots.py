"""Drawing the three plots: bar and line charts, the arrival time histogram, legends,
and rescaling the y axis."""

import numpy as np
import pyqtgraph as pg
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QDoubleSpinBox, QFormLayout, QMenu

from single_photon.analysis import analyze, timing_histogram
from single_photon import config
from single_photon.tooltips import PLOT_TOOLTIP

pg.setConfigOptions(antialias=True, background=config.PLOT_BACKGROUND, foreground=config.MUTED) #changes global default plot style to have uniform plots

#------------------------------------------------------------
#Plots (part of the main window; MainWindow inherits these methods)
#------------------------------------------------------------
class PlotsMixin:
    #Sets up plot, plot is static, only displayed data changes
    def setup_plot(self,plot): 
        plot.setBackground(config.PLOT_BACKGROUND)
        plot.setMouseEnabled(x=False, y=True) #scroll or drag on a plot to rescale its y axis (x stays fixed)
        plot.setLimits(yMin=0) #counts can't be negative, so never scroll below 0
        plot.manual_y = False #becomes True once the user rescales this plot, so new data doesn't undo it
        plot.hidden = set() #names hidden by clicking their legend entry
        plot.getViewBox().sigRangeChangedManually.connect(lambda axes, p=plot: self.on_manual_y(p))
        plot.scene().sigMouseClicked.connect(lambda event, p=plot: self.on_plot_clicked(p, event))
        plot.setToolTip(PLOT_TOOLTIP)
        plot.setMenuEnabled(False)
        plot.hideButtons()
        plot.showGrid(x=False, y=True, alpha=0.12)
        for side in ("left", "bottom"):
            axis = plot.getAxis(side)
            axis.setTextPen(config.MUTED)
            axis.setPen(pg.mkPen(config.PLOT_LINES))
        plot.addLegend(offset=(12, 4), labelTextColor=config.INK, brush=pg.mkBrush(config.PLOT_BACKGROUND))

    #draws the labels on the plots
    def start_plot(self, plot, title, x_label, y_label): 
        plot.clear() #clears a plot before drawing
        plot.setTitle(title, color=config.INK, size="12pt")
        plot.setLabel("left", y_label, color=config.MUTED)
        plot.setLabel("bottom", x_label, color=config.MUTED)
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
            color = config.LINE_COLORS[i] if i < len(config.LINE_COLORS) else "#9aa3ad" #same colors as the line chart and the tiles
            bar = pg.BarGraphItem(x=[i], height=[value], width=0.6, brush=pg.mkBrush(color), pen=pg.mkPen(None))
            error_bar = pg.ErrorBarItem(x=np.array([i]), y=np.array([value]), top=np.array([error]), bottom=np.array([error]),
                                        beam=0.12, pen=pg.mkPen(config.INK, width=1))
            text = f"{value:,.0f}" if value == int(value) else f"{value:,.1f}"
            value_label = pg.TextItem(text, color=config.INK, anchor=(0.5, 1.1))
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
        names = names[:len(config.LINE_COLORS)] #at most 8 lines stay readable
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
            color = config.LINE_COLORS[i] #color stays tied to the group's position, matching its readout tile
            line = plot.plot(x, y, name=name, pen=pg.mkPen(color, width=2), connect="finite",
                      symbol=None if many else "o", symbolSize=8, symbolBrush=color, 
                      symbolPen=pg.mkPen(config.PLOT_BACKGROUND, width=1.5))
            self.watch_legend(plot, line, name) #remember hidden lines across runs, like the bars
        for i in range(1, len(self.history)):
            if self.history[i]["measurement"] != self.history[i - 1]["measurement"]:
                plot.addItem(pg.InfiniteLine(pos=i + 0.5, angle=90, pen=pg.mkPen("#b0b0b0", width=1, style=Qt.PenStyle.DashLine),
                                             label=f"M{self.history[i]['measurement']}", labelOpts={"color": config.MUTED, "position": 0.82}))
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
                  brush=pg.mkBrush(37, 125, 224, 150), pen=pg.mkPen(config.BAR_COLOR, width=1.5))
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
                for pair in config.TimingPairs:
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
            self.line_draw_charts(self.singles_plot, "singles", config.Detectors, "Singles")
        else:
            results = self.last_results or {}
            coincidences = results.get("coincidences", {})
            singles = results.get("singles", {})
            self.bar_draw_charts(self.coinc_plot, groups, [coincidences.get(g, 0) for g in groups], "Coincidences")
            self.bar_draw_charts(self.singles_plot, config.Detectors, [singles.get(d, 0) for d in config.Detectors], "Singles")

        histogram = None #worked out here from the last run, so changing the pair redraws it straight away
        if self.last_data is not None:
            times, patterns, channel_of = self.last_data
            histogram = timing_histogram(times, patterns, channel_of, self.timing_pair, window)
        
        self.draw_timing_histogram(self.timing_plot, histogram, window)
        self.update_readouts(groups)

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
