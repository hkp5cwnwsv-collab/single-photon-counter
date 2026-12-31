"""Shared setup for every test. pytest reads this file by itself.
A function marked @pytest.fixture is a setup step: a test asks for it by putting its name in the brackets."""

import json
import os
import socket

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen") #windows are mode but never shown. Has to be set before Qt import

import numpy as np
import pytest
from PySide6.QtWidgets import QMessageBox

from single_photon import config, hardware
from single_photon.main_window import MainWindow

#used by every test automatically, nothing touches real TDC1 or real data
@pytest.fixture(autouse=True)
def safe_settings(monkeypatch, tmp_path): #monkeypath undoes its changes after each text, tmp_path is new empty folder
    monkeypatch.setattr(config, "DEMO_MODE", True)
    monkeypatch.setattr(config, "Save_Folder", tmp_path)
    monkeypatch.setattr(config, "REMOTE_PORT", 0) #0 = any free port, so tests work when the app is open
    monkeypatch.setattr(config, "REMOTE_ENABLED", True)
    monkeypatch.setattr(config, "REMOTE_TOKEN_FILE", tmp_path / "token", raising=False) #raising=False: fine if your config.py has no token yet
    monkeypatch.setattr(config, "FEATURES",[], raising=False) #extra features that go beyond normal app function go here

#puts app popup messages into text
@pytest.fixture
def popups(monkeypatch):
    messages = []
    monkeypatch.setattr(QMessageBox, "warning", lambda parent, title, text: messages.append(text))
    return messages

#real main window set up with short collection time, qtbot keeps Qt running
@pytest.fixture
def window(qtbot, popups):
    w = MainWindow()
    w.ui.CollectionTimeSpinBox.setValue(0.1)
    yield w #test runs, then below cleans up after
    w.stop()
    qtbot.waitUntil(lambda: not w.running, timeout=10000)
    w.close()
    w.deleteLater()

#measure() presses Start and waits for measurement to end, measure("NextMeasurementPushButton") presses measurement
@pytest.fixture
def measure(window, qtbot):
    def press(button="StartPushButton"):
        getattr(window.ui, button).click()
        qtbot.waitUntil(lambda: not window.running, timeout=10000)
    return press

#Replaces demo mode data with 8 chosen photons (makes it easier to check my hand) for 5ns window
#A = 4, B=3, A'=0, B'=1, AB=2, AB'=1, ABB'=1, BB'=1
@pytest.fixture
def known_photons(monkeypatch):
    events = [(1000, 1), (1004, 2), (2000, 1), (2100, 2), (3000, 1), (3000, 2), (3002, 4), (4000, 1)]
    times = np.array([time for time, channel in events])
    patterns = np.array([1 << (channel - 1) for time, channel in events])
    monkeypatch.setattr(hardware, "fake_timestamps", lambda seconds: (times, patterns))

#send("ping") sends one command and returns reply as dict
@pytest.fixture
def send(window, qtbot):
    client = socket.create_connection(("127.0.0.1", window.remote_server.serverPort()))
    client.setblocking(False)
    received = bytearray()
    def reply_arrived():
        try:
            received.extend(client.recv(65536))
        except BlockingIOError: #nothing rn
            pass
        return b"\n" in received
    def go(command):
        received.clear()
        client.sendall(command.encode() + b"\n")
        qtbot.waitUntil(reply_arrived, timeout=10000)
        return json.loads(received)
    if hasattr(window, "remote_token"): #first line has to be token
        go(f"token {window.remote_token}")
    yield go
    client.close()