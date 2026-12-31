"""The plots (plots.py): rescaling the y axis, hiding bars from the legend, and what gets drawn."""

from single_photon import config

def y_range(plot):
    return plot.getViewBox().viewRange()[1]

def bar_heights(plot):
    return [item.opts["height"][0] for item in plot.getPlotItem().items if type(item).__name__ == "BarGraphItem"]

def test_bars_show_the_counts(window, measure, known_photons):
    measure()
    assert bar_heights(window.singles_plot) == [4, 3, 0, 1] #A, B, A', B'

def test_your_own_scale_survives_new_data(window, measure, known_photons):
    plot = window.singles_plot
    window.on_manual_y(plot) #what a scroll or drag calls
    plot.setYRange(0, 500, padding=0)
    measure()
    assert y_range(plot) == [0, 500]
    window.auto_scale(plot) #what a double-click calls
    assert y_range(plot)[1] < 50 #back to fitting the tallest bar, which is 4

def test_changing_graph_type_goes_back_to_automatic(window):
    window.on_manual_y(window.singles_plot)
    window.ui.GraphTypeComboBox.setCurrentText("LineChart")
    assert not window.singles_plot.manual_y

def test_hidden_bar_stays_hidden_after_a_new_run(window, measure, known_photons):
    plot = window.singles_plot
    measure()
    first_bar = next(item for item in plot.getPlotItem().items if type(item).__name__ == "BarGraphItem")
    first_bar.setVisible(False) #what clicking A in the legend does
    assert plot.hidden == {"A"}
    measure()
    bars = [item for item in plot.getPlotItem().items if type(item).__name__ == "BarGraphItem"]
    assert [bar.isVisible() for bar in bars] == [False, True, True, True]

def test_arrival_time_plot_follows_the_chosen_pair(window, measure, known_photons):
    measure()
    for pair in config.TimingPairs:
        window.set_timing_pair(pair)
        first, second = pair.split()
        assert f"({second} − {first})" in window.timing_plot.getPlotItem().titleLabel.text

def test_changing_the_window_recounts_the_last_run(window, measure, known_photons):
    measure()
    assert window.last_results["coincidences"]["A B"] == 2
    window.ui.TimingWindowSpinBox.setValue(3) #the pair that is 4 ns apart no longer counts
    assert window.last_results["coincidences"]["A B"] == 1
