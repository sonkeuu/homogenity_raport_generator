import sys
import os

# import numpy as np
# import pydicom
from PySide6.QtCore import Qt, QUrl, QSize
from PySide6.QtWidgets import QStyle
from PySide6.QtGui import QDesktopServices, QImage
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QFileDialog,
    # QDialog,
    # QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSplitter,
    QTextEdit,
    QStackedWidget,
)

# from PySide6.QtGui import QPixmap
# from PySide6.QtWidgets import QGridLayout
#
# from Project.edycja import stworz_gui
from program import start_programu
from konsola import Konsola
# from zmienne import lista_roi

#global przelacz_gui
przelacz_gui = 0

class Aplikacja(QWidget):

    def __init__(self):
        super().__init__()

        self.katalog_dicom = ""
        self.plik_wynikowy = ""

        self.setWindowTitle("Generator raportów")
        self.setWindowIcon(
            self.style().standardIcon(QStyle.SP_FileIcon)
        )
        self.resize(950, 600)
        self.setMinimumSize(850, 550)

        self.stack = QStackedWidget()

        self.stworz_gui()
        self.stworz_form()
        self.stworz_przyciski()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.stack)
        layout.addWidget(self.button_frame)

        self.styluj_gui()

    # ==========================================================
    # GUI
    # ==========================================================

    def stworz_przyciski(self):

        self.button_frame = QFrame()
        self.button_frame.setObjectName("buttonFrame")

        button_layout = QHBoxLayout(self.button_frame)
        button_layout.setContentsMargins(20, 5, 20, 10)
        button_layout.setSpacing(10)
        button_layout.setAlignment(Qt.AlignBottom)



        pass

    def stworz_gui(self):

        # ------------------------------------------------------
        # GŁÓWNY LAYOUT
        # ------------------------------------------------------

        page = QWidget()
        main_layout = QVBoxLayout(page)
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

        label_radius = QLabel("Średnica ROI [cm]")

        self.input_radius = QLineEdit()
        self.input_radius.setText("3")
        self.input_radius.setFixedWidth(100)

        radius_layout.addWidget(label_radius)
        radius_layout.setContentsMargins(0,0,20,0)
        radius_layout.addWidget(self.input_radius)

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
        # PARAMETRY BUTTONÓW
        # ------------------------------------------------------

        button_frame = QFrame()
        button_frame.setObjectName("buttonFrame")

        button_layout = QHBoxLayout(button_frame)
        button_layout.setContentsMargins(0, 0, 0, 0)
        button_layout.setSpacing(10)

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

        self.button_dialog = QPushButton(
            "PRZEŁĄCZ PODGLĄD"
        )
        self.button_dialog.setEnabled(True)
        self.button_dialog.clicked.connect(
            self.otworz_dialog
        )
        left_layout.addWidget(self.button_dialog)

        #left_layout.addStretch()

        # -------------------------
        # DODANIE DO KONTENERA
        # -------------------------

        button_layout.addWidget(self.button_open_excel)
        button_layout.addWidget(self.button_dialog)
        #button_layout.addStretch()

        left_layout.addWidget(button_frame)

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

        self.stack.addWidget(page)

    def stworz_form(self):

        # ------------------------------------------------------
        # GŁÓWNY LAYOUT
        # ------------------------------------------------------

        page = QWidget()
        main_layout = QVBoxLayout(page)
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

        section_title = QLabel("WARSTWY")
        section_title.setObjectName("sectionTitle")

        left_layout.addWidget(section_title)

        # ------------------------------------------------------
        # OBRAZY DO WYBORU
        # ------------------------------------------------------


        # ------------------------------------------------------
        # SPACER
        # ------------------------------------------------------

        left_layout.addStretch()

    #     # ------------------------------------------------------
    #     # PRZYCISK START
    #     # ------------------------------------------------------
    #
        # self.button_start = QPushButton(
        #     "▶   ROZPOCZNIJ ANALIZĘ"
        # )
        #
        # self.button_start.setObjectName("startButton")
        # self.button_start.setMinimumHeight(50)
        #
        # self.button_start.clicked.connect(
        #     self.uruchom_analyse
        # )

        # left_layout.addWidget(self.button_start)
    #
    #     # ------------------------------------------------------
    #     # STATUS
    #     # ------------------------------------------------------
    #
        # self.status = QLabel(
        #     "●  Nie wybrano danych"
        # )
        #
        # self.status.setObjectName("status")

        # left_layout.addWidget(self.status)
    #
    #     # ------------------------------------------------------
    #     # PARAMETRY BUTTONÓW
    #     # ------------------------------------------------------
    #
    #     button_frame = QFrame()
    #     button_frame.setObjectName("buttonFrame")
    #
    #     button_layout = QHBoxLayout(button_frame)
    #     button_layout.setContentsMargins(0, 0, 0, 0)
    #     button_layout.setSpacing(10)
    #
    #     # ------------------------------------------------------
    #     # EXCEL OTWARCIE
    #     # ------------------------------------------------------
    #
    #     # self.button_open_excel = QPushButton(
    #     #     "OTWÓRZ WYGENEROWANY EXCEL"
    #     # )
    #     # self.button_open_excel.setEnabled(False)
    #     # self.button_open_excel.clicked.connect(
    #     #     self.otworz_excel
    #     # )
    #
        # left_layout.addWidget(self.button_open_excel)
    #
    #     self.button_dialog = QPushButton(
    #         "PRZEŁĄCZ PODGLĄD"
    #     )
    #     self.button_dialog.setEnabled(False)
    #     self.button_dialog.clicked.connect(
    #         self.otworz_dialog
    #     )
    #     left_layout.addWidget(self.button_dialog)
    # #
    #     left_layout.addStretch()
    #
    #     # -------------------------
    #     # DODANIE DO KONTENERA
    #     # -------------------------
    #
    #     button_layout.addWidget(self.button_open_excel)
    #     button_layout.addWidget(self.button_dialog)
    #     #button_layout.addStretch()
    #
    #     left_layout.addWidget(button_frame)
    #
    #     # ======================================================
    #     # PRAWY PANEL
    #     # ======================================================
    #
    #     right_panel = QFrame()
    #     right_panel.setObjectName("rightPanel")
    #
    #     right_layout = QVBoxLayout(right_panel)
    #     right_layout.setContentsMargins(20, 20, 20, 20)
    #     right_layout.setAlignment(Qt.AlignTop)
    #
    #     console_title = QLabel("WYBRANA WARSTWA")
    #     console_title.setObjectName("sectionTitle")
    #
    #     right_layout.addWidget(console_title)
    #
    #     # #self.konsola = QTextEdit()
    #     # self.konsola.setReadOnly(True)
    #     #
    #     # self.konsola.setPlaceholderText(
    #     #     "Komunikaty programu..."
    #     # )
    #
    #     # TUTAJ ZDJĘCIE I DANE ZE ZDJĘCIA DO EDYCJI
    #
    #     #right_layout.addWidget(self.konsola,1)
    #
    #     # ------------------------------------------------------
    #     # SPLITTER
    #     # ------------------------------------------------------
    #
    #     splitter.addWidget(left_panel)
    #     splitter.addWidget(right_panel)
    #
    #     splitter.setSizes([550, 450])
    #
    #     main_layout.addWidget(splitter,1)
    #
    #     self.stack.addWidget(page)

    def styluj_gui(self):

        self.setStyleSheet("""

            QWidget {
                background-color: #f5f7fa;
                color: #263238;
                font-family: "Segoe UI";
                font-size: 10pt;
            }
            
            QFrame#parametersFrame {
                background-color: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px;
            }


            QLabel#title {
                font-size: 22pt;
                font-weight: bold;
                color: #17365d;
            }

            QLabel#subtitle {
                font-size: 11pt;
                font-weight: bold;
                color: #607d8b;
                margin-bottom: 8px;
            }

            QLabel#sectionTitle {
                font-size: 12pt;
                font-weight: bold;
                color: #17365d;
            }

            QFrame#leftPanel,
            QFrame#rightPanel {
                background-color: white;
                border: 1px solid #dce3ea;
                border-radius: 10px;
            }

            QLineEdit {
                background-color: #f8fafc;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px;
            }

            QLineEdit:focus {
                border: 1px solid #1976d2;
                background-color: white;
            }

            QPushButton {
                background-color: #e8eef5;
                border: none;
                border-radius: 6px;
                padding: 9px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #d9e4ef;
            }

            QPushButton:pressed {
                background-color: #c7d7e6;
            }

            QPushButton#startButton {
                background-color: #2e7d32;
                color: white;
                font-size: 11pt;
                font-weight: bold;
                border-radius: 8px;
            }

            QPushButton#startButton:hover {
                background-color: #388e3c;
            }

            QPushButton#startButton:pressed {
                background-color: #1b5e20;
            }

            QPushButton#startButton:disabled {
                background-color: #a5b5a6;
            }

            QTextEdit {
                background-color: #101820;
                color: #d7e3ea;
                border: none;
                border-radius: 7px;
                padding: 10px;
                font-family: "Consolas";
                font-size: 9pt;
            }

            QLabel#status {
                color: #607d8b;
                font-weight: bold;
                padding-top: 5px;
            }

            QSplitter::handle {
                background-color: #dce3ea;
                width: 4px;
            }

            QSplitter::handle:hover {
                background-color: #90a4ae;
            }

        """)

    # ==========================================================
    # FOLDER
    # ==========================================================

    def otworz_excel(self):

        if not self.plik_wynikowy:
            return

        if not os.path.exists(self.plik_wynikowy):
            self.status.setText(
                "●  Błąd: Wygenerowany plik Excel nie istnieje"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )
            return

        QDesktopServices.openUrl(
            QUrl.fromLocalFile(self.plik_wynikowy)
        )

    # def otworz_dialog(self):
    #     if not self.plik_wynikowy:
    #         return
    #     if not os.path.exists(self.plik_wynikowy):
    #         self.status.setText(
    #             "●  Błąd: Wygenerowany plik Excel nie istnieje"
    #         )
    #         self.status.setStyleSheet(
    #             "color: #607d8b; font-weight: bold;"
    #         )
    #         return
    #     print("Tu będzie podgląd ROI")

    def otworz_dialog(self):
        if self.stack.currentIndex() == 0:
            self.stack.setCurrentIndex(1)
        else:
            self.stack.setCurrentIndex(0)


    def wybierz_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Wybierz folder z obrazami DICOM"
        )

        if folder:

            self.katalog_dicom = folder
            self.input_dicom.setText(folder)
            self.sprawdz_status()


    def wybierz_plik(self):

        plik, _ = QFileDialog.getSaveFileName(
            self,
            "Wybierz miejsce zapisu",
            "",
            "Plik Excel (*.xlsx);;Wszystkie pliki (*)"
        )

        if plik:

            if not plik.lower().endswith(".xlsx"):
                plik += ".xlsx"
            self.plik_wynikowy = plik
            self.input_excel.setText(plik)
            self.sprawdz_status()


    def sprawdz_status(self):

        if (
            self.katalog_dicom
            and self.plik_wynikowy
        ):
            self.status.setText(
                "●  Gotowy"
            )
            self.status.setStyleSheet(
                "color: #2e7d32; font-weight: bold;"
            )
        else:
            self.status.setText(
                "●  Nie wybrano danych"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )


    def uruchom_analyse(self):

        if not self.katalog_dicom:

            self.status.setText(
                "●  Błąd: Wybierz folder z obrazami DICOM"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )
            return

        if not self.plik_wynikowy:

            self.status.setText(
                "●  Błąd: Wybierz miejsce zapisu pliku Excel"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )
            return
        try:
            radius = float(
                self.input_radius.text()
            )
            radius = radius*10/6
            if radius <= 0:
                raise ValueError

        except ValueError:

            self.status.setText(
                "●  Błąd: Promień musi być liczbą dodatnią"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )
            return

        try:
            odciete = int(
                self.input_odciete.text()
            )
            if odciete <= 0:
                raise ValueError

        except ValueError:

            self.status.setText(
                "●  Błąd: Odcięcie brzegów musi być liczbą dodatnią"
            )
            self.status.setStyleSheet(
                "color: #607d8b; font-weight: bold;"
            )
            return


        self.button_start.setEnabled(False)
        self.status.setText(
            "●  Trwa analiza..."
        )
        self.status.setStyleSheet(
            "color: #ef6c00; font-weight: bold;"
        )
        self.konsola.append(
            "▶ Rozpoczynanie analizy...\n"
        )
        stary_stdout = sys.stdout
        sys.stdout = Konsola(self.konsola)
        try:

            start_programu(
                self.katalog_dicom,
                self.plik_wynikowy,
                radius, odciete
            )
            #print(lista_roi)

            self.status.setText(
                "●  Analiza zakończona"
            )

            self.status.setStyleSheet(
                "color: #2e7d32; font-weight: bold;"
            )

            self.konsola.append(
                "✓ Analiza zakończona."
            )
            self.button_open_excel.setEnabled(True)
            self.button_dialog.setEnabled(True)

        except Exception as e:

            self.status.setText(
                "●  Błąd"
            )

            self.status.setStyleSheet(
                "color: #c62828; font-weight: bold;"
            )

            self.konsola.append(
                f"✗ Błąd: {e}"
            )

            # QMessageBox.critical(
            #     self,
            #     "Błąd",
            #     f"Wystąpił błąd podczas analizy:\n\n{e}"
            # )

        finally:
            sys.stdout = stary_stdout
            self.button_start.setEnabled(True)
            self.button_start.setEnabled(True)

