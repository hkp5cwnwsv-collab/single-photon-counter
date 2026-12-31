"""Writes DEMO DATA across a plot, so a picture of fake data can't be mistaken for a real one."""

from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import QGraphicsSimpleTextItem

#plot is a pyqtgraph PlotWidget. Calling this again with on=False hides the text
def set_watermark(plot, on, text="DEMO DATA"):
    mark = getattr(plot, "demo_watermark", None)
    if mark is None:
        if not on:
            return
        box = plot.getViewBox() #the area inside the axes. plot.clear() doesn't remove what is attached here
        mark = QGraphicsSimpleTextItem(text, box)
        mark.setBrush(QColor(224,114,48,70)) #see-through orange, 70 out of 255
        font = QFont()
        font.setPointSize(28)
        font.setBold(True)
        mark.setFont(font)
        mark.setZValue(1000) #on top of the bars and lines
        def center():
            size = mark.boundingRect()
            mark.setPos((box.width() - size.width())/2, (box.height() - size.height())/2)
        box.sigResized.connect(center)
        center()
        plot.demo_watermark = mark
    mark.setVisible(on)
