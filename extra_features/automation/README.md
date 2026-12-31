# Remote control

Remote control is off until you turn it on: set 'REMOTE_ENABLED = True in `single_photon/config.py`, then restart the app.

While the Single Photon Counter app is open, other programs on the same computer can run it:
change settings, start and stop measurements, wait for them to finish, and read the results.
The status bar shows **Remote: port 50025** when this is on.

## From Python

Copy `photon_counter_client.py` next to your script. It reads the token (see below) for you. It only uses Python's standard library,
so any Python 3 works, inside or outside the app's virtual environment.

```python
from photon_counter_client import PhotonCounter

with PhotonCounter() as counter:
    counter.set("groups", "bell")
    counter.set("collection_time", 5.0)
    counter.set("save_coincidences", True)
    counter.start()                      # like pressing Start
    summary = counter.wait_finished()    # waits until the measurement ends
    print(counter.last_counts()["coincidences"])
    print("Saved to", summary["counts_file"])
```

`example_bell_scan.py` takes a measurement for each pair of wave plate angles, all in one CSV file.

To try commands by hand, run `python photon_counter_client.py` and type them at the `>` prompt.

## From other programs (MATLAB, LabVIEW, ...)

Open a TCP connection to `127.0.0.1`, port `50025`. The first line must be `token`, a space, and the text in the file `.single_photon_counter_token` in your home folder.The app makes a new token each time it opens, so read the time each time you connect. If the token is wrong, the app replies with an error and disconnects. 

After that, send one command per line, ending with a newline.
Each command gets one line back, written as JSON:

```
→ token 0123456789abcdef0123456789abcdef
← {"ok": true}
→ set a_hwp_angle 22.5
← {"ok": true, "name": "a_hwp_angle", "value": 22.5}
→ set runs 0
← {"ok": false, "error": "runs must be between 1 and 999"}
```

## Commands

| Command | What it does |
|---|---|
| `ping` | Checks the connection (replies `"reply": "pong"`) |
| `help` | Lists the commands and setting names |
| `get` / `get name` | Every setting's value, or one setting's |
| `set name value` | Changes a setting (see below) |
| `start` | New measurement in new CSV files, like the Start button |
| `next_measurement` | New measurement added to the current CSV files, like Next Measurement |
| `stop` | Ends the measurement after the current run |
| `status` | Whether a measurement is running, its number, and the current run |
| `wait_finished` | Replies when the measurement ends, with `runs_done`, `error`, `counts_file`, `raw_data_file` |
| `wait_run` | Replies when the next run ends, with its counts |
| `last_counts` | The last run's `singles` and `coincidences`, as counts and per second |
| `histogram` | The last run's arrival time histogram: `dt_ns` (bin centres) and `counts` |
| `features` | The extra features in this version of the app, whether each is on, and any problems |
| `feature_on name` / `feature_off name` | Turns an extra feature on or off |
| `wait_feature name` | Replies when the feature has used all the data it was given, with `last_file`, the last file it saved |
| `quit` | Closes the app (after the current run, if one is running) |

## Extra features
A feature's commands and settings only exist while it is on, and start with its name. `help` lists the ones you can use now.
Features work in the background, so send `wait_feature` after `wait_finished` and before asking for their results:
```python
counter.feature_on("running_totals")
counter.start()
counter.wait_finished()
counter.wait_feature("running_totals")
print(counter.command("running_totals.totals"))
```
To give your own feature remote commands, fill in `COMMANDS` and `SETTINGS` in the `remote_commands.py` file in its folder.

## Settings

| Name | Values |
|---|---|
| `collection_time` | seconds, 0.1 to 999 |
| `timing_window` | ± ns, whole numbers 1 to 999 |
| `runs` | whole numbers 1 to 999 |
| `signal_type` | `TTL` or `NIM` |
| `channel_A`, `channel_B`, `channel_A'`, `channel_B'` | 1 to 4 |
| `groups` | `g2`, `bell`, or a list such as `["A B", "A' B'", "A B B'"]` |
| `graph_type` | `BarChart` or `LineChart` |
| `timing_pair` | which pair the arrival time plot shows, e.g. `"A B"` |
| `a_hwp_angle`, `b_hwp_angle` | degrees, -400 to 400 |
| `average_runs`, `export_wave_plate_angles`, `repeat_continuously`, `save_coincidences`, `save_raw_data` | `true` or `false` |

Values are written as JSON: numbers as they are, `true`/`false` in lowercase, text in "quotes" and lists in [brackets].
Single words such as `NIM` or `bell` also work without quotes.

## Good to know

- **Settings are locked during a measurement**, the same as in the window. Only `graph_type` and `timing_pair`
  can change while one is running. Send `wait_finished` (or `stop`) first.
- **Problems come back as errors instead of pop-ups.** For example, if two detectors are set to the same channel,
  `start` replies with an error that says so. If a measurement fails partway, such as the USB cable coming out,
  `wait_finished` reports the error and the window also shows it.
- **You can use the window and a script at the same time.** Everything a script changes shows up in the window.
- **Only programs on this computer can connect.** The app listens on 127.0.0.1, which other computers can't reach.
- **Only programs that know the token can send commands.** This keeps out web pages and other users on this computer. It doesn't keep out other programs you run yourself, because they can read the token file too. 
- **To change the port or turn this off,** edit `REMOTE_PORT` or `REMOTE_ENABLE` in `single_photon/config.py`
