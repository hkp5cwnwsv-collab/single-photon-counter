"""The TDC1 connection (hardware.py), using a pretend TDC1 in place of the pyS15 library"""

import sys
from types import SimpleNamespace

import numpy as np
import pytest

from single_photon import config
from single_photon.hardware import TimestampUnit

class PretendTDC1:
    def __init__(self, device_path, level):
        self.level = level
        self.is_open = True
        self._com = SimpleNamespace(close=self.close)
    def close(self):
        self.is_open = False
    def get_timestamps(self, t_acq, legacy):
        return [100, 200], [1, 2]

@pytest.fixture
def pretend_library(monkeypatch):
    library = SimpleNamespace(TimestampTDC1=PretendTDC1)
    monkeypatch.setitem(sys.modules, "S15lib", SimpleNamespace(instruments=library))
    monkeypatch.setitem(sys.modules, "S15lib.instruments", library)
    monkeypatch.setattr(config, "DEMO_MODE", False)
    return library

def test_collects_from_the_unit(pretend_library):
    times, patterns = TimestampUnit().collect(0.1, "TTL")
    assert isinstance(times, np.ndarray)
    assert (times.tolist(), patterns.tolist()) == ([100, 200], [1, 2])

def test_keeps_one_connection_and_updates_the_level(pretend_library):
    unit = TimestampUnit()
    unit.collect(0.1, "TTL")
    device = unit.device
    unit.collect(0.1, "NIM")
    assert unit.device is device #didn't reconnect
    assert device.level == "NIM"

def test_disconnect_frees_the_port(pretend_library):
    unit = TimestampUnit()
    unit.collect(0.1, "TTL")
    device = unit.device
    unit.disconnect()
    assert not device.is_open
    assert unit.device is None

def test_missing_unit_gives_a_clear_message(pretend_library):
    def not_found(device_path, level):
        raise IndexError #what pyS15 does when nothing is plugged in
    pretend_library.TimestampTDC1 = not_found
    with pytest.raises(RuntimeError, match="No timestamp unit found"):
        TimestampUnit().collect(0.1, "TTL")
