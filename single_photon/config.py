"""Settings used across the app: the device, detector names, coincidence group presets,
where files are saved, plot colors, and the demo mode switch."""
from pathlib import Path

from PySide6.QtCore import QStandardPaths

#------------------------------------------------------------
#Stationary Things
#------------------------------------------------------------
Device_Path = None #None = find the timestamp unit automatically (works on macOS and Windows); or put its address here, e.g. "/dev/cu.usbmodem14101" or "COM3"
Detectors = ["A", "B", "A'","B'"]
G2CoincidenceGroups = ("A B", "A B B'", "A B'", "B B'") #Coincidence groups needed for g(2) experiment 
BellCoincidenceGroups = ("A B", "A' B", "A B'", "A' B'") #Coincidence groups needed for Bell's Inequality experiment 
TimingPairs = ("A B", "A B'", "A' B", "A' B'", "A A'", "B B'") #pairs the arrival time plot can show (right-click it to choose)

Save_Folder = Path(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation)) / "Coincidence Data"
Save_Folder.mkdir(parents=True, exist_ok=True)

#Plot colors
BAR_COLOR = "#257de0"
LINE_COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK = "#191919" #title and value label color
MUTED = "#666666" #axis, tick marks, boarders color

#------------------------------------------------------------
#Demo Mode (synthetic data, for testing without the timestamp unit; the fake data settings are in demo.py)
#------------------------------------------------------------
DEMO_MODE = True #True = make up data instead of using the timestamp unit. Set to False for real measurements!

#------------------------------------------------------------
#Extra features (folder names in extra_features). A feature that isn't listed here doesn't exist as far as the app is concerned
#------------------------------------------------------------
FEATURES = ["running_totals"] #[] = only the core app: counts and coincidences

#------------------------------------------------------------
#Remote control (lets other programs on this computer run the app; see remote.py and automation/README.md)
#------------------------------------------------------------
REMOTE_ENABLED = False #True = let scripts control the app. Leave False when not using scripts
REMOTE_PORT = 50025 #any free port from 1024 to 65535; script needs to have matching port to connect
REMOTE_TOKEN_FILE = Path.home() / ".single_photon_counter_token" #password file for scripts, app writes a new one each time it opens