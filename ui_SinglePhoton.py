# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SinglePhoton.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QAbstractSpinBox, QApplication, QCheckBox,
    QComboBox, QDoubleSpinBox, QFormLayout, QGridLayout,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QSpinBox, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

from pyqtgraph import PlotWidget

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1017, 836)
        MainWindow.setBaseSize(QSize(0, 0))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_3 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.FullControlPannel = QWidget(self.centralwidget)
        self.FullControlPannel.setObjectName(u"FullControlPannel")
        self.horizontalLayout_4 = QHBoxLayout(self.FullControlPannel)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.SecondFullControlPannel = QGroupBox(self.FullControlPannel)
        self.SecondFullControlPannel.setObjectName(u"SecondFullControlPannel")
        self.gridLayout_5 = QGridLayout(self.SecondFullControlPannel)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_5.setContentsMargins(-1, 0, 0, 0)
        self.CoincidenceGroupsPannel = QGroupBox(self.SecondFullControlPannel)
        self.CoincidenceGroupsPannel.setObjectName(u"CoincidenceGroupsPannel")
        font = QFont()
        font.setPointSize(15)
        font.setBold(True)
        self.CoincidenceGroupsPannel.setFont(font)
        self.CoincidenceGroupsPannel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.CoincidenceGroupsPannel.setCheckable(False)
        self.verticalLayout = QVBoxLayout(self.CoincidenceGroupsPannel)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.CoincidenceGroupsSelectionPannel = QTableWidget(self.CoincidenceGroupsPannel)
        if (self.CoincidenceGroupsSelectionPannel.columnCount() < 3):
            self.CoincidenceGroupsSelectionPannel.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        if (self.CoincidenceGroupsSelectionPannel.rowCount() < 6):
            self.CoincidenceGroupsSelectionPannel.setRowCount(6)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(0, 0, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(0, 1, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(0, 2, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(1, 0, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(1, 1, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(1, 2, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(2, 0, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(2, 1, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(3, 0, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(3, 1, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(4, 0, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.CoincidenceGroupsSelectionPannel.setItem(5, 0, __qtablewidgetitem14)
        self.CoincidenceGroupsSelectionPannel.setObjectName(u"CoincidenceGroupsSelectionPannel")
        self.CoincidenceGroupsSelectionPannel.setEnabled(True)
        self.CoincidenceGroupsSelectionPannel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.CoincidenceGroupsSelectionPannel.setStyleSheet(u"QTableWidget { outline: 0; }\n"
"QTableWidget::item:hover { background: #e8f1fb; }\n"
"QTableWidget::item:selected,\n"
"QTableWidget::item:selected:!active { background: #cfe3ff; color: black; }")
        self.CoincidenceGroupsSelectionPannel.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.CoincidenceGroupsSelectionPannel.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.CoincidenceGroupsSelectionPannel.setAutoScroll(False)
        self.CoincidenceGroupsSelectionPannel.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.CoincidenceGroupsSelectionPannel.setSelectionMode(QAbstractItemView.SelectionMode.MultiSelection)
        self.CoincidenceGroupsSelectionPannel.setSupportedDragActions(Qt.DropAction.IgnoreAction)
        self.CoincidenceGroupsSelectionPannel.horizontalHeader().setVisible(True)
        self.CoincidenceGroupsSelectionPannel.horizontalHeader().setCascadingSectionResizes(False)
        self.CoincidenceGroupsSelectionPannel.horizontalHeader().setMinimumSectionSize(27)
        self.CoincidenceGroupsSelectionPannel.horizontalHeader().setDefaultSectionSize(80)
        self.CoincidenceGroupsSelectionPannel.horizontalHeader().setHighlightSections(False)
        self.CoincidenceGroupsSelectionPannel.verticalHeader().setVisible(False)

        self.verticalLayout.addWidget(self.CoincidenceGroupsSelectionPannel)

        self.CoincidenceGroupsPresetButtonHolder = QHBoxLayout()
        self.CoincidenceGroupsPresetButtonHolder.setObjectName(u"CoincidenceGroupsPresetButtonHolder")
        self.G2PushButton = QPushButton(self.CoincidenceGroupsPannel)
        self.G2PushButton.setObjectName(u"G2PushButton")

        self.CoincidenceGroupsPresetButtonHolder.addWidget(self.G2PushButton)

        self.BellStatePushButton = QPushButton(self.CoincidenceGroupsPannel)
        self.BellStatePushButton.setObjectName(u"BellStatePushButton")

        self.CoincidenceGroupsPresetButtonHolder.addWidget(self.BellStatePushButton)


        self.verticalLayout.addLayout(self.CoincidenceGroupsPresetButtonHolder)


        self.gridLayout_5.addWidget(self.CoincidenceGroupsPannel, 1, 0, 1, 1)

        self.ParametersAndDetectorChannelPannel = QWidget(self.SecondFullControlPannel)
        self.ParametersAndDetectorChannelPannel.setObjectName(u"ParametersAndDetectorChannelPannel")
        self.horizontalLayout_2 = QHBoxLayout(self.ParametersAndDetectorChannelPannel)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.ParametersPannel = QGroupBox(self.ParametersAndDetectorChannelPannel)
        self.ParametersPannel.setObjectName(u"ParametersPannel")
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(True)
        font1.setItalic(False)
        self.ParametersPannel.setFont(font1)
        self.ParametersPannel.setStyleSheet(u"QGroupBox#ParametersBox {\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"}")
        self.ParametersPannel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.formLayout_2 = QFormLayout(self.ParametersPannel)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setLabelAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.CollectionTimeLabel = QLabel(self.ParametersPannel)
        self.CollectionTimeLabel.setObjectName(u"CollectionTimeLabel")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CollectionTimeLabel)

        self.TimingWindowLabel = QLabel(self.ParametersPannel)
        self.TimingWindowLabel.setObjectName(u"TimingWindowLabel")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.TimingWindowLabel)

        self.TimingWindowSpinBox = QSpinBox(self.ParametersPannel)
        self.TimingWindowSpinBox.setObjectName(u"TimingWindowSpinBox")
        self.TimingWindowSpinBox.setMinimum(1)
        self.TimingWindowSpinBox.setMaximum(999)
        self.TimingWindowSpinBox.setSingleStep(1)
        self.TimingWindowSpinBox.setValue(5)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.TimingWindowSpinBox)

        self.RunsLabel = QLabel(self.ParametersPannel)
        self.RunsLabel.setObjectName(u"RunsLabel")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.RunsLabel)

        self.RunsSpinBox = QSpinBox(self.ParametersPannel)
        self.RunsSpinBox.setObjectName(u"RunsSpinBox")
        self.RunsSpinBox.setMinimum(1)
        self.RunsSpinBox.setMaximum(999)

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.RunsSpinBox)

        self.DetectorSignalTypeLabel = QLabel(self.ParametersPannel)
        self.DetectorSignalTypeLabel.setObjectName(u"DetectorSignalTypeLabel")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.DetectorSignalTypeLabel)

        self.SignalTypeComboBox = QComboBox(self.ParametersPannel)
        self.SignalTypeComboBox.addItem("")
        self.SignalTypeComboBox.addItem("")
        self.SignalTypeComboBox.setObjectName(u"SignalTypeComboBox")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.SignalTypeComboBox)

        self.CollectionTimeSpinBox = QDoubleSpinBox(self.ParametersPannel)
        self.CollectionTimeSpinBox.setObjectName(u"CollectionTimeSpinBox")
        self.CollectionTimeSpinBox.setDecimals(1)
        self.CollectionTimeSpinBox.setMinimum(0.100000000000000)
        self.CollectionTimeSpinBox.setMaximum(999.000000000000000)
        self.CollectionTimeSpinBox.setStepType(QAbstractSpinBox.StepType.AdaptiveDecimalStepType)
        self.CollectionTimeSpinBox.setValue(1.000000000000000)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CollectionTimeSpinBox)


        self.horizontalLayout_2.addWidget(self.ParametersPannel)

        self.DetectorPannel = QGroupBox(self.ParametersAndDetectorChannelPannel)
        self.DetectorPannel.setObjectName(u"DetectorPannel")
        self.DetectorPannel.setFont(font)
        self.DetectorPannel.setStyleSheet(u"QGroupBox#DetectorBox {\n"
"	font-size: 15pt;\n"
"    font-weight: bold;\n"
"}\n"
"")
        self.DetectorPannel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gridLayout = QGridLayout(self.DetectorPannel)
        self.gridLayout.setObjectName(u"gridLayout")
        self.BPrimeComboBox = QComboBox(self.DetectorPannel)
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.setObjectName(u"BPrimeComboBox")
        self.BPrimeComboBox.setBaseSize(QSize(0, 0))

        self.gridLayout.addWidget(self.BPrimeComboBox, 4, 1, 1, 1)

        self.APrimeLabel = QLabel(self.DetectorPannel)
        self.APrimeLabel.setObjectName(u"APrimeLabel")
        font2 = QFont()
        font2.setPointSize(20)
        font2.setBold(False)
        self.APrimeLabel.setFont(font2)

        self.gridLayout.addWidget(self.APrimeLabel, 3, 0, 1, 1)

        self.BLabel = QLabel(self.DetectorPannel)
        self.BLabel.setObjectName(u"BLabel")
        font3 = QFont()
        font3.setPointSize(20)
        self.BLabel.setFont(font3)

        self.gridLayout.addWidget(self.BLabel, 2, 0, 1, 1)

        self.APrimeComboBox = QComboBox(self.DetectorPannel)
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.setObjectName(u"APrimeComboBox")

        self.gridLayout.addWidget(self.APrimeComboBox, 3, 1, 1, 1)

        self.GraphTypeComboBox = QComboBox(self.DetectorPannel)
        self.GraphTypeComboBox.addItem("")
        self.GraphTypeComboBox.addItem("")
        self.GraphTypeComboBox.setObjectName(u"GraphTypeComboBox")

        self.gridLayout.addWidget(self.GraphTypeComboBox, 0, 3, 1, 1)

        self.ALabel = QLabel(self.DetectorPannel)
        self.ALabel.setObjectName(u"ALabel")
        self.ALabel.setFont(font2)

        self.gridLayout.addWidget(self.ALabel, 0, 0, 1, 1)

        self.BComboBox = QComboBox(self.DetectorPannel)
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.setObjectName(u"BComboBox")

        self.gridLayout.addWidget(self.BComboBox, 2, 1, 1, 1)

        self.AComboBox = QComboBox(self.DetectorPannel)
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.setObjectName(u"AComboBox")

        self.gridLayout.addWidget(self.AComboBox, 0, 1, 1, 1)

        self.BPrimeLabel = QLabel(self.DetectorPannel)
        self.BPrimeLabel.setObjectName(u"BPrimeLabel")
        self.BPrimeLabel.setFont(font3)

        self.gridLayout.addWidget(self.BPrimeLabel, 4, 0, 1, 1)

        self.GraphTypeLabel = QLabel(self.DetectorPannel)
        self.GraphTypeLabel.setObjectName(u"GraphTypeLabel")

        self.gridLayout.addWidget(self.GraphTypeLabel, 0, 2, 1, 1)


        self.horizontalLayout_2.addWidget(self.DetectorPannel)


        self.gridLayout_5.addWidget(self.ParametersAndDetectorChannelPannel, 0, 0, 1, 6)

        self.plotWidget_3 = PlotWidget(self.SecondFullControlPannel)
        self.plotWidget_3.setObjectName(u"plotWidget_3")
        self.plotWidget_3.setMinimumSize(QSize(300, 234))

        self.gridLayout_5.addWidget(self.plotWidget_3, 5, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_5.addItem(self.verticalSpacer, 5, 1, 1, 1)

        self.BellAndExportPannels = QGridLayout()
        self.BellAndExportPannels.setObjectName(u"BellAndExportPannels")
        self.BellAndExportPannels.setHorizontalSpacing(0)
        self.BellPannel = QGroupBox(self.SecondFullControlPannel)
        self.BellPannel.setObjectName(u"BellPannel")
        self.BellPannel.setFont(font)
        self.BellPannel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.BellPannel.setStyleSheet(u"QGroupBox#ExportBox {\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"}")
        self.BellPannel.setTitle(u"Extra Bell Features")
        self.BellPannel.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.BellPannel.setCheckable(False)
        self.gridLayout_4 = QGridLayout(self.BellPannel)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.BHalfWavePlateDoubleSpinBox = QDoubleSpinBox(self.BellPannel)
        self.BHalfWavePlateDoubleSpinBox.setObjectName(u"BHalfWavePlateDoubleSpinBox")
        self.BHalfWavePlateDoubleSpinBox.setMinimum(-400.000000000000000)
        self.BHalfWavePlateDoubleSpinBox.setMaximum(400.000000000000000)
        self.BHalfWavePlateDoubleSpinBox.setSingleStep(22.500000000000000)

        self.gridLayout_4.addWidget(self.BHalfWavePlateDoubleSpinBox, 1, 2, 1, 1)

        self.AHalfWaveLabel = QLabel(self.BellPannel)
        self.AHalfWaveLabel.setObjectName(u"AHalfWaveLabel")

        self.gridLayout_4.addWidget(self.AHalfWaveLabel, 0, 0, 1, 1)

        self.BHalfWaveLabel = QLabel(self.BellPannel)
        self.BHalfWaveLabel.setObjectName(u"BHalfWaveLabel")

        self.gridLayout_4.addWidget(self.BHalfWaveLabel, 1, 0, 1, 1)

        self.AHalfWavePlateDoubleSpinBox = QDoubleSpinBox(self.BellPannel)
        self.AHalfWavePlateDoubleSpinBox.setObjectName(u"AHalfWavePlateDoubleSpinBox")
        self.AHalfWavePlateDoubleSpinBox.setMinimum(-400.000000000000000)
        self.AHalfWavePlateDoubleSpinBox.setMaximum(400.000000000000000)
        self.AHalfWavePlateDoubleSpinBox.setSingleStep(22.500000000000000)

        self.gridLayout_4.addWidget(self.AHalfWavePlateDoubleSpinBox, 0, 2, 1, 1)

        self.NextMeasurementPushButton = QPushButton(self.BellPannel)
        self.NextMeasurementPushButton.setObjectName(u"NextMeasurementPushButton")

        self.gridLayout_4.addWidget(self.NextMeasurementPushButton, 2, 2, 1, 1)

        self.AverageRunsCheckBox = QCheckBox(self.BellPannel)
        self.AverageRunsCheckBox.setObjectName(u"AverageRunsCheckBox")
        self.AverageRunsCheckBox.setEnabled(True)
        self.AverageRunsCheckBox.setBaseSize(QSize(0, 0))
        self.AverageRunsCheckBox.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self.gridLayout_4.addWidget(self.AverageRunsCheckBox, 2, 0, 1, 1)

        self.ExportWaveCheckBox = QCheckBox(self.BellPannel)
        self.ExportWaveCheckBox.setObjectName(u"ExportWaveCheckBox")
        self.ExportWaveCheckBox.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self.gridLayout_4.addWidget(self.ExportWaveCheckBox, 3, 0, 1, 1)


        self.BellAndExportPannels.addWidget(self.BellPannel, 0, 0, 1, 1)

        self.ExportOptionsPannel = QWidget(self.SecondFullControlPannel)
        self.ExportOptionsPannel.setObjectName(u"ExportOptionsPannel")
        self.ExportOptionsPannel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.verticalLayout_4 = QVBoxLayout(self.ExportOptionsPannel)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.ExportInteractionBox = QGroupBox(self.ExportOptionsPannel)
        self.ExportInteractionBox.setObjectName(u"ExportInteractionBox")
        self.ExportInteractionBox.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.verticalLayout_3 = QVBoxLayout(self.ExportInteractionBox)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.RepeatContinouslyCheckBox = QCheckBox(self.ExportInteractionBox)
        self.RepeatContinouslyCheckBox.setObjectName(u"RepeatContinouslyCheckBox")

        self.verticalLayout_3.addWidget(self.RepeatContinouslyCheckBox)

        self.CoincidencesCheckBox = QCheckBox(self.ExportInteractionBox)
        self.CoincidencesCheckBox.setObjectName(u"CoincidencesCheckBox")

        self.verticalLayout_3.addWidget(self.CoincidencesCheckBox)

        self.RawDataCheckBox = QCheckBox(self.ExportInteractionBox)
        self.RawDataCheckBox.setObjectName(u"RawDataCheckBox")

        self.verticalLayout_3.addWidget(self.RawDataCheckBox)

        self.StartStopButtonHolder = QGridLayout()
        self.StartStopButtonHolder.setObjectName(u"StartStopButtonHolder")
        self.StopPushButton = QPushButton(self.ExportInteractionBox)
        self.StopPushButton.setObjectName(u"StopPushButton")

        self.StartStopButtonHolder.addWidget(self.StopPushButton, 1, 2, 1, 1)

        self.StartPushButton = QPushButton(self.ExportInteractionBox)
        self.StartPushButton.setObjectName(u"StartPushButton")

        self.StartStopButtonHolder.addWidget(self.StartPushButton, 1, 0, 1, 1)


        self.verticalLayout_3.addLayout(self.StartStopButtonHolder)


        self.verticalLayout_4.addWidget(self.ExportInteractionBox)

        self.ExportOptionsLabel = QLabel(self.ExportOptionsPannel)
        self.ExportOptionsLabel.setObjectName(u"ExportOptionsLabel")
        self.ExportOptionsLabel.setBaseSize(QSize(0, 0))
        self.ExportOptionsLabel.setFont(font)
        self.ExportOptionsLabel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.ExportOptionsLabel.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.ExportOptionsLabel.setIndent(0)

        self.verticalLayout_4.addWidget(self.ExportOptionsLabel)

        self.verticalLayout_4.setStretch(1, 1)

        self.BellAndExportPannels.addWidget(self.ExportOptionsPannel, 2, 0, 1, 1)

        self.BellAndExportPannels.setRowMinimumHeight(1, 1)

        self.gridLayout_5.addLayout(self.BellAndExportPannels, 1, 3, 1, 3)

        self.plotWidget = PlotWidget(self.SecondFullControlPannel)
        self.plotWidget.setObjectName(u"plotWidget")
        self.plotWidget.setMinimumSize(QSize(300, 234))
        self.plotWidget.setMaximumSize(QSize(390, 16777215))

        self.gridLayout_5.addWidget(self.plotWidget, 5, 4, 1, 1)


        self.horizontalLayout_4.addWidget(self.SecondFullControlPannel)


        self.horizontalLayout_3.addWidget(self.FullControlPannel)

        self.plotWidget_2 = PlotWidget(self.centralwidget)
        self.plotWidget_2.setObjectName(u"plotWidget_2")

        self.horizontalLayout_3.addWidget(self.plotWidget_2)

        self.horizontalLayout_3.setStretch(1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.BPrimeComboBox.setCurrentIndex(3)
        self.APrimeComboBox.setCurrentIndex(2)
        self.BComboBox.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(accessibility)
        MainWindow.setAccessibleDescription("")
#endif // QT_CONFIG(accessibility)
        self.CoincidenceGroupsPannel.setTitle(QCoreApplication.translate("MainWindow", u"Coincidence Groups", None))
        ___qtablewidgetitem = self.CoincidenceGroupsSelectionPannel.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Two Pair", None))
        ___qtablewidgetitem1 = self.CoincidenceGroupsSelectionPannel.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Three Pair", None))
        ___qtablewidgetitem2 = self.CoincidenceGroupsSelectionPannel.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Four Pair", None))

        __sortingEnabled = self.CoincidenceGroupsSelectionPannel.isSortingEnabled()
        self.CoincidenceGroupsSelectionPannel.setSortingEnabled(False)
        ___qtablewidgetitem3 = self.CoincidenceGroupsSelectionPannel.item(0, 0)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"A B", None))
        ___qtablewidgetitem4 = self.CoincidenceGroupsSelectionPannel.item(0, 1)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"A B A'", None))
        ___qtablewidgetitem5 = self.CoincidenceGroupsSelectionPannel.item(0, 2)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"A B A' B'", None))
        ___qtablewidgetitem6 = self.CoincidenceGroupsSelectionPannel.item(1, 0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"A B'", None))
        ___qtablewidgetitem7 = self.CoincidenceGroupsSelectionPannel.item(1, 1)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"A B B'", None))
        ___qtablewidgetitem8 = self.CoincidenceGroupsSelectionPannel.item(2, 0)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"A' B", None))
        ___qtablewidgetitem9 = self.CoincidenceGroupsSelectionPannel.item(2, 1)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"A A' B'", None))
        ___qtablewidgetitem10 = self.CoincidenceGroupsSelectionPannel.item(3, 0)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"A' B'", None))
        ___qtablewidgetitem11 = self.CoincidenceGroupsSelectionPannel.item(3, 1)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"B A' B'", None))
        ___qtablewidgetitem12 = self.CoincidenceGroupsSelectionPannel.item(4, 0)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"A A'", None))
        ___qtablewidgetitem13 = self.CoincidenceGroupsSelectionPannel.item(5, 0)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"B B'", None))
        self.CoincidenceGroupsSelectionPannel.setSortingEnabled(__sortingEnabled)

        self.G2PushButton.setText(QCoreApplication.translate("MainWindow", u"g(2)", None))
        self.BellStatePushButton.setText(QCoreApplication.translate("MainWindow", u"Bell State", None))
        self.ParametersPannel.setTitle(QCoreApplication.translate("MainWindow", u"Parameters", None))
        self.CollectionTimeLabel.setText(QCoreApplication.translate("MainWindow", u"Collection Time (s)", None))
        self.TimingWindowLabel.setText(QCoreApplication.translate("MainWindow", u"Coincidence Timing Window \u00b1 (ns) ", None))
        self.RunsLabel.setText(QCoreApplication.translate("MainWindow", u"Number of Runs", None))
        self.DetectorSignalTypeLabel.setText(QCoreApplication.translate("MainWindow", u"Detector Signal Type", None))
        self.SignalTypeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"TTL", None))
        self.SignalTypeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"NIM", None))

        self.DetectorPannel.setTitle(QCoreApplication.translate("MainWindow", u"Detector Channels", None))
        self.BPrimeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.BPrimeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.BPrimeComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.BPrimeComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.APrimeLabel.setText(QCoreApplication.translate("MainWindow", u"A'", None))
        self.BLabel.setText(QCoreApplication.translate("MainWindow", u"B", None))
        self.APrimeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.APrimeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.APrimeComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.APrimeComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.GraphTypeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"BarChart", None))
        self.GraphTypeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"LineChart", None))

        self.ALabel.setText(QCoreApplication.translate("MainWindow", u"A", None))
        self.BComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.BComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.BComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.BComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.AComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.AComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.AComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.AComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.BPrimeLabel.setText(QCoreApplication.translate("MainWindow", u"B'", None))
        self.GraphTypeLabel.setText(QCoreApplication.translate("MainWindow", u"Select Graph Type", None))
        self.AHalfWaveLabel.setText(QCoreApplication.translate("MainWindow", u"A Half Wave Plate Angle (deg)", None))
        self.BHalfWaveLabel.setText(QCoreApplication.translate("MainWindow", u"B Half Wave Plate Angle (deg)", None))
        self.NextMeasurementPushButton.setText(QCoreApplication.translate("MainWindow", u"Next Measurement", None))
        self.AverageRunsCheckBox.setText(QCoreApplication.translate("MainWindow", u"CSV Run Averaging", None))
        self.ExportWaveCheckBox.setText(QCoreApplication.translate("MainWindow", u"Export Wave Plate Angles", None))
        self.ExportInteractionBox.setTitle("")
        self.RepeatContinouslyCheckBox.setText(QCoreApplication.translate("MainWindow", u"Repeat Continously (ignores number of runs)", None))
        self.CoincidencesCheckBox.setText(QCoreApplication.translate("MainWindow", u"Save Coincidences to CSV", None))
        self.RawDataCheckBox.setText(QCoreApplication.translate("MainWindow", u"Save Raw Data to CSV", None))
        self.StopPushButton.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.StartPushButton.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.ExportOptionsLabel.setText(QCoreApplication.translate("MainWindow", u"Export Options", None))
    # retranslateUi

