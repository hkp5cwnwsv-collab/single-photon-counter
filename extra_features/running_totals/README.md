# Running Totals
This feature serves as an example for you to base any feature you want to make on.

Adds up the counts of every run since **Start** was pressed, and works out the average rate for each detector
and coincidence group. It is also the example to copy when making a new feature.

- **Beck labs:** any lab with several runs.
- **Data it uses:** counts only.
- **File it saves:** `running_totals_totals_<date>.csv`, when saving coincidences is turned on in the main window.
  The core counts file is not changed.
- **Demo data:** "Steady pairs", 1000 pairs per second on A and B.
- **Remote command:** `running_totals.totals`
- **To include it in the app:** add `"running_totals"` to `FEATURES` in `single_photon/config.py`.

Changing the timing window between measurements still adds to the same totals. Press Start to begin again.
