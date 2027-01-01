"""A second look for the app, made for the new window layouts. Light by default, dark for a dark lab.
Use it by importing apply_theme from this file instead of from theme.py. theme.py is not changed.
to revert to the older format you have to use theme.py"""
import tempfile
from pathlib import Path

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QImage, QPainter, QPalette, QPolygonF, QPen

#------------------------------------------------------------
#Colors. Each name is used in STYLE below as @name@
#------------------------------------------------------------

LIGHT = {
    "background": "#eef1f5", "card": "#ffffff", 
    "field": "#ffffff", "border": "#d8dee6", 
    "field_border": "#b9c2cd", "text": "#1b2430", 
    "muted": "#5a6675", "off_text": "#98a2ae", 
    "off_field": "#f3f5f8", "accent": "#1f6fd1", 
    "accent_dark": "#1a5cae", "hover": "#e8f0fb", 
    "selected": "#cfe3ff", "start": "#15803d", 
    "start_dark": "#116932", "stop": "#c62828", 
    "stop_dark": "#a31f1f",
}

DARK = {
    "background": "#14181e", "card": "#1d232b", 
    "field": "#262d37", "border": "#333c48", 
    "field_border": "#4b5665", "text": "#e6eaf0", 
    "muted": "#a3aebb", "off_text": "#697482", 
    "off_field": "#1f252d", "accent": "#2f7de1", 
    "accent_dark": "#2468bf", "hover": "#2b3644", 
    "selected": "#24497a", "start": "#1a7f42", 
    "start_dark": "#156836", "stop": "#c23434", 
    "stop_dark": "#9f2a2a",
}

STYLE = """
QMainWindow, QDialog QWidget#centralwidget {background: @background@;}
QWidget {color: @text@;}

/* The bar with Start and Stop */
QFrame#RunBar { background: @card@; border: none; border-bottom: 1px solid @border@; }

/* Panels: white cards with the title inside, top left */
QGroupBox {
    background: @card@;
    border: 1px solid @border@;
    border-radius: 6px;
    padding: 32px 10px 8px 10px;
    font-weight: 600;
}
QGroupBox::title { subcontrol-origin: border; subcontrol-position: top left; left: 12px; top: 9px; color: @text@; }

/* The scrolling column of panels, and the tab pages: no background of their own */
QScrollArea, QWidget#SidebarContents { background: transparent; border: none; }
QStackedWidget, QWidget#ChartsPage, QWidget#CountsHolder { background: transparent; }
QScrollBar:vertical { background: transparent; width: 10px; margin: 0; }
QScrollBar::handle:vertical { background: @field_border@; border-radius: 4px; min-height: 30px; margin: 1px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }

/* Buttons */
QPushButton {
    background: @field@; border: 1px solid @field_border@; border-radius: 5px;
    padding: 5px 14px; min-height: 20px; font-weight: 600;
}
QPushButton:hover { background: @hover@; border-color: @accent@; }
QPushButton:focus { border: 1px solid @accent@; }
QPushButton#StartPushButton { background: @start@; color: white; border: none; }
QPushButton#StartPushButton:hover { background: @start_dark@; }
QPushButton#StopPushButton { background: @stop@; color: white; border: none; }
QPushButton#StopPushButton:hover { background: @stop_dark@; }
QPushButton#NextMeasurementPushButton { background: @accent@; color: white; border: none; }
QPushButton#NextMeasurementPushButton:hover { background: @accent_dark@; }
QPushButton:disabled, QPushButton#StartPushButton:disabled, QPushButton#StopPushButton:disabled, QPushButton#NextMeasurementPushButton:disabled {
    background: @off_field@; color: @off_text@; border: 1px solid @border@;
}

/* Number boxes and drop downs */
QSpinBox, QDoubleSpinBox, QComboBox {
    background: @field@; border: 1px solid @field_border@; border-radius: 5px;
    padding: 3px 8px; min-height: 20px; font-weight: normal;
}
QAbstractSpinBox { padding-right: 22px; }
QAbstractSpinBox:focus, QComboBox:focus { border: 1px solid @accent@; }
QAbstractSpinBox:disabled, QComboBox:disabled { color: @off_text@; background: @off_field@; border-color: @border@; }
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button { subcontrol-origin: border; width: 20px; border: none; background: transparent; }
QAbstractSpinBox::up-button { subcontrol-position: top right; }
QAbstractSpinBox::down-button { subcontrol-position: bottom right; }
QAbstractSpinBox::up-button:hover, QAbstractSpinBox::down-button:hover { background: @hover@; }
QAbstractSpinBox::up-arrow { image: url(ARROWS/up.png); width: 9px; height: 5px; }
QAbstractSpinBox::down-arrow, QComboBox::down-arrow { image: url(ARROWS/down.png); width: 9px; height: 5px; }
QAbstractSpinBox::up-arrow:disabled { image: url(ARROWS/up_off.png); }
QAbstractSpinBox::down-arrow:disabled, QComboBox::down-arrow:disabled { image: url(ARROWS/down_off.png); }
QComboBox::drop-down { subcontrol-origin: padding; subcontrol-position: center right; width: 20px; border: none; }
QComboBox QAbstractItemView { background: @field@; border: 1px solid @border@; selection-background-color: @accent@; selection-color: white; }

/* Labels and checkboxes */
QLabel, QCheckBox { font-weight: normal; background: transparent; }
QLabel:disabled, QCheckBox:disabled { color: @off_text@; }
QCheckBox { spacing: 8px; }
QCheckBox::indicator { width: 15px; height: 15px; border: 1px solid @muted@; border-radius: 3px; background: @field@; }
QCheckBox::indicator:hover { border-color: @accent@; background: @hover@; }
QCheckBox::indicator:checked { background: @accent@; border-color: @accent@; image: url(ARROWS/check.png); }
QCheckBox::indicator:disabled { border-color: @border@; background: @off_field@; }
QCheckBox::indicator:checked:disabled { background: @off_text@; border-color: @off_text@; }

/* Coincidence group table */
QTableWidget { background: @field@; border: 1px solid @border@; border-radius: 5px; gridline-color: @border@; font-weight: normal; outline: 0; }
QTableWidget::item:hover { background: @hover@; }
QTableWidget::item:selected, QTableWidget::item:selected:!active { background: @selected@; color: @text@; }
QHeaderView { background: transparent; }
QHeaderView::section { background: @off_field@; color: @muted@; border: none; border-bottom: 1px solid @border@; padding: 4px; font-weight: 600; }

/* Tabs */
QTabWidget::pane { background: @card@; border: 1px solid @border@; border-radius: 6px; top: -1px; }
QTabBar::tab { background: transparent; color: @muted@; border: none; border-bottom: 3px solid transparent; padding: 7px 16px; font-weight: 600; }
QTabBar::tab:hover { color: @text@; }
QTabBar::tab:selected { color: @accent@; border-bottom-color: @accent@; }

/* Panels that can be moved (docks) */
QDockWidget { font-weight: 600; color: @text@; }
QDockWidget::title { background: @off_field@; border-bottom: 1px solid @border@; padding: 7px 10px; text-align: left; }
QMainWindow::separator { background: @border@; width: 4px; height: 4px; }
QMainWindow::separator:hover { background: @accent@; }

/* Plots */
QGraphicsView { background: @card@; border: 1px solid @border@; border-radius: 6px; }

/* Alignment view: numbers to read from across the room */
QWidget#AlignmentPage { background: @card@; border: 1px solid @border@; border-radius: 6px; }
QLabel#AlignmentRateLabel { font-size: 150px; font-weight: 700; }
QLabel#AlignmentUnitLabel { font-size: 24px; color: @muted@; }
QLabel#AlignmentBestLabel { font-size: 28px; font-weight: 600; }

/* Menus, status bar and tooltips */
QMenuBar { background: @card@; border-bottom: 1px solid @border@; }
QMenuBar::item { background: transparent; padding: 5px 10px; }
QMenuBar::item:selected { background: @hover@; }
QMenu { background: @card@; border: 1px solid @border@; padding: 4px; }
QMenu::item { padding: 6px 28px; }
QMenu::item:selected { background: @accent@; color: white; }
QMenu::item:disabled { color: @off_text@; background: transparent; }
QStatusBar { background: @card@; border-top: 1px solid @border@; color: @muted@; }
QStatusBar::item { border: none; }
QToolTip { background: @text@; color: @card@; border: none; padding: 4px 8px; }
"""

#----------------------------------------------------------
# Draws the small arrow pictures for spin boxes and drop-downs into a temporary folder, drawn at 4x size for better resolution
#------------------------------------------------------------ 

def make_pictures(colors):
    folder = Path(tempfile.mkdtemp(prefix="spc_theme_"))
    up, down = [(2, 18), (18, 2), (34, 18)], [(2, 2), (18, 18), (34, 2)]
    pictures = {"up": (36, 20, up, colors["muted"]), "down": (36, 20, down, colors["muted"]),
                "up_off": (36, 20, up, colors["field_border"]), "down_off": (36, 20, down, colors["field_border"]),
                "check": (64, 64, [(13, 34), (26, 47), (51, 18)], "white")}
    for name, (width, height, points, color) in pictures.items():
        image = QImage(width, height, QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        shape = QPolygonF([QPointF(x, y) for x, y in points])
        if name == "check": #a line, not a filled shape
            painter.setPen(QPen(QColor(color), 9, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.drawPolyline(shape)
        else:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(color))
            painter.drawPolygon(shape)
        painter.end()
        image.save(str(folder / f"{name}.png"))
    return folder.as_posix() #forward slashes, which the stylesheet needs even on Windows

#dark = True only looks good with dark plot colors in config      
def apply_theme(app, dark=False):
    colors = DARK if dark else LIGHT
    app.setStyle("Fusion")    #draws the same on Mac and Windows
    palette = QPalette()      #for items Qt draws without looking at stylesheet
    role = QPalette.ColorRole
    for name, color in ((role.Window, "background"), (role.Base, "field"), (role.AlternateBase, "off_field"), 
                        (role.Button, "field"), (role.WindowText, "text"), (role.Text, "text"), 
                        (role.ButtonText, "text"), (role.Highlight, "accent"), (role.PlaceholderText, "muted")):
        palette.setColor(name, QColor(colors[color]))
    palette.setColor(role.HighlightedText, QColor("white"))
    app.setPalette(palette)
    style = STYLE
    for name, color in colors.items():
        style = style.replace(f"@{name}@", color)
    app.setStyleSheet(style.replace("ARROWS", make_pictures(colors)))
    