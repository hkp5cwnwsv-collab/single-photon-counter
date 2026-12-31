"""Commands and settings that features add to remote control (add_remote_feature in remote.py)."""

import time

import pytest

#A tiny pretend feature with one command and one setting
@pytest.fixture
def pretend(window):
    values = {"window": 5}
    def analyze(client, rest):
        """analyze [text]: analyzes the last measurement"""
        return {"window": values["window"], "text": rest}
    def set_window(value):
        if value not in range(1, 100):
            raise ValueError("pretend.window must be between 1 and 99")
        values["window"] = value
    def add():
        window.add_remote_feature("pretend", {"analyze": analyze}, {"window": (lambda: values["window"], set_window)})
    add()
    return add

def test_command_and_setting_work(pretend, send):
    assert send("set pretend.window 7") == {"ok": True, "name": "pretend.window", "value": 7}
    assert send("pretend.analyze hello") == {"ok": True, "window": 7, "text": "hello"}
    assert send("get")["settings"]["pretend.window"] == 7

def test_help_lists_them(pretend, send):
    reply = send("help")
    assert "pretend.analyze [text]: analyzes the last measurement" in reply["commands"]
    assert "pretend.window" in reply["settings"]

def test_bad_value_gives_the_reason(pretend, send):
    assert send("set pretend.window 500") == {"ok": False, "error": "pretend.window must be between 1 and 99"}

def test_turned_off_feature_is_gone(pretend, send, window):
    window.add_remote_feature("pretend2", {"analyze": lambda client, rest: {}}) #similar name, must survive
    window.remove_remote_feature("pretend")
    assert "Unknown command" in send("pretend.analyze")["error"]
    assert "Unknown setting" in send("get pretend.window")["error"]
    assert "Unknown setting" in send("set pretend.window 3")["error"]
    assert "pretend." not in str(send("help"))
    assert send("pretend2.analyze")["ok"]
    assert send("ping")["ok"]
    pretend() #and it can come back
    pretend() #twice is fine too
    assert send("pretend.analyze")["ok"]

def test_feature_settings_can_change_during_a_measurement(pretend, send):
    send("start")
    assert send("set pretend.window 9")["ok"]
    assert not send("set runs 5")["ok"] #the core settings are still locked

def test_broken_feature_command_does_not_stop_the_app(send, window):
    def broken(client, rest):
        raise ZeroDivisionError("oops")
    window.add_remote_feature("bad", {"go": broken})
    assert send("bad.go") == {"ok": False, "error": "ZeroDivisionError: oops"}
    assert send("ping")["ok"]

def test_without_a_hub_the_feature_commands_say_so(send, window, monkeypatch):
    with monkeypatch.context() as pretend: #the real hub is back after these lines, because closing the window needs it
        pretend.setattr(window, "hub", None, raising=False)
        for command in ("features", "feature_on x", "feature_off x", "wait_feature x"):
            assert send(command) == {"ok": False, "error": "This version of the app has no extra features."}

#----------------------
#Together with the features hub 
#----------------------
#A feature that takes a moment to add up A, so a script has to wait for it
@pytest.fixture
def slow_sum(window):
    Feature = pytest.importorskip("feature_hub.feature").Feature
    def total(feature, rest):
        """total: photons on A so far"""
        return {"total": feature.latest}
    def crash(feature, rest):
        raise KeyError("bug")
    class SlowSum(Feature):
        title = "Slow Sum"
        commands = {"total": total, "crash": crash}
        remote_settings = {"limit": (lambda feature: feature.limit, lambda feature, value: setattr(feature, "limit", value))}
        limit = 1
        broken = False
        def on_run(self, run):
            time.sleep(0.3)
            if self.broken:
                raise RuntimeError("oops")
            return (self.latest or 0) + run.singles["A"]
        def on_measurement_ended(self, info):
            self.hub.file_saved.emit(self.name, "sum.csv")
    window.hub.features["slow_sum"] = SlowSum("slow_sum", window.hub)
    return window.hub.features["slow_sum"]

def test_feature_commands_follow_the_hub(slow_sum, send):
    assert send("features")["features"]["slow_sum"] == {"title": "Slow Sum", "on": False, "last_file": None}
    assert "Unknown command" in send("slow_sum.total")["error"]
    assert send("feature_on slow_sum")["ok"]
    assert send("features")["features"]["slow_sum"]["on"]
    assert "slow_sum.total: photons on A so far" in send("help")["commands"]
    assert send("set slow_sum.limit 3")["value"] == 3
    assert send("feature_off slow_sum")["ok"]
    assert "Unknown command" in send("slow_sum.total")["error"]

def test_wait_feature_gives_finished_results(slow_sum, send, window):
    send("feature_on slow_sum")
    send("set runs 2")
    send("start")
    send("wait_finished")
    assert send("wait_feature slow_sum") == {"ok": True, "feature": "slow_sum", "last_file": "sum.csv"}
    assert send("slow_sum.total")["total"] == sum(run["singles"]["A"] for run in window.history)

def test_waiting_ends_if_the_feature_fails(slow_sum, send):
    slow_sum.broken = True
    send("feature_on slow_sum")
    send("start")
    send("wait_finished")
    reply = send("wait_feature slow_sum")
    assert not reply["ok"]
    assert "oops" in reply["error"]
    assert "oops" in send("features")["problems"]["slow_sum"]
    assert "isn't on" in send("wait_feature slow_sum")["error"]

def test_a_crashing_command_turns_the_feature_off(slow_sum, send):
    send("feature_on slow_sum")
    assert "was turned off" in send("slow_sum.crash")["error"]
    assert "Unknown command" in send("slow_sum.total")["error"]
    assert send("ping")["ok"]

def test_unknown_features_are_refused(slow_sum, send):
    assert not send("feature_on nope")["ok"]
    assert not send("feature_off nope")["ok"]