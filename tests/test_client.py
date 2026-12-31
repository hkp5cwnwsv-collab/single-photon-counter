"""The script other people use (photon_counter_client.py), talking to the real window.
The client waits for each answer, so it runs in a second thread while Qt keeps running in this one."""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "extra_features/automation/client_and_example"))
import photon_counter_client
from photon_counter_client import CounterError, PhotonCounter

#use(function) connects a client, runs function(counter) in the second thread, and gives back what it returned
@pytest.fixture
def use(window, qtbot, monkeypatch, tmp_path):
    monkeypatch.setattr(photon_counter_client, "TOKEN_FILE", tmp_path / "token", raising=False) #the same file as in conftest.py
    pool = ThreadPoolExecutor(1)
    def go(function):
        def work():
            with PhotonCounter(port=window.remote_server.serverPort(), timeout=10) as counter:
                return function(counter)
        job = pool.submit(work)
        qtbot.waitUntil(job.done, timeout=15000)
        return job.result() #raises here if the function failed
    yield go
    pool.shutdown()

def test_settings(use):
    def script(counter):
        counter.set("runs", 3)
        return counter.get("runs"), counter.get()["runs"]
    assert use(script) == (3, 3)

def test_bell_scan_goes_in_one_file(use, known_photons): #the same steps as example_bell_scan.py
    def script(counter):
        counter.set("groups", "bell")
        counter.set("export_wave_plate_angles", True)
        counter.set("save_coincidences", True)
        files = set()
        for i, angle in enumerate((0, 22.5)):
            counter.set("a_hwp_angle", angle)
            counts = counter.measure(new_file=(i == 0))
            files.add(counter.wait_finished()["counts_file"])
        return counts, files
    counts, files = use(script)
    assert counts["coincidences"] == {"A B": 2, "A B'": 1, "A' B": 0, "A' B'": 0}
    assert len(files) == 1
    assert len(Path(files.pop()).read_text().splitlines()) == 3 #header and two measurements

def test_stop_and_status(use):
    def script(counter):
        counter.set("repeat_continuously", True)
        counter.start()
        running = counter.status()
        first_run = counter.wait_run()["run"]
        counter.stop()
        counter.wait_finished()
        return running["running"], running["runs"], first_run, counter.status()["running"]
    assert use(script) == (True, "continuous", 1, False)

def test_refusals_become_errors(use):
    with pytest.raises(CounterError, match="between 1 and 999"):
        use(lambda counter: counter.set("runs", 0))

def test_help_lists_every_setting(use, window):
    reply = use(lambda counter: counter.help())
    assert "save_raw_data" in reply["settings"]
    listed = {line.split()[0].rstrip(":") for line in reply["commands"]} #"get [name]: ..." becomes "get"
    built_in = {name.removeprefix("remote_cmd_") for name in dir(window) if name.startswith("remote_cmd_")}
    assert built_in <= listed #<= means "all of these are in there", so features can add more
