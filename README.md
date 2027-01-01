# Single Photon Counter

A desktop app for counting single photons and coincidences with an
S-Fifteen TDC1 timestamp unit. It shows live singles and
coincidence rates, bar or line charts of the counts, and an arrival-time histogram,
and it saves the results to CSV files. It's built for the undergraduate quantum
optics experiments in Beck's *Quantum Mechanics: Theory and Experiment*: g⁽²⁾
(single-photon) measurements and Bell's inequality tests. 

Runs on macOS and Windows.

![Single Photon Counter with Bar Charts showing demo mode in dark mode](docs/DemoMode_Main_UI_Dark_Mode_Bar_Charts.png)

![Single Photon Counter with Line Charts showing demo mode in light mode](docs/DemoMode_Main_UI_Light_Mode_Line_Charts.png)

---

## Features

- **Live readouts**: counts per second for each detector and each selected coincidence group.
- **Any coincidence group**: all two-, three- and four-detector combinations of A, B, A′ and B′,
  with one-click presets for **g⁽²⁾** and **Bell State** measurements.
- **Bar or line charts**: the bar chart shows the latest run with √N error bars. The line chart
  shows every run since Start, with dashed lines where each new measurement began.
- **Arrival-time histogram**: the time difference between any two detectors in 2 ns bins, with
  the coincidence window shaded. Use it to check cable delays and choose a window.
- **Re-analysis without new data**: change the coincidence groups or timing window after a run,
  and the plots recount the last run immediately.
- **CSV export**: a counts file with one row per run, or one averaged row per measurement. An
  optional raw data file lists every detection with its timestamp.
- **Bell experiment tools**: record the A and B half-wave plate angles with each measurement,
  and use **Next Measurement** to add the next angle setting to the same file.
- **Demo mode**: generates realistic fake data, so you can try the app without the hardware.
- **Built in tool tip**: Explains what each button does and how it interacts with other features.
- **Movable panels**: drag, resize or pop out the Setup, Singles and Arrival times panels.
- **Light and dark mode**: dark mode is for working in a dark lab.
- **Remote control**: scripts on the same computer can change settings, run measurements and read
  the results. It's off until you turn it on.
- **Extra features**: each one lives in its own folder and can be left out, so the core app stays
  just counts and coincidences.

## Hardware

| Part | Notes |
|---|---|
| S-Fifteen TDC1 timestamp unit | USB connection. 2 ns timing resolution, 4 input channels |
| Single-photon detectors | Tested with Excelitas SPCM-EDU detectors (TTL output). NIM signals are also supported |

For the optical setups, see the laboratories at the back of Beck, M. (2012), *Quantum
Mechanics: Theory and Experiment* (Oxford University Press). More material is at
<https://people.reed.edu/~beckm/QM/>.

---

## Installation

You'll need **Python 3.15** from [python.org](https://www.python.org/downloads/) and
**Git** ([git-scm.com](https://git-scm.com/downloads)). Git is needed even if you download the
code as a ZIP, because `pip` uses it to install the pyS15 library from GitHub.

### macOS

```bash
git clone https://github.com/hkp5cwnwsv-collab/single-photon-counter.git
cd single-photon-counter
python3.15 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python SinglePhotonCode.py
```

### Windows

```bat
git clone https://github.com/hkp5cwnwsv-collab/single-photon-counter.git
cd single-photon-counter
py -3.15 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python SinglePhotonCode.py
```

If PowerShell refuses to run `activate`, run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use Command Prompt instead.

> On Windows, `requirements.txt` installs the `no_compile` version of pyS15, which doesn't
> need a C compiler. On macOS it installs the exact pyS15 version the app was tested with.

After installing, start the app the same way each time: open a terminal in the project folder,
activate the environment (`source .venv/bin/activate` or `.venv\Scripts\activate`), then run
`python SinglePhotonCode.py`.

### Prebuilt apps

Ready-to-run versions for macOS and Windows are on the [Releases](../../releases) page, when
available. They don't need Python.

If macOS says the app **"is damaged and can't be opened"**, that's because it isn't signed
with an Apple developer certificate. Move it to Applications, then run this once in Terminal:

```bash
xattr -cr "/Applications/Single Photon Counter.app"
```

---

## Trying it without the hardware (demo mode)

Open `single_photon/config.py` and set:

```python
DEMO_MODE = True
```

The app then makes up data shaped like the TDC1's. Each channel gets 20,000 random counts per
second, and the channel pairs 1–2 and 3–4 get 3,000 photon pairs per second, with a 2 ns
delay (plus a few hundred 1–4 and 3–2 pairs). An orange **DEMO MODE** tag shows in the status bar, and saved files start with
`DEMO_` so they can't be mixed up with real data. The plots also have **DEMO DATA** written across them.

**Set it back to `DEMO_MODE = False` before taking real measurements.**

---

## Using the app

1. **Connect the TDC1** by USB and close any other program that uses it. Only one program can
   talk to the unit at a time. The app finds the unit automatically.
2. **Parameters**
   - *Collection Time*: length of each run, 0.1–999 s.
   - *Coincidence Window ±*: half-width of the window in ns. A setting of 5 means
     detections within ±5 ns, a 10 ns window in total.
   - *Number of Runs*: runs per measurement.
   - *Detector Signal Type*: TTL (default) or NIM.
   - *Repeat until Stop*: keeps taking runs until you press Stop.
3. **Detector Channels**: pick which TDC1 input (1–4) each detector A, B, A′ and B′ is wired to.
4. **Coincidence Groups**: click groups to select or deselect them, or use the **g(2)** or
   **Bell State** preset.
5. **Export Options**: tick *Save Coincidences to CSV* and/or *Save Raw Data to CSV*.
6. Press **Start**. The status bar shows the run number, the time left and a progress bar.
   **Stop** ends the measurement after the current run finishes, and nothing already collected
   is lost. The **Measurement** menu has the same buttons, with the shortcuts F5 (Start), F6 (Stop)
   and F7 (Next Measurement).

### Bell's inequality measurements

1. Press **Bell State** to select A B, A′ B, A B′ and A′ B′.
2. Tick **Export Wave Plate Angles** and enter the A and B half-wave plate angles.
3. Press **Start** for the first angle setting. This creates a new CSV file.
4. Rotate the wave plates, enter the new angles, and press **Next Measurement**. The results are
   added to the same file as the next measurement number. Repeat for each setting.

Tick **CSV Run Averaging** to save one averaged row per measurement instead of one row per run.

> Next Measurement adds rows to the file that's already open, so the columns must stay the
> same. If you change the coincidence groups or the wave plate option, press **Start** to begin
> a new file.

### Working with the plots

| Action | Result |
|---|---|
| Scroll or drag on a plot | Rescale the y-axis |
| Double-click | Return to automatic scaling |
| Right-click | Type an exact y-axis range |
| Right-click the arrival-time plot → **Show pair** | Choose which two detectors it compares |
| Click an entry in a legend | Hide or show that group (the scale adjusts to what's left) |
| **Select Graph Type** | Switch between bar chart and line chart |

### Arranging the window

The Setup, Singles and Arrival times panels can be moved around the coincidences plot:

| Action | Result |
|---|---|
| Drag a panel by its title | Move it to another side of the window, or out into its own window |
| Click the small button at the right of a panel's title | Pop the panel out, or put it back |
| Drag the line between two panels | Resize them |

The panels go back to their usual places each time the app opens.

### Dark mode
The default color scheme is now dark mode

Open `single_photon/config.py`, set `DARK_MODE = False`, and restart the app. This changes the window,
the plots and the readout tiles.

---

## Output files

Files are saved to **Documents/Coincidence Data**, which is created automatically. File
names include the settings and the start time, for example:

```
Number_Of_Runs_10_Collection_Time_1_Window_Time(ns)_10_counts_2026-12-27_14-05-31.csv
Number_Of_Runs_10_Collection_Time_1_Window_Time(ns)_10_detection_times_2026-12-27_14-05-31.csv
```

The window in the file name is the **total** window width in ns (2 × the ± setting).

### Counts file (`..._counts_...csv`)

| Column | Meaning |
|---|---|
| Measurement | Measurement number (goes up with each Next Measurement) |
| Run | Run number, blank on averaged rows |
| Runs Averaged | 1 for single runs, otherwise the number of runs averaged |
| Collection_Time(s) | Length of each run in seconds |
| Coincidence Window(s) | Total window width in **seconds** (±5 ns → `1e-08`) |
| A HWP Angle(deg), B HWP Angle(deg) | Only when *Export Wave Plate Angles* is ticked |
| A, B, A', B' | Singles counts for each detector |
| *one column per group* | Coincidence counts, in table order (top to bottom), left to right |

Counts are totals per run, not rates. Divide by the collection time to get counts per second.
Averaged values are rounded to 3 decimal places.

### Raw data file (`..._detection_times_...csv`)

One row per detection, in time order: `Measurement, Run, Detector, Channel, Time(ns)`.
Times come from the TDC1's internal clock and are in 2 ns steps. Use the differences between
times; the absolute values have no meaning on their own. Raw data files grow quickly, since
40,000 counts per second is about 1 MB per second.

---

## Remote control

Other programs on the same computer can run the app: change settings, start and stop measurements,
wait for them to finish, and read the results. To turn it on, set `REMOTE_ENABLED = True` in
`single_photon/config.py` and restart the app. The status bar then shows **Remote: port 50025**.

To try it, leave the app open and run this in a second terminal. Type commands such as `status` or
`start` at the `>` prompt:

```bash
python extra_features/automation/client_and_example/photon_counter_client.py
```

Only programs on this computer that know the app's token can connect. The app saves a new token in your
home folder each time it opens, and the Python client reads it for you.

The [remote control guide](extra_features/automation/README.md) lists every command and setting, and
shows how to connect from Python, MATLAB or LabVIEW. `example_bell_scan.py`, next to the client, takes
one measurement for each pair of wave plate angles.

## Extra features

Extra features are kept apart from the core app. Each one has its own folder in `extra_features` and
works in the background, and if one crashes or gets stuck, it's turned off and counting carries on.

`FEATURES` in `single_photon/config.py` lists the ones the app loads:

```python
FEATURES = ["running_totals"]  # use [] for only the core app: counts and coincidences
```

| Name | What it does |
|---|---|
| [`running_totals`](extra_features/running_totals/README.md) | Adds up the counts of every run since Start and works out the average rates. Also the example to copy for a new feature |

A feature in the list starts turned off. The window behind the **Extra Features** button isn't finished yet,
so for now features are turned on through [remote control](#remote-control):

```
feature_on running_totals
start
wait_finished
wait_feature running_totals
running_totals.totals
```

---

## How coincidences are counted

For each detection on the **first** detector of a group, the app looks for a detection on each
of the other detectors within ± the timing window. If every other detector has one, that
counts as one coincidence. For two-detector groups this is the usual definition. For three-
and four-detector groups, each detector is compared against the first one, so the other two
can be up to twice the ± window apart from each other.

The arrival-time histogram plots (second detector's time − first detector's time) for all
pairs within a few windows of each other. A real photon-pair signal shows up as a sharp peak.
The peak's position is the relative cable and electronics delay between the two detectors, and
it should sit inside the shaded window.

## Known limitations

- **Very low count rates.** The TDC1's clock wraps around every 268 ms. If no detection arrives
  on *any* channel for about 235 ms, the wrap can be missed. Times in the raw data file after
  such a gap can then be off by a multiple of 268 ms. Counts and coincidences are not affected.
  This only happens with almost no light, for example with the detectors covered.
- **Timing resolution** is 2 ns, so detections less than 2 ns apart can get the same timestamp.
- **The line chart** shows at most 8 coincidence groups.
- **Not finished yet:** the **Extra Features** button, **View → Extra features...** and
  **File → Name export files...** don't do anything yet.

---

## Project files

| File | What it is |
|---|---|
| `SinglePhotonCode.py` | Starts the app. Run this file |
| `theme_studio.py` | Colors and styling, light and dark |
| `theme.py` | The original light theme (not used now, see [Changing settings](#changing-settings)) |
| `requirements.txt` | Exact package versions to install |
| `single_photon/analysis.py` | Counting singles and coincidences, arrival-time histogram |
| `single_photon/config.py` | Settings: device, detectors, group presets, save folder, colors, `DARK_MODE`, `DEMO_MODE`, `FEATURES`, remote control |
| `single_photon/export.py` | Saving the CSV files |
| `single_photon/hardware.py` | TDC1 connection and the background thread that takes runs |
| `single_photon/main_window.py` | The window: inputs, Start/Stop/Next Measurement, group table |
| `single_photon/plots.py` | Charts, histogram and y-axis rescaling |
| `single_photon/readouts.py` | Readout tiles and progress bar |
| `single_photon/tooltips.py` | Hover text for every control |
| `ui_windows/singlephoton_docks.ui` | Qt Designer file for the window layout |
| `ui_windows/ui_singlephoton_docks.py` | Window layout, generated from `singlephoton_docks.ui`. Don't edit it by hand |
| `ui_windows/singlephoton.ui`, `ui_singlephoton.py` | The version 1.0.0 layout (not used now) |
| `ui_windows/alignment_page.ui` | Layout for a planned alignment view (not used yet) |
| `feature_hub/` | Loads the extra features, sends them the data, and turns off any that fail |
| `extra_features/demo_mode/demo.py` | Fake data for demo mode |
| `extra_features/running_totals/` | The example extra feature |
| `extra_features/automation/controls.py` | The names of the settings that scripts can read and change |
| `extra_features/automation/remote.py` | Remote control: lets other programs run the app |
| `extra_features/automation/client_and_example/` | `photon_counter_client.py` for your own scripts, and `example_bell_scan.py` |
| `tests/`, `conftest.py`, `pytest.ini` | Automatic tests, see [Running the tests](#running-the-tests) |

### Changing settings

The settings in `single_photon/config.py` control:

- `Device_Path`: leave as `None` to find the TDC1 automatically, or set it to the unit's address,
  e.g. `"/dev/cu.usbmodem14101"` (macOS) or `"COM3"` (Windows). To find the address, look in
  Device Manager → Ports on Windows, or run `ls /dev/cu.usbmodem*` on macOS.
- `G2CoincidenceGroups`, `BellCoincidenceGroups`: what the preset buttons select.
- `TimingPairs`: the pairs offered in the arrival-time plot's menu.
- `DEMO_MODE`: fake data on or off. The fake count rates are the `DEMO_...` values in
  `extra_features/demo_mode/demo.py`.
- `LINE_COLORS`: plot and readout colors.
- `DARK_MODE`: dark window and plots.
- `FEATURES`: the [extra features](#extra-features) the app loads.
- `REMOTE_ENABLED`, `REMOTE_PORT`: [remote control](#remote-control).

To use Qt's plain default look, delete the `apply_theme(app, dark=config.DARK_MODE)` line near the
bottom of `SinglePhotonCode.py`. To use the original theme instead, change that line to
`apply_theme(app)`, change `from theme_studio import apply_theme` to `from theme import apply_theme`,
and keep `DARK_MODE = False`.

### Editing the window layout

```bash
# edit and save
pyside6-designer ui_windows/singlephoton_docks.ui
# regenerate the layout file
pyside6-uic ui_windows/singlephoton_docks.ui -o ui_windows/ui_singlephoton_docks.py
```

Keep the widget names (`StartPushButton`, `plotWidget_2` and so on) the same, because the
program looks up widgets by name. The three plots are `PlotWidget`s from pyqtgraph, promoted
in Designer.

### Running the tests

```bash
python -m pytest
```

Run this after changing the code. The tests use fake data, so they don't need the TDC1. pytest is
installed along with everything else in `requirements.txt`.

### Building a standalone app

```bash
pip install pyinstaller
pyinstaller --windowed --name "Single Photon Counter" --hidden-import extra_features.running_totals.feature SinglePhotonCode.py
```

PyInstaller only packs the files it sees being imported, and extra features are loaded by name while the
app runs. That's why each name in `FEATURES` needs its own `--hidden-import`. With `FEATURES = []`, leave
that part out.

The app appears in the `dist` folder. Build the macOS app on a Mac and the Windows app on a
Windows PC, since PyInstaller can't build for another operating system.

---

## Acknowledgments

- [pyS15](https://github.com/s-fifteen-instruments/pyS15) by S-Fifteen Instruments, for
  communicating with the TDC1.
- [PySide6](https://doc.qt.io/qtforpython-6/) (Qt for Python) and
  [pyqtgraph](https://www.pyqtgraph.org/) for the interface and plots.
- Beck, M. (2012). *Quantum Mechanics: Theory and Experiment*. Oxford University Press.
- Claude (Anthropic) for debugging, code validation, and cross-platform support.

## License

MIT License. See [LICENSE](LICENSE).

## Author

Peter Krosniak ([GitHub](https://github.com/hkp5cwnwsv-collab)). For bug reports and
questions, please open an [issue](../../issues).
