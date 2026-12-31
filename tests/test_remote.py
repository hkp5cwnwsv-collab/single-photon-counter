"""Remote control (remote.py): connects like an outside program and sends real commands."""

import json
import socket

import pytest

def test_ping(send):
    assert send("ping") == {"ok": True, "reply": "pong"}

@pytest.mark.parametrize("name, value", [
    ("collection_time", 0.5), ("timing_window", 7), ("runs", 4), ("signal_type", "NIM"),
    ("channel_A", 2), ("channel_B", 1), ("channel_A'", 4), ("channel_B'", 3), ("groups", ["A B"]),
    ("graph_type", "LineChart"), ("timing_pair", "A B'"), ("a_hwp_angle", 22.5), ("b_hwp_angle", -45.0),
    ("average_runs", True), ("export_wave_plate_angles", True), ("repeat_continuously", True),
    ("save_coincidences", True), ("save_raw_data", True),
])
def test_every_setting_can_be_changed(send,name,value):
    assert send(f"set {name} {json.dumps(value)}")["ok"]
    assert send(f"get {name}")["value"] == value

@pytest.mark.parametrize("command", ["set runs 0", "set runs 1.5", "set groups nope", "set nothing 3", "max silly", "last_counts", "wait_run"])
def test_bad_commands_get_an_error(send,command):
    reply = send(command)
    assert not reply["ok"]
    assert "Error:" not in reply["error"] #error means bug, refusal means code works

def test_whole_measurement(send):
    send("set runs 2")
    send("set save_coincidences true")
    assert send("start")["ok"]
    summary = send("wait_finished")
    assert summary["ok"], summary
    assert summary["runs_done"] == 2
    assert summary["counts_file"]
    assert send("last_counts")["run"] == 2
    assert send("histogram")["ok"]

def test_problems_come_back_as_text_not_popups(send, popups):
    send("set channel_B 1")
    reply = send("start")
    assert "same channel" in reply["error"]
    assert popups == []

def test_settings_are_locked_during_a_measurement(send):
    send("start")
    assert not send("set runs 5")["ok"]
    assert send("set graph_type LineChart")["ok"]

def test_last_counts_during_a_run_has_the_right_run_number(send, window, qtbot):
    send("set collection_time 0.3")
    send("set runs 2")
    send("start")
    qtbot.waitUntil(lambda: window.run_number == 2, timeout=10000)
    reply = send("last_counts")
    assert reply["run"] == 1
    assert reply["singles"] == window.history[0]["singles"]

def test_without_the_token_nothing_runs(window, qtbot):
    runs = window.ui.RunsSpinBox.value()
    with socket.create_connection(("127.0.0.1", window.remote_server.serverPort())) as stranger:
        stranger.sendall(b"POST / HTTP/1.1\nset runs 7\n") #what a website could send
        qtbot.wait(300)
        assert b"Wrong or missing token" in stranger.recv(65536)
    assert window.ui.RunsSpinBox.value() == runs

