"""
Single Photon Counter

Desktop app for counting single photons and coincidences with an S-Fifteen
TDC1 timestamp unit. Shows live singles and coincidence rates, bar or line
charts of the counts, and an arrival-time histogram, and saves results to CSV.

Author:     Peter Krosniak (https://github.com/hkp5cwnwsv-collab)
Created:    December 2026
Version:    1.1.0

Requirements:
    Python 3.15, PySide6 6.12, pyqtgraph, numpy, pyS15 (S15lib)
    Exact versions: see requirements.txt
Hardware/Lab Setup:
    S-Fifteen TDC1 timestamp unit, Excelitas SPCM-EDU detectors (TTL output)
    
    For lab setups refer to the back of Beck, M. (2012). Quantum Mechanics: Theory and Experiment 
    with additional information at https://people.reed.edu/~beckm/QM/

Files:
    SinglePhotonCode.py     this file: starts the app
    
    theme.py                optional look (colors, buttons, checkboxes)
    single_photon/         the program itself:
        config.py           device, detector names, group presets, save folder, colors, DEMO_MODE
        analysis.py         counting singles and coincidences, arrival time histogram
        hardware.py         TDC1 connection and the background thread that takes runs
        export.py           saving the CSV files
        tooltips.py         hover text for every control
        readouts.py         readout tiles and progress bar
        plots.py            bar charts, line charts, histogram, y-axis rescaling
        main_window.py      the window: inputs, Start/Stop/Next Measurement, group table
    extra_features/
        demo_mode/demo.py   fake data for demo mode
        automation/         remote control: remote.py (commands), controls.py (names of the settings)
    ui_windows/             holds all ui files
        ui_SinglePhoton.py  window layout, generated from SinglePhoton.ui with
                            pyside6-uic singlephoton.ui -o ui_singlephoton.py
        SinglePhoton.ui     Qt editor file that generates ui_SinglePhoton.py
                            open with pyside6-designer
         
Usage:
    python SinglePhotonCode.py
    Set DEMO_MODE = False (in photon_counter/config.py) before taking real data. DEMO_MODE is for testing the UI without needing to be connected to the device
    Results are saved to Documents/Coincidence Data.

Acknowledgments:
    Uses the pyS15 library by S-Fifteen Instruments.
    Claude (Anthropic) was used for debugging, code validation, cross platform support, and codebase organization

License:
MIT License

Copyright (c) 2026 Peter Krosniak

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated 
documentation files (the "Software"), to deal in the Software without restriction, including without limitation 
the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, 
and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES 
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE 
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR 
IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

"""

#------------------------------------------------------------
#Import Packages 
#------------------------------------------------------------
import sys 

from PySide6.QtWidgets import QApplication

from theme_studio import apply_theme #applies custom build themes, remove apply_theme(app) to go to default
from single_photon.main_window import MainWindow
from single_photon import config

#------------------------------------------------------------
#We gotta start the code somehow, and end it too
#------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    apply_theme(app, dark=config.DARK_MODE)
    window = MainWindow()
    if sys.platform == "darwin":   #macOS: full screen
        window.showFullScreen()
    else:                          #Windows (and Linux): maximized, so the title bar and close button stay visible
        window.showMaximized()
    sys.exit(app.exec())