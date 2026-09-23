from program import start_programu
import sys
import os
from PySide6.QtCore import Qt, QUrl
from PySide6.QtWidgets import QStyle
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QFileDialog,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QDialog,
    QFrame,
    QSplitter,
    QTextEdit,
)

from program import start_programu
from konsola import Konsola

def wyswietlanie_listy():
    ...

def edycja():
    ...

def rysowanie_po_obrazie():
    ...

def stworz_gui(self):

    # ------------------------------------------------------
    # GŁÓWNY LAYOUT
    # ------------------------------------------------------

    main_layout = QVBoxLayout(self)
    main_layout.setContentsMargins(24, 20, 24, 16)
    main_layout.setSpacing(15)

    # ------------------------------------------------------
    # NAGŁÓWEK
    # ------------------------------------------------------

    title = QLabel("GENERATOR RAPORTÓW")
    title.setObjectName("title")

    subtitle = QLabel("HOMOGENNOŚCI FANTOMÓW")
    subtitle.setObjectName("subtitle")

    main_layout.addWidget(title)
    #main_layout.addWidget(subtitle)

    # ------------------------------------------------------
    # SPLITTER
    # ------------------------------------------------------

    splitter = QSplitter(Qt.Horizontal)

    # ======================================================
    # LEWY PANEL
    # ======================================================

    left_panel = QFrame()
    left_panel.setObjectName("leftPanel")

    left_layout = QVBoxLayout(left_panel)
    left_layout.setContentsMargins(20, 20, 20, 20)
    left_layout.setSpacing(15)
    left_layout.setAlignment(Qt.AlignTop)

    # Nagłówek sekcji

    section_title = QLabel("DANE WEJŚCIOWE")
    section_title.setObjectName("sectionTitle")

    left_layout.addWidget(section_title)

    # ------------------------------------------------------
    # FOLDER DICOM
    # ------------------------------------------------------

    label_dicom = QLabel("Folder z obrazami DICOM")

    self.input_dicom = QLineEdit()
    self.input_dicom.setPlaceholderText(
        "Wybierz folder z obrazami DICOM..."
    )
    self.input_dicom.setReadOnly(True)

    button_dicom = QPushButton("Wybierz folder")
    button_dicom.clicked.connect(self.wybierz_folder)

    row_dicom = QHBoxLayout()
    row_dicom.addWidget(self.input_dicom)
    row_dicom.addWidget(button_dicom)

    left_layout.addWidget(label_dicom)
    left_layout.addLayout(row_dicom)

    # ------------------------------------------------------
    # PLIK WYNIKOWY
    # ------------------------------------------------------

    label_excel = QLabel("Miejsce zapisu pliku Excel")

    self.input_excel = QLineEdit()
    self.input_excel.setPlaceholderText(
        "Wybierz miejsce zapisu..."
    )
    self.input_excel.setReadOnly(True)

    button_excel = QPushButton("Wybierz folder")
    button_excel.clicked.connect(self.wybierz_plik)

    row_excel = QHBoxLayout()
    row_excel.addWidget(self.input_excel)
    row_excel.addWidget(button_excel)

    left_layout.addWidget(label_excel)
    left_layout.addLayout(row_excel)

    # ------------------------------------------------------
    # PARAMETRY ANALIZY
    # ------------------------------------------------------

    parameters_frame = QFrame()
    parameters_frame.setObjectName("parametersFrame")

    parameters_layout = QHBoxLayout(parameters_frame)
    parameters_layout.setContentsMargins(0, 0, 0, 0)
    parameters_layout.setSpacing(10)

    # -------------------------
    # RADIUS
    # -------------------------

    radius_layout = QVBoxLayout()

    label_radius = QLabel("Promień")

    self.input_diameter = QLineEdit()
    self.input_diameter.setText("5")
    self.input_diameter.setFixedWidth(100)

    radius_layout.addWidget(label_radius)
    radius_layout.setContentsMargins(0,0,20,0)
    radius_layout.addWidget(self.input_diameter)

    # -------------------------
    # ODCIĘCIE BRZEGOWE
    # -------------------------

    odciete_layout = QVBoxLayout()

    label_odciete = QLabel("Odrzucone brzegowe")

    self.input_odciete = QLineEdit()
    self.input_odciete.setText("11")
    self.input_odciete.setFixedWidth(100)

    odciete_layout.addWidget(label_odciete)
    odciete_layout.addWidget(self.input_odciete)

    # -------------------------
    # DODANIE DO KONTENERA
    # -------------------------

    parameters_layout.addLayout(radius_layout)
    parameters_layout.addLayout(odciete_layout)
    parameters_layout.addStretch()

    left_layout.addWidget(parameters_frame)

    # ------------------------------------------------------
    # SPACER
    # ------------------------------------------------------

    left_layout.addStretch()

    # ------------------------------------------------------
    # PRZYCISK START
    # ------------------------------------------------------

    self.button_start = QPushButton(
        "▶   ROZPOCZNIJ ANALIZĘ"
    )

    self.button_start.setObjectName("startButton")
    self.button_start.setMinimumHeight(50)

    self.button_start.clicked.connect(
        self.uruchom_analyse
    )

    left_layout.addWidget(self.button_start)

    # ------------------------------------------------------
    # STATUS
    # ------------------------------------------------------

    self.status = QLabel(
        "●  Nie wybrano danych"
    )

    self.status.setObjectName("status")

    left_layout.addWidget(self.status)

    # ------------------------------------------------------
    # EXCEL OTWARCIE
    # ------------------------------------------------------

    self.button_open_excel = QPushButton(
        "OTWÓRZ WYGENEROWANY EXCEL"
    )

    self.button_open_excel.setEnabled(False)

    self.button_open_excel.clicked.connect(
        self.otworz_excel
    )

    left_layout.addWidget(self.button_open_excel)

    #left_layout.addStretch()

    # ======================================================
    # PRAWY PANEL
    # ======================================================

    right_panel = QFrame()
    right_panel.setObjectName("rightPanel")

    right_layout = QVBoxLayout(right_panel)
    right_layout.setContentsMargins(20, 20, 20, 20)
    right_layout.setAlignment(Qt.AlignTop)

    console_title = QLabel("KONSOLA")
    console_title.setObjectName("sectionTitle")

    right_layout.addWidget(console_title)

    self.konsola = QTextEdit()
    self.konsola.setReadOnly(True)

    self.konsola.setPlaceholderText(
        "Komunikaty programu..."
    )

    right_layout.addWidget(self.konsola,1)

    # ------------------------------------------------------
    # SPLITTER
    # ------------------------------------------------------

    splitter.addWidget(left_panel)
    splitter.addWidget(right_panel)

    splitter.setSizes([550, 450])

    main_layout.addWidget(splitter,1)
