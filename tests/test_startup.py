"""Starting the app: the main file, the theme, and the labels that say which mode it is in."""

from PySide6.QtWidgets import QLabel

import SinglePhotonCode #only imports it. The part under if __name__ == "__main__" does not run
from single_photon import config
from single_photon.main_window import MainWindow

def label_texts(window):
    return [label.text() for label in window.statusBar().findChildren(QLabel)]

def test_main_file_has_what_it_needs():
    assert SinglePhotonCode.MainWindow is MainWindow

def test_theme_can_be_applied(qapp): #qapp comes from pytest-qt: the running Qt application
    old_style, old_palette = qapp.styleSheet(), qapp.palette()
    SinglePhotonCode.apply_theme(qapp)
    assert "QPushButton#StartPushButton" in qapp.styleSheet()
    qapp.setStyleSheet(old_style) #put it back for the other tests
    qapp.setPalette(old_palette)

def test_demo_mode_is_labelled(window):
    assert any("DEMO MODE" in text for text in label_texts(window))

def test_real_mode_has_no_demo_label(qtbot, monkeypatch):
    monkeypatch.setattr(config, "DEMO_MODE", False) #no run is started, so the TDC1 is never touched
    window = MainWindow()
    qtbot.addWidget(window) #closes it after the test
    assert not any("DEMO MODE" in text for text in label_texts(window))
