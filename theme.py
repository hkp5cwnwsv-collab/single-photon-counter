import tempfile
from pathlib import Path

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QImage, QPainter, QPalette, QPolygonF, QPen

ACCENT = "#257de0"
ACCENT_DARK = "#1d64b4"
BACKGROUND = "#f3f5f8"   
CARD = "#ffffff"        
BORDER = "#dde2e8"
TEXT = "#191919"
MUTED = "#666666"

STYLE = f"""
QMainWindow, QWidget#centralwidget {{ background: {BACKGROUND}; }}
QWidget {{ color: {TEXT}; }}

/* Makes Panels become white cards with rounded corners */
QGroupBox {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 10px;
    margin-top: 26px;
    padding: 12px 10px 10px 10px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top center;
    padding: 0 6px;
    color: {TEXT};
}}
QGroupBox#SecondFullControlPannel {{ background: transparent; border: none; margin-top: 0; padding: 0; }}
QGroupBox#ExportInteractionBox {{ margin-top: 0; }}

/* Buttons */
QPushButton {{
    background: {CARD};
    border: 1px solid #c9d0d8;
    border-radius: 7px;
    padding: 7px 16px;
    font-weight: 600;
}}
QPushButton:hover {{ background: #eef3fa; border-color: {ACCENT}; }}
QPushButton:pressed {{ background: #dfe9f7; }}
QPushButton:disabled {{ color: #a7aeb6; background: #f6f7f9; border-color: #e6e9ed; }}

QPushButton#StartPushButton {{ background: #16a34a; color: white; border: none; }}
QPushButton#StartPushButton:hover {{ background: #128a3e; }}
QPushButton#StartPushButton:disabled {{ background: #b9dfc6; color: #f4faf6; }}
QPushButton#StopPushButton {{ background: #dc2626; color: white; border: none; }}
QPushButton#StopPushButton:hover {{ background: #b91c1c; }}
QPushButton#StopPushButton:disabled {{ background: #efc3c3; color: #fbf1f1; }}
QPushButton#NextMeasurementPushButton {{ background: {ACCENT}; color: white; border: none; }}
QPushButton#NextMeasurementPushButton:hover {{ background: {ACCENT_DARK}; }}
QPushButton#NextMeasurementPushButton:disabled {{ background: #bcd6f4; color: #f3f8fe; }}

/* Number boxes and drop downs */
QSpinBox, QDoubleSpinBox, QComboBox {{
    background: {CARD};
    border: 1px solid #c9d0d8;
    border-radius: 6px;
    padding: 4px 8px;
    min-height: 22px;
    font-weight: normal;
}}
QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {{ border: 1px solid {ACCENT}; }}


/* Spin box arrows and drop down arrow, drawn as small triangles */
QAbstractSpinBox {{ padding-right: 22px; }}
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button {{
    subcontrol-origin: border; width: 20px; border: none; background: transparent;
}}
QAbstractSpinBox::up-button {{ subcontrol-position: top right; border-top-right-radius: 6px; }}
QAbstractSpinBox::down-button {{ subcontrol-position: bottom right; border-bottom-right-radius: 6px; }}
QAbstractSpinBox::up-button:hover, QAbstractSpinBox::down-button:hover {{ background: #eef3fa; }}
QAbstractSpinBox::up-arrow {{ image: url(ARROWS/up.png); width: 9px; height: 5px; }}
QAbstractSpinBox::down-arrow, QComboBox::down-arrow {{ image: url(ARROWS/down.png); width: 9px; height: 5px; }}
QAbstractSpinBox::up-arrow:disabled {{ image: url(ARROWS/up_off.png); }}
QAbstractSpinBox::down-arrow:disabled, QComboBox::down-arrow:disabled {{ image: url(ARROWS/down_off.png); }}
QComboBox::drop-down {{ subcontrol-origin: padding; subcontrol-position: center right; width: 20px; border: none; }}
QSpinBox:disabled, QDoubleSpinBox:disabled, QComboBox:disabled {{ color: #a7aeb6; background: #f6f7f9; }}
QComboBox QAbstractItemView {{ border: 1px solid {BORDER}; selection-background-color: {ACCENT}; selection-color: white; }}

QLabel {{ font-weight: normal; }}
QLabel#ExportOptionsLabel {{ font-weight: bold; }} /* a heading, so keep it bold like the panel titles */
QCheckBox {{ spacing: 8px; font-weight: normal; }}

/* Checkboxes: a bigger box with a dark outline so it stands out, blue on hover, solid blue with a tick when checked */
QCheckBox::indicator {{
    width: 16px; height: 16px;
    border: 2px solid #7d8794;
    border-radius: 4px;
    background: white;
}}
QCheckBox::indicator:hover {{ border-color: {ACCENT}; background: #e6effb; }}
QCheckBox::indicator:checked {{ background: {ACCENT}; border-color: {ACCENT}; image: url(ARROWS/check.png); }}
QCheckBox::indicator:checked:hover {{ background: {ACCENT_DARK}; border-color: {ACCENT_DARK}; }}
QCheckBox::indicator:disabled {{ border-color: #d3d8de; background: #f6f7f9; }}
QCheckBox::indicator:checked:disabled {{ background: #bcd6f4; border-color: #bcd6f4; }}

/* Coincidence group table */
QTableWidget {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 6px;
    gridline-color: #edf0f3;
    font-weight: normal;
}}
QHeaderView::section {{
    background: #f7f8fa;
    color: {MUTED};
    border: none;
    border-bottom: 1px solid {BORDER};
    padding: 5px;
    font-weight: 600;
}}


/* Plots get a thin car border */
QGraphicsView {{ border: 1px solid {BORDER}; border-radius: 10px; background: {CARD}; }}

QStatusBar {{ background: {CARD}; border-top: 1px solid {BORDER}; color: {MUTED}; padding-left: 6px; }}
QToolTip {{ background: {TEXT}; color: white; border: none; padding: 4px 8px; }}
"""

#----------------------------------------------------------
# Draws the small arrow pictures for spin boxes and drop-downs into a temporary folder, drawn at 4x size for better resolution
#------------------------------------------------------------ 
def make_arrows():
    folder = Path(tempfile.mkdtemp(prefix="spc_theme_"))
    for name, color, pointing_up in [("up", MUTED, True), ("down", MUTED, False), ("up_off", "#c3c8ce", True), ("down_off", "#c3c8ce", False)]:
        image = QImage(36, 20, QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(color))
        if pointing_up:
            points = [QPointF(2, 18), QPointF(34, 18), QPointF(18, 2)]
        else:
            points = [QPointF(2, 2), QPointF(34, 2), QPointF(18, 18)]
        painter.drawPolygon(QPolygonF(points))
        painter.end()
        image.save(str(folder / f"{name}.png"))
    #white tick for checked checkboxes
    image = QImage(64, 64, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(QPen(QColor("white"), 9, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
    painter.drawPolyline(QPolygonF([QPointF(13, 34), QPointF(26, 47), QPointF(51, 18)]))
    painter.end()
    image.save(str(folder / "check.png"))
    return folder.as_posix()    #forward slashes, which the stylesheet needs even on Windows

def apply_theme(app):
    app.setStyle("Fusion")    #draws the same on Mac and Windows, and follows the stylesheet exactly
    palette = QPalette()      #fixed light colors, so Mac dark mode doesn't put dark text on dark panels
    palette.setColor(QPalette.ColorRole.Window, QColor(BACKGROUND))
    palette.setColor(QPalette.ColorRole.Base, QColor(CARD))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#f7f8fa"))
    palette.setColor(QPalette.ColorRole.Button, QColor(CARD))
    for role in (QPalette.ColorRole.WindowText, QPalette.ColorRole.Text, QPalette.ColorRole.ButtonText):
        palette.setColor(role, QColor(TEXT))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(ACCENT))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor("white"))
    palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(MUTED))
    app.setPalette(palette)
    app.setStyleSheet(STYLE.replace("ARROWS", make_arrows()))