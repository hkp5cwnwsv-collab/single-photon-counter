# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'singlephoton_docks.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QAbstractSpinBox, QApplication, QCheckBox,
    QComboBox, QDockWidget, QDoubleSpinBox, QFrame,
    QGridLayout, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QMainWindow, QMenu, QMenuBar,
    QPushButton, QScrollArea, QSizePolicy, QSlider,
    QSpacerItem, QSpinBox, QStatusBar, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

from pyqtgraph import PlotWidget

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1723, 894)
        MainWindow.setBaseSize(QSize(0, 0))
        self.ImportDataAction = QAction(MainWindow)
        self.ImportDataAction.setObjectName(u"ImportDataAction")
        self.ImportDataAction.setVisible(False)
        self.ExportLocationAction = QAction(MainWindow)
        self.ExportLocationAction.setObjectName(u"ExportLocationAction")
        self.ExportLocationAction.setVisible(False)
        self.ExportNameAction = QAction(MainWindow)
        self.ExportNameAction.setObjectName(u"ExportNameAction")
        self.ExportDefaultAction = QAction(MainWindow)
        self.ExportDefaultAction.setObjectName(u"ExportDefaultAction")
        self.ExportDefaultAction.setVisible(False)
        self.QuitAction = QAction(MainWindow)
        self.QuitAction.setObjectName(u"QuitAction")
        self.QuitAction.setVisible(False)
        self.LiveDataAction = QAction(MainWindow)
        self.LiveDataAction.setObjectName(u"LiveDataAction")
        self.LiveDataAction.setCheckable(True)
        self.LiveDataAction.setChecked(True)
        self.LiveDataAction.setVisible(False)
        self.ImportedDataAction = QAction(MainWindow)
        self.ImportedDataAction.setObjectName(u"ImportedDataAction")
        self.ImportedDataAction.setCheckable(True)
        self.ImportedDataAction.setVisible(False)
        self.StartAction = QAction(MainWindow)
        self.StartAction.setObjectName(u"StartAction")
        self.StopAction = QAction(MainWindow)
        self.StopAction.setObjectName(u"StopAction")
        self.NextMeasurementAction = QAction(MainWindow)
        self.NextMeasurementAction.setObjectName(u"NextMeasurementAction")
        self.SaveSetupAction = QAction(MainWindow)
        self.SaveSetupAction.setObjectName(u"SaveSetupAction")
        self.SaveSetupAction.setVisible(False)
        self.LoadSetupAction = QAction(MainWindow)
        self.LoadSetupAction.setObjectName(u"LoadSetupAction")
        self.LoadSetupAction.setVisible(False)
        self.DeviceAction = QAction(MainWindow)
        self.DeviceAction.setObjectName(u"DeviceAction")
        self.DeviceAction.setVisible(False)
        self.AlignmentViewAction = QAction(MainWindow)
        self.AlignmentViewAction.setObjectName(u"AlignmentViewAction")
        self.AlignmentViewAction.setCheckable(True)
        self.AlignmentViewAction.setVisible(False)
        self.ExtraFeaturesAction = QAction(MainWindow)
        self.ExtraFeaturesAction.setObjectName(u"ExtraFeaturesAction")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_6 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.RunBar = QFrame(self.centralwidget)
        self.RunBar.setObjectName(u"RunBar")
        self.RunBar.setFrameShape(QFrame.Shape.StyledPanel)
        self.RunBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.RunBar)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.StartPushButton = QPushButton(self.RunBar)
        self.StartPushButton.setObjectName(u"StartPushButton")

        self.horizontalLayout_2.addWidget(self.StartPushButton)

        self.StopPushButton = QPushButton(self.RunBar)
        self.StopPushButton.setObjectName(u"StopPushButton")

        self.horizontalLayout_2.addWidget(self.StopPushButton)

        self.NextMeasurementPushButton = QPushButton(self.RunBar)
        self.NextMeasurementPushButton.setObjectName(u"NextMeasurementPushButton")

        self.horizontalLayout_2.addWidget(self.NextMeasurementPushButton)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.GraphTypeLabel = QLabel(self.RunBar)
        self.GraphTypeLabel.setObjectName(u"GraphTypeLabel")

        self.horizontalLayout_2.addWidget(self.GraphTypeLabel)

        self.GraphTypeComboBox = QComboBox(self.RunBar)
        self.GraphTypeComboBox.addItem("")
        self.GraphTypeComboBox.addItem("")
        self.GraphTypeComboBox.setObjectName(u"GraphTypeComboBox")

        self.horizontalLayout_2.addWidget(self.GraphTypeComboBox)

        self.HiddenTabsPushButton = QPushButton(self.RunBar)
        self.HiddenTabsPushButton.setObjectName(u"HiddenTabsPushButton")

        self.horizontalLayout_2.addWidget(self.HiddenTabsPushButton)


        self.verticalLayout_6.addWidget(self.RunBar)

        self.CountsHolder = QWidget(self.centralwidget)
        self.CountsHolder.setObjectName(u"CountsHolder")
        self.horizontalLayout_3 = QHBoxLayout(self.CountsHolder)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.plotWidget_2 = PlotWidget(self.CountsHolder)
        self.plotWidget_2.setObjectName(u"plotWidget_2")

        self.horizontalLayout_3.addWidget(self.plotWidget_2)


        self.verticalLayout_6.addWidget(self.CountsHolder)

        self.verticalLayout_6.setStretch(1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.SetupDock = QDockWidget(MainWindow)
        self.SetupDock.setObjectName(u"SetupDock")
        self.SetupDock.setFeatures(QDockWidget.DockWidgetFeature.DockWidgetFloatable|QDockWidget.DockWidgetFeature.DockWidgetMovable)
        self.SetupDockWidgetContents = QWidget()
        self.SetupDockWidgetContents.setObjectName(u"SetupDockWidgetContents")
        self.verticalLayout_2 = QVBoxLayout(self.SetupDockWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.Sidebar = QScrollArea(self.SetupDockWidgetContents)
        self.Sidebar.setObjectName(u"Sidebar")
        self.Sidebar.setMinimumSize(QSize(340, 0))
        self.Sidebar.setMaximumSize(QSize(340, 16777215))
        self.Sidebar.setMouseTracking(False)
        self.Sidebar.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.Sidebar.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.Sidebar.setWidgetResizable(True)
        self.SidebarContents = QWidget()
        self.SidebarContents.setObjectName(u"SidebarContents")
        self.verticalLayout_3 = QVBoxLayout(self.SidebarContents)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.ParametersPannel = QGroupBox(self.SidebarContents)
        self.ParametersPannel.setObjectName(u"ParametersPannel")
        self.ParametersPannel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gridLayout = QGridLayout(self.ParametersPannel)
        self.gridLayout.setObjectName(u"gridLayout")
        self.RunsLabel = QLabel(self.ParametersPannel)
        self.RunsLabel.setObjectName(u"RunsLabel")

        self.gridLayout.addWidget(self.RunsLabel, 2, 0, 1, 1)

        self.CollectionTimeLabel = QLabel(self.ParametersPannel)
        self.CollectionTimeLabel.setObjectName(u"CollectionTimeLabel")

        self.gridLayout.addWidget(self.CollectionTimeLabel, 0, 0, 1, 1)

        self.TimingWindowLabel = QLabel(self.ParametersPannel)
        self.TimingWindowLabel.setObjectName(u"TimingWindowLabel")

        self.gridLayout.addWidget(self.TimingWindowLabel, 1, 0, 1, 1)

        self.CollectionTimeSpinBox = QDoubleSpinBox(self.ParametersPannel)
        self.CollectionTimeSpinBox.setObjectName(u"CollectionTimeSpinBox")
        self.CollectionTimeSpinBox.setDecimals(1)
        self.CollectionTimeSpinBox.setMinimum(0.100000000000000)
        self.CollectionTimeSpinBox.setMaximum(999.000000000000000)
        self.CollectionTimeSpinBox.setStepType(QAbstractSpinBox.StepType.AdaptiveDecimalStepType)
        self.CollectionTimeSpinBox.setValue(1.000000000000000)

        self.gridLayout.addWidget(self.CollectionTimeSpinBox, 0, 1, 1, 1)

        self.TimingWindowSpinBox = QSpinBox(self.ParametersPannel)
        self.TimingWindowSpinBox.setObjectName(u"TimingWindowSpinBox")
        self.TimingWindowSpinBox.setMinimum(1)
        self.TimingWindowSpinBox.setMaximum(999)
        self.TimingWindowSpinBox.setSingleStep(1)
        self.TimingWindowSpinBox.setValue(5)

        self.gridLayout.addWidget(self.TimingWindowSpinBox, 1, 1, 1, 1)

        self.DetectorSignalTypeLabel = QLabel(self.ParametersPannel)
        self.DetectorSignalTypeLabel.setObjectName(u"DetectorSignalTypeLabel")

        self.gridLayout.addWidget(self.DetectorSignalTypeLabel, 3, 0, 1, 1)

        self.RunsSpinBox = QSpinBox(self.ParametersPannel)
        self.RunsSpinBox.setObjectName(u"RunsSpinBox")
        self.RunsSpinBox.setMinimum(1)
        self.RunsSpinBox.setMaximum(999)

        self.gridLayout.addWidget(self.RunsSpinBox, 2, 1, 1, 1)

        self.SignalTypeComboBox = QComboBox(self.ParametersPannel)
        self.SignalTypeComboBox.addItem("")
        self.SignalTypeComboBox.addItem("")
        self.SignalTypeComboBox.setObjectName(u"SignalTypeComboBox")

        self.gridLayout.addWidget(self.SignalTypeComboBox, 3, 1, 1, 1)

        self.RepeatContinouslyCheckBox = QCheckBox(self.ParametersPannel)
        self.RepeatContinouslyCheckBox.setObjectName(u"RepeatContinouslyCheckBox")

        self.gridLayout.addWidget(self.RepeatContinouslyCheckBox, 4, 0, 1, 2)


        self.verticalLayout_3.addWidget(self.ParametersPannel)

        self.CoincidenceGroupsPannel = QGroupBox(self.SidebarContents)
        self.CoincidenceGroupsPannel.setObjectName(u"CoincidenceGroupsPannel")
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
        self.CoincidenceGroupsSelectionPannel.setMinimumSize(QSize(0, 215))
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

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.G2PushButton = QPushButton(self.CoincidenceGroupsPannel)
        self.G2PushButton.setObjectName(u"G2PushButton")

        self.horizontalLayout.addWidget(self.G2PushButton)

        self.BellStatePushButton = QPushButton(self.CoincidenceGroupsPannel)
        self.BellStatePushButton.setObjectName(u"BellStatePushButton")

        self.horizontalLayout.addWidget(self.BellStatePushButton)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_3.addWidget(self.CoincidenceGroupsPannel)

        self.ExportInteractionBox = QGroupBox(self.SidebarContents)
        self.ExportInteractionBox.setObjectName(u"ExportInteractionBox")
        self.ExportInteractionBox.setMinimumSize(QSize(0, 0))
        self.ExportInteractionBox.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.gridLayout_2 = QGridLayout(self.ExportInteractionBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.CoincidencesCheckBox = QCheckBox(self.ExportInteractionBox)
        self.CoincidencesCheckBox.setObjectName(u"CoincidencesCheckBox")

        self.gridLayout_2.addWidget(self.CoincidencesCheckBox, 0, 0, 1, 1)

        self.AverageRunsCheckBox = QCheckBox(self.ExportInteractionBox)
        self.AverageRunsCheckBox.setObjectName(u"AverageRunsCheckBox")
        self.AverageRunsCheckBox.setEnabled(True)
        self.AverageRunsCheckBox.setBaseSize(QSize(0, 0))
        self.AverageRunsCheckBox.setLayoutDirection(Qt.LayoutDirection.LeftToRight)

        self.gridLayout_2.addWidget(self.AverageRunsCheckBox, 1, 0, 1, 1)

        self.RawDataCheckBox = QCheckBox(self.ExportInteractionBox)
        self.RawDataCheckBox.setObjectName(u"RawDataCheckBox")
        font = QFont()
        font.setBold(False)
        self.RawDataCheckBox.setFont(font)

        self.gridLayout_2.addWidget(self.RawDataCheckBox, 2, 0, 1, 1)


        self.verticalLayout_3.addWidget(self.ExportInteractionBox)

        self.DetectorPannel = QGroupBox(self.SidebarContents)
        self.DetectorPannel.setObjectName(u"DetectorPannel")
        self.DetectorPannel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gridLayout_3 = QGridLayout(self.DetectorPannel)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.ALabel = QLabel(self.DetectorPannel)
        self.ALabel.setObjectName(u"ALabel")
        font1 = QFont()
        font1.setPointSize(20)
        font1.setBold(False)
        self.ALabel.setFont(font1)

        self.gridLayout_3.addWidget(self.ALabel, 0, 0, 1, 1)

        self.AComboBox = QComboBox(self.DetectorPannel)
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.addItem("")
        self.AComboBox.setObjectName(u"AComboBox")

        self.gridLayout_3.addWidget(self.AComboBox, 0, 1, 1, 1)

        self.APrimeLabel = QLabel(self.DetectorPannel)
        self.APrimeLabel.setObjectName(u"APrimeLabel")
        self.APrimeLabel.setFont(font1)

        self.gridLayout_3.addWidget(self.APrimeLabel, 0, 2, 1, 1)

        self.APrimeComboBox = QComboBox(self.DetectorPannel)
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.addItem("")
        self.APrimeComboBox.setObjectName(u"APrimeComboBox")

        self.gridLayout_3.addWidget(self.APrimeComboBox, 0, 3, 1, 1)

        self.BLabel = QLabel(self.DetectorPannel)
        self.BLabel.setObjectName(u"BLabel")
        font2 = QFont()
        font2.setPointSize(20)
        self.BLabel.setFont(font2)

        self.gridLayout_3.addWidget(self.BLabel, 1, 0, 1, 1)

        self.BComboBox = QComboBox(self.DetectorPannel)
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.addItem("")
        self.BComboBox.setObjectName(u"BComboBox")

        self.gridLayout_3.addWidget(self.BComboBox, 1, 1, 1, 1)

        self.BPrimeLabel = QLabel(self.DetectorPannel)
        self.BPrimeLabel.setObjectName(u"BPrimeLabel")
        self.BPrimeLabel.setFont(font2)

        self.gridLayout_3.addWidget(self.BPrimeLabel, 1, 2, 1, 1)

        self.BPrimeComboBox = QComboBox(self.DetectorPannel)
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.addItem("")
        self.BPrimeComboBox.setObjectName(u"BPrimeComboBox")
        self.BPrimeComboBox.setBaseSize(QSize(0, 0))

        self.gridLayout_3.addWidget(self.BPrimeComboBox, 1, 3, 1, 1)


        self.verticalLayout_3.addWidget(self.DetectorPannel)

        self.BellPannel = QGroupBox(self.SidebarContents)
        self.BellPannel.setObjectName(u"BellPannel")
        self.BellPannel.setMinimumSize(QSize(0, 0))
        self.BellPannel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.BellPannel.setTitle(u"Extra Bell Features")
        self.BellPannel.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.BellPannel.setCheckable(False)
        self.gridLayout_4 = QGridLayout(self.BellPannel)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.AHalfWaveLabel = QLabel(self.BellPannel)
        self.AHalfWaveLabel.setObjectName(u"AHalfWaveLabel")

        self.gridLayout_4.addWidget(self.AHalfWaveLabel, 0, 0, 1, 1)

        self.AHalfWavePlateDoubleSpinBox = QDoubleSpinBox(self.BellPannel)
        self.AHalfWavePlateDoubleSpinBox.setObjectName(u"AHalfWavePlateDoubleSpinBox")
        self.AHalfWavePlateDoubleSpinBox.setMinimum(-400.000000000000000)
        self.AHalfWavePlateDoubleSpinBox.setMaximum(400.000000000000000)
        self.AHalfWavePlateDoubleSpinBox.setSingleStep(22.500000000000000)

        self.gridLayout_4.addWidget(self.AHalfWavePlateDoubleSpinBox, 0, 1, 1, 1)

        self.BHalfWaveLabel = QLabel(self.BellPannel)
        self.BHalfWaveLabel.setObjectName(u"BHalfWaveLabel")

        self.gridLayout_4.addWidget(self.BHalfWaveLabel, 1, 0, 1, 1)

        self.BHalfWavePlateDoubleSpinBox = QDoubleSpinBox(self.BellPannel)
        self.BHalfWavePlateDoubleSpinBox.setObjectName(u"BHalfWavePlateDoubleSpinBox")
        self.BHalfWavePlateDoubleSpinBox.setMinimum(-400.000000000000000)
        self.BHalfWavePlateDoubleSpinBox.setMaximum(400.000000000000000)
        self.BHalfWavePlateDoubleSpinBox.setSingleStep(22.500000000000000)

        self.gridLayout_4.addWidget(self.BHalfWavePlateDoubleSpinBox, 1, 1, 1, 1)

        self.ExportWaveCheckBox = QCheckBox(self.BellPannel)
        self.ExportWaveCheckBox.setObjectName(u"ExportWaveCheckBox")
        self.ExportWaveCheckBox.setLayoutDirection(Qt.LayoutDirection.LeftToRight)

        self.gridLayout_4.addWidget(self.ExportWaveCheckBox, 2, 0, 1, 2)


        self.verticalLayout_3.addWidget(self.BellPannel)

        self.verticalSpacer = QSpacerItem(20, 1, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.Sidebar.setWidget(self.SidebarContents)

        self.verticalLayout_2.addWidget(self.Sidebar)

        self.SetupDock.setWidget(self.SetupDockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.SetupDock)
        self.SinglesDock = QDockWidget(MainWindow)
        self.SinglesDock.setObjectName(u"SinglesDock")
        self.SinglesDock.setFeatures(QDockWidget.DockWidgetFeature.DockWidgetFloatable|QDockWidget.DockWidgetFeature.DockWidgetMovable)
        self.SinglesDockWidgetContents = QWidget()
        self.SinglesDockWidgetContents.setObjectName(u"SinglesDockWidgetContents")
        self.verticalLayout_4 = QVBoxLayout(self.SinglesDockWidgetContents)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.plotWidget_3 = PlotWidget(self.SinglesDockWidgetContents)
        self.plotWidget_3.setObjectName(u"plotWidget_3")
        self.plotWidget_3.setMinimumSize(QSize(280, 160))

        self.verticalLayout_4.addWidget(self.plotWidget_3)

        self.SinglesDock.setWidget(self.SinglesDockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.SinglesDock)
        self.TimingDock = QDockWidget(MainWindow)
        self.TimingDock.setObjectName(u"TimingDock")
        self.TimingDock.setFeatures(QDockWidget.DockWidgetFeature.DockWidgetFloatable|QDockWidget.DockWidgetFeature.DockWidgetMovable)
        self.TimingDockWidgetContents = QWidget()
        self.TimingDockWidgetContents.setObjectName(u"TimingDockWidgetContents")
        self.verticalLayout_5 = QVBoxLayout(self.TimingDockWidgetContents)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.plotWidget = PlotWidget(self.TimingDockWidgetContents)
        self.plotWidget.setObjectName(u"plotWidget")
        self.plotWidget.setMinimumSize(QSize(280, 160))
        self.plotWidget.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout_5.addWidget(self.plotWidget)

        self.TimingDock.setWidget(self.TimingDockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.TimingDock)
        self.AlignmentDock = QDockWidget(MainWindow)
        self.AlignmentDock.setObjectName(u"AlignmentDock")
        self.AlignmentDock.setEnabled(True)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.AlignmentDock.sizePolicy().hasHeightForWidth())
        self.AlignmentDock.setSizePolicy(sizePolicy)
        self.AlignmentDock.setMinimumSize(QSize(640, 420))
        self.AlignmentDock.setFloating(True)
        self.AlignmentDock.setFeatures(QDockWidget.DockWidgetFeature.DockWidgetFloatable|QDockWidget.DockWidgetFeature.DockWidgetMovable)
        self.AlignmentDockContents = QWidget()
        self.AlignmentDockContents.setObjectName(u"AlignmentDockContents")
        self.verticalLayout_8 = QVBoxLayout(self.AlignmentDockContents)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.AlignmentPage = QWidget(self.AlignmentDockContents)
        self.AlignmentPage.setObjectName(u"AlignmentPage")
        self.verticalLayout_7 = QVBoxLayout(self.AlignmentPage)
        self.verticalLayout_7.setSpacing(8)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(20, 16, 20, 16)
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.AlignmentSourceLabel = QLabel(self.AlignmentPage)
        self.AlignmentSourceLabel.setObjectName(u"AlignmentSourceLabel")

        self.horizontalLayout_4.addWidget(self.AlignmentSourceLabel)

        self.AlignmentSourceComboBox = QComboBox(self.AlignmentPage)
        self.AlignmentSourceComboBox.setObjectName(u"AlignmentSourceComboBox")
        self.AlignmentSourceComboBox.setMinimumSize(QSize(140, 0))

        self.horizontalLayout_4.addWidget(self.AlignmentSourceComboBox)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)

        self.AlignmentAverageLabel = QLabel(self.AlignmentPage)
        self.AlignmentAverageLabel.setObjectName(u"AlignmentAverageLabel")

        self.horizontalLayout_4.addWidget(self.AlignmentAverageLabel)

        self.AlignmentAverageSpinBox = QSpinBox(self.AlignmentPage)
        self.AlignmentAverageSpinBox.setObjectName(u"AlignmentAverageSpinBox")
        self.AlignmentAverageSpinBox.setMinimum(1)
        self.AlignmentAverageSpinBox.setMaximum(50)

        self.horizontalLayout_4.addWidget(self.AlignmentAverageSpinBox)

        self.AlignmentVolumeSlider = QSlider(self.AlignmentPage)
        self.AlignmentVolumeSlider.setObjectName(u"AlignmentVolumeSlider")
        self.AlignmentVolumeSlider.setMinimumSize(QSize(100, 0))
        self.AlignmentVolumeSlider.setMaximumSize(QSize(160, 16777215))
        self.AlignmentVolumeSlider.setMaximum(100)
        self.AlignmentVolumeSlider.setValue(50)
        self.AlignmentVolumeSlider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_4.addWidget(self.AlignmentVolumeSlider)

        self.AlignmentToneCheckBox = QCheckBox(self.AlignmentPage)
        self.AlignmentToneCheckBox.setObjectName(u"AlignmentToneCheckBox")

        self.horizontalLayout_4.addWidget(self.AlignmentToneCheckBox)


        self.verticalLayout_7.addLayout(self.horizontalLayout_4)

        self.verticalSpacer_2 = QSpacerItem(20, 176, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer_2)

        self.AlignmentRateLabel = QLabel(self.AlignmentPage)
        self.AlignmentRateLabel.setObjectName(u"AlignmentRateLabel")
        self.AlignmentRateLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.AlignmentRateLabel)

        self.AlignmentUnitLabel = QLabel(self.AlignmentPage)
        self.AlignmentUnitLabel.setObjectName(u"AlignmentUnitLabel")
        self.AlignmentUnitLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.AlignmentUnitLabel)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_3)

        self.AlignmentBestLabel = QLabel(self.AlignmentPage)
        self.AlignmentBestLabel.setObjectName(u"AlignmentBestLabel")

        self.horizontalLayout_5.addWidget(self.AlignmentBestLabel)

        self.AlignmentResetPushButton = QPushButton(self.AlignmentPage)
        self.AlignmentResetPushButton.setObjectName(u"AlignmentResetPushButton")

        self.horizontalLayout_5.addWidget(self.AlignmentResetPushButton)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_4)


        self.verticalLayout_7.addLayout(self.horizontalLayout_5)

        self.verticalSpacer_3 = QSpacerItem(20, 176, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer_3)

        self.AlignmentMessageLabel = QLabel(self.AlignmentPage)
        self.AlignmentMessageLabel.setObjectName(u"AlignmentMessageLabel")
        self.AlignmentMessageLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.AlignmentMessageLabel.setWordWrap(True)

        self.verticalLayout_7.addWidget(self.AlignmentMessageLabel)


        self.verticalLayout_8.addWidget(self.AlignmentPage)

        self.AlignmentDock.setWidget(self.AlignmentDockContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.AlignmentDock)
        self.menuBar = QMenuBar(MainWindow)
        self.menuBar.setObjectName(u"menuBar")
        self.FileMenu = QMenu(self.menuBar)
        self.FileMenu.setObjectName(u"FileMenu")
        self.DataSourceMenu = QMenu(self.FileMenu)
        self.DataSourceMenu.setObjectName(u"DataSourceMenu")
        self.MeasurementMenu = QMenu(self.menuBar)
        self.MeasurementMenu.setObjectName(u"MeasurementMenu")
        self.ViewMenu = QMenu(self.menuBar)
        self.ViewMenu.setObjectName(u"ViewMenu")
        MainWindow.setMenuBar(self.menuBar)

        self.menuBar.addAction(self.FileMenu.menuAction())
        self.menuBar.addAction(self.MeasurementMenu.menuAction())
        self.menuBar.addAction(self.ViewMenu.menuAction())
        self.FileMenu.addAction(self.ImportDataAction)
        self.FileMenu.addAction(self.DataSourceMenu.menuAction())
        self.FileMenu.addSeparator()
        self.FileMenu.addAction(self.ExportLocationAction)
        self.FileMenu.addAction(self.ExportNameAction)
        self.FileMenu.addAction(self.ExportDefaultAction)
        self.FileMenu.addSeparator()
        self.FileMenu.addAction(self.QuitAction)
        self.DataSourceMenu.addAction(self.LiveDataAction)
        self.DataSourceMenu.addAction(self.ImportedDataAction)
        self.MeasurementMenu.addAction(self.StartAction)
        self.MeasurementMenu.addAction(self.StopAction)
        self.MeasurementMenu.addAction(self.NextMeasurementAction)
        self.MeasurementMenu.addSeparator()
        self.MeasurementMenu.addAction(self.SaveSetupAction)
        self.MeasurementMenu.addAction(self.LoadSetupAction)
        self.MeasurementMenu.addSeparator()
        self.MeasurementMenu.addAction(self.DeviceAction)
        self.ViewMenu.addAction(self.AlignmentViewAction)
        self.ViewMenu.addAction(self.ExtraFeaturesAction)

        self.retranslateUi(MainWindow)
        self.StartAction.triggered.connect(self.StartPushButton.click)
        self.StopAction.triggered.connect(self.StopPushButton.click)
        self.NextMeasurementAction.triggered.connect(self.NextMeasurementPushButton.click)
        self.ExtraFeaturesAction.triggered.connect(self.HiddenTabsPushButton.click)
        self.QuitAction.triggered.connect(MainWindow.close)
        self.AlignmentViewAction.toggled.connect(self.AlignmentDock.setVisible)

        self.APrimeComboBox.setCurrentIndex(2)
        self.BComboBox.setCurrentIndex(1)
        self.BPrimeComboBox.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(accessibility)
        MainWindow.setAccessibleDescription("")
#endif // QT_CONFIG(accessibility)
        self.ImportDataAction.setText(QCoreApplication.translate("MainWindow", u"Import data...", None))
        self.ExportLocationAction.setText(QCoreApplication.translate("MainWindow", u"Export location...", None))
        self.ExportNameAction.setText(QCoreApplication.translate("MainWindow", u"Name export files...", None))
        self.ExportDefaultAction.setText(QCoreApplication.translate("MainWindow", u"Use default folder and names", None))
        self.QuitAction.setText(QCoreApplication.translate("MainWindow", u"Quit", None))
#if QT_CONFIG(shortcut)
        self.QuitAction.setShortcut(QCoreApplication.translate("MainWindow", u"Meta+Q", None))
#endif // QT_CONFIG(shortcut)
        self.LiveDataAction.setText(QCoreApplication.translate("MainWindow", u"Live from the time tagger", None))
        self.ImportedDataAction.setText(QCoreApplication.translate("MainWindow", u"Import file", None))
        self.StartAction.setText(QCoreApplication.translate("MainWindow", u"Start", None))
#if QT_CONFIG(shortcut)
        self.StartAction.setShortcut(QCoreApplication.translate("MainWindow", u"F5", None))
#endif // QT_CONFIG(shortcut)
        self.StopAction.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
#if QT_CONFIG(shortcut)
        self.StopAction.setShortcut(QCoreApplication.translate("MainWindow", u"F6", None))
#endif // QT_CONFIG(shortcut)
        self.NextMeasurementAction.setText(QCoreApplication.translate("MainWindow", u"Next Measurement", None))
#if QT_CONFIG(shortcut)
        self.NextMeasurementAction.setShortcut(QCoreApplication.translate("MainWindow", u"F7", None))
#endif // QT_CONFIG(shortcut)
        self.SaveSetupAction.setText(QCoreApplication.translate("MainWindow", u"Save this setup...", None))
        self.LoadSetupAction.setText(QCoreApplication.translate("MainWindow", u"Load setup", None))
        self.DeviceAction.setText(QCoreApplication.translate("MainWindow", u"Time tagger...", None))
        self.AlignmentViewAction.setText(QCoreApplication.translate("MainWindow", u"Alignment view", None))
        self.ExtraFeaturesAction.setText(QCoreApplication.translate("MainWindow", u"Extra features...", None))
        self.StartPushButton.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.StopPushButton.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.NextMeasurementPushButton.setText(QCoreApplication.translate("MainWindow", u"Next Measurement", None))
        self.GraphTypeLabel.setText(QCoreApplication.translate("MainWindow", u"Select Graph Type", None))
        self.GraphTypeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"BarChart", None))
        self.GraphTypeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"LineChart", None))

        self.HiddenTabsPushButton.setText(QCoreApplication.translate("MainWindow", u"Extra Features", None))
        self.SetupDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Setup", None))
        self.ParametersPannel.setTitle(QCoreApplication.translate("MainWindow", u"Parameters", None))
        self.RunsLabel.setText(QCoreApplication.translate("MainWindow", u"Number of Runs", None))
        self.CollectionTimeLabel.setText(QCoreApplication.translate("MainWindow", u"Collection Time (s)", None))
        self.TimingWindowLabel.setText(QCoreApplication.translate("MainWindow", u"Coincidence Window \u00b1 (ns)", None))
        self.DetectorSignalTypeLabel.setText(QCoreApplication.translate("MainWindow", u"Detector Signal Type", None))
        self.SignalTypeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"TTL", None))
        self.SignalTypeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"NIM", None))

        self.RepeatContinouslyCheckBox.setText(QCoreApplication.translate("MainWindow", u"Repeat until Stop", None))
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
        self.ExportInteractionBox.setTitle(QCoreApplication.translate("MainWindow", u"Export Options", None))
        self.CoincidencesCheckBox.setText(QCoreApplication.translate("MainWindow", u"Save Coincidences to CSV", None))
        self.AverageRunsCheckBox.setText(QCoreApplication.translate("MainWindow", u"CSV Run Averaging", None))
        self.RawDataCheckBox.setText(QCoreApplication.translate("MainWindow", u"Save Raw Data to CSV", None))
        self.DetectorPannel.setTitle(QCoreApplication.translate("MainWindow", u"Detector Channels", None))
        self.ALabel.setText(QCoreApplication.translate("MainWindow", u"A", None))
        self.AComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.AComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.AComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.AComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.APrimeLabel.setText(QCoreApplication.translate("MainWindow", u"A'", None))
        self.APrimeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.APrimeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.APrimeComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.APrimeComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.BLabel.setText(QCoreApplication.translate("MainWindow", u"B", None))
        self.BComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.BComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.BComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.BComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.BPrimeLabel.setText(QCoreApplication.translate("MainWindow", u"B'", None))
        self.BPrimeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.BPrimeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.BPrimeComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3", None))
        self.BPrimeComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4", None))

        self.AHalfWaveLabel.setText(QCoreApplication.translate("MainWindow", u"A half-wave plate (deg)", None))
        self.BHalfWaveLabel.setText(QCoreApplication.translate("MainWindow", u"B half-wave plate (deg)", None))
        self.ExportWaveCheckBox.setText(QCoreApplication.translate("MainWindow", u"Export Wave Plate Angles", None))
        self.SinglesDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Singles", None))
        self.TimingDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Arrival times", None))
        self.AlignmentDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Alignment view", None))
        self.AlignmentSourceLabel.setText(QCoreApplication.translate("MainWindow", u"Follow", None))
        self.AlignmentAverageLabel.setText(QCoreApplication.translate("MainWindow", u"Average of runs", None))
        self.AlignmentToneCheckBox.setText(QCoreApplication.translate("MainWindow", u"Tone", None))
        self.AlignmentRateLabel.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        self.AlignmentUnitLabel.setText(QCoreApplication.translate("MainWindow", u"counts/s", None))
        self.AlignmentBestLabel.setText(QCoreApplication.translate("MainWindow", u"Best so far: \u2014", None))
        self.AlignmentResetPushButton.setText(QCoreApplication.translate("MainWindow", u"Reset best", None))
        self.AlignmentMessageLabel.setText("")
        self.FileMenu.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.DataSourceMenu.setTitle(QCoreApplication.translate("MainWindow", u"Data source", None))
        self.MeasurementMenu.setTitle(QCoreApplication.translate("MainWindow", u"Measurement", None))
        self.ViewMenu.setTitle(QCoreApplication.translate("MainWindow", u"View", None))
    # retranslateUi

