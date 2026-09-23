from __future__ import annotations

from PySide6.QtCore import Slot
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QWidget, QStyle, QLabel, QVBoxLayout, QStackedWidget, QFrame, QSplitter, QHBoxLayout, \
    QPushButton, QLineEdit

from program_2 import start
from zmienne import images_list
from image_editor import ImageEditor


class RoiEditor(QWidget):
    def __init__(self,app,image):
        super().__init__()
        self.x_edit = None
        self.y_edit = None
        self.d_edit = None
        self.app = app
        self.image = image
        self.setWindowTitle("Edytor ROI")
        self.setWindowIcon(self.style().standardIcon(QStyle.SP_FileIcon))
        self.resize(950, 600)
        self.setMinimumSize(850, 550)

        self.roi_location = None
        self.roi_number = None
        self.roi_max = None
        self.roi_min = None
        self.roi_mean = None

        self.stack = QStackedWidget()
        main_layout = QVBoxLayout(self)
        self.layer_data_m = QLabel()
        self.layer_data_r = QLabel()
        self.roi_data_layer = QLabel()
        self.image_display_layer = QLabel()
        self.info_widget = QWidget()
        self.info = QHBoxLayout(self.info_widget)
        self.roi_location_display = QLabel()
        self.roi_number_display = QLabel()
        self.roi_min_display = QLabel()
        self.roi_max_display = QLabel()
        self.roi_mean_display = QLabel()
        self.edit_area = QWidget()
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.information = QLabel("UWAGA! Podstawowe położenie środka ROI to 3cm od krawędzi fantomu.")

        self.button_roi1 = QPushButton("ROI 1")
        self.button_roi2 = QPushButton("ROI 2")
        self.button_roi3 = QPushButton("ROI 3")
        self.button_roi4 = QPushButton("ROI 4")
        self.button_roi5 = QPushButton("ROI 5")
        self.button_update = QPushButton("Aktualizuj")

        self.zoom = 1.0
        self.selected_roi = None

        # print(self.app.images_list)
        self.create_editor()
        self.create_editor_style()
        self.create_buttons()

        main_layout.addWidget(self.stack)
        main_layout.addWidget(self.button_frame)

    def create_buttons(self):

        self.button_frame = QFrame()
        self.button_frame.setObjectName("buttonFrame")

        button_layout = QHBoxLayout(self.button_frame)
        button_layout.setContentsMargins(20, 5, 20, 10)
        button_layout.setSpacing(10)
        button_layout.setAlignment(Qt.AlignBottom)

        # ------------------------------------------------------
        # SINGLE ROIS DATA
        # ------------------------------------------------------

        # self.button_start = QPushButton("▶   ROZPOCZNIJ ANALIZĘ")
        # self.button_start.setObjectName("startButton")
        # self.button_start.setMinimumHeight(50)
        # self.button_start.clicked.connect(self.app.uruchom_analyse)
        #
        # self.status = QLabel("●  Nie wybrano danych")
        # self.status.setObjectName("status")

        # self.roi_number = QLabel()
        #
        # self.info.addWidget(self.roi_number)
        # self.info.addWidget(self.roi_max)
        # self.info.addWidget(self.roi_min)
        # self.info.addWidget(self.roi_mean)

        # ------------------------------------------------------
        # PRZYCISKI ZAMYKANIE
        # ------------------------------------------------------

        self.button_save = QPushButton("ZAPISZ")
        self.button_save.clicked.connect(self.app.save_editor)

        self.button_cancel = QPushButton("ZAMKNIJ")
        self.button_cancel.clicked.connect(self.app.close_editor)

        # ------------------------------------------------------
        # PARAMETRY BUTTONÓW
        # ------------------------------------------------------

        button2_frame = QFrame()
        button2_frame.setObjectName("buttonFrame")
        button2_layout = QHBoxLayout(button2_frame)
        button2_layout.setContentsMargins(0, 0, 0, 0)
        button2_layout.setSpacing(10)
        button2_frame.setFixedSize(250, 50)

        # -------------------------
        # DODANIE DO KONTENERA
        # -------------------------

        # button_layout.addWidget(self.info_widget)
        button2_layout.addWidget(self.button_save)
        button2_layout.addWidget(self.button_cancel)
        #button_layout.addStretch()

        # button_layout.addWidget(self.button_start)
        # button_layout.addWidget(self.status)

        button_layout.addWidget(button2_frame)
        # button_layout.addWidget(self.button_open_excel)
        # button_layout.addWidget(self.button_dialog)

    def create_editor(self):

        page = QWidget()
        main_layout = QVBoxLayout(page)
        main_layout.setContentsMargins(24, 20, 24, 16)
        main_layout.setSpacing(15)

        title = QLabel("EDYTOR ROI")
        title.setObjectName("title")

        layer = QFrame()
        main_layout.setAlignment(Qt.AlignTop)

        left_panel = QFrame()
        left_panel.setObjectName("leftPanel")

        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setSpacing(15)
        left_layout.setAlignment(Qt.AlignTop)

        section_title = QLabel("INFORMACJE O WARSTWIE")
        section_title.setObjectName("sectionTitle")

        section_title_roi = QLabel("INFORMACJE O ROI")
        section_title_roi.setObjectName("sectionTitleRoi")

        section_title_update = QLabel("AKTUALIZACJA POŁOŻENIA ROI")
        section_title_update.setObjectName("sectionTitle")

        right_panel = QFrame()
        right_panel.setObjectName("rightPanel")

        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setAlignment(Qt.AlignTop)

        text = self.app.show_image_data(self.image)
        self.layer_data_m.setText(text)

        text_roi = self.app.show_rois_data(self.image)
        self.layer_data_r.setText(text_roi + "\n")

        pixmap = self.app.show_dicom(self.image.path)
        self.image_display_layer.setPixmap(pixmap)

        # self.show_rois_info(self.image)
        self.info.setSpacing(1)

        # -------------------------
        # PARAMETRY FRAME EDYCJI
        # -------------------------
        parameters_frame = QFrame()
        parameters_frame.setObjectName("parametersFrame")

        parameters_layout = QHBoxLayout(parameters_frame)
        parameters_layout.setContentsMargins(0, 0, 0, 0)
        parameters_layout.setSpacing(10)

        # -------------------------
        # PRZESUNIECIE X
        # -------------------------

        x_layout = QVBoxLayout()
        label_x = QLabel(f"Przesunięcie prawo-lewo [px]")

        self.x_edit = QLineEdit()

        self.input_x = QLabel()
        self.input_x.setText("0")
        # self.input_x.setFixedWidth(100)

        x_layout.addWidget(label_x)
        x_layout.setContentsMargins(0, 0, 20, 0)
        x_layout.addWidget(self.input_x)
        x_layout.addWidget(self.x_edit)

        # -------------------------
        # PRZESUNIECIE Y
        # -------------------------

        y_layout = QVBoxLayout()
        label_y = QLabel(f"Przesunięcie góra-dół [px]")

        self.y_edit = QLineEdit()

        self.input_y = QLabel()
        self.input_y.setText("0")
        # self.input_y.setFixedWidth(100)

        y_layout.addWidget(label_y)
        y_layout.setContentsMargins(0, 0, 20, 0)
        y_layout.addWidget(self.input_y)
        y_layout.addWidget(self.y_edit)

        # -------------------------
        # RADIUS
        # -------------------------

        radius_layout = QVBoxLayout()
        label_radius = QLabel(f"Średnica [cm]")

        self.d_edit = QLineEdit()

        self.input_diameter = QLabel()
        self.input_diameter.setText(str(self.app.diameter))
        # self.input_radius.setFixedWidth(100)

        radius_layout.addWidget(label_radius)
        radius_layout.addWidget(self.input_diameter)
        radius_layout.addWidget(self.d_edit)

        # ------------------------------------------------------
        # SINGLE ROI INFORMATION TABLE
        # ------------------------------------------------------

        self.button_roi1.clicked.connect(lambda checked=False,: self.select_roi(1))
        self.button_roi2.clicked.connect(lambda checked=False,: self.select_roi(2))
        self.button_roi3.clicked.connect(lambda checked=False,: self.select_roi(3))
        self.button_roi4.clicked.connect(lambda checked=False,: self.select_roi(4))
        self.button_roi5.clicked.connect(lambda checked=False,: self.select_roi(5))

        self.button_update.clicked.connect(lambda checked=False,: self.update_roi(self.image,self.roi_number))
        self.button_update.setEnabled(False)

        # self.roi_number_display = QLabel()

        self.roi_number_display.setText(f"<b>ROI:</b>")
        self.roi_location_display.setText(f"<b>LOC:</b>")
        self.roi_min_display.setText(f"<b>MIN:</b>")
        self.roi_max_display.setText(f"<b>MAX:</b>")
        self.roi_mean_display.setText(f"<b>MEAN:</b>")

        self.info.addWidget(self.roi_number_display)
        self.info.addWidget(self.roi_location_display)
        self.info.addWidget(self.roi_max_display)
        self.info.addWidget(self.roi_min_display)
        self.info.addWidget(self.roi_mean_display)
        # self.image_display_layer2 = ImageEditor()
        # self.image_display_layer2.set_image(self.image.path)
        # self.image_display_layer2.set_image(pixmap)

        # ------------------------------------------------------
        # SPLITTER
        # ------------------------------------------------------

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([900, 100])

        # ------------------------------------------------------
        # ADDING WIDGETS TO PANELS
        # ------------------------------------------------------

        # right_layout.addWidget(self.layer_data_r)

        left_layout.addWidget(section_title_update)

        parameters_layout.addLayout(x_layout)
        parameters_layout.addLayout(y_layout)
        parameters_layout.addLayout(radius_layout)
        # parameters_layout.addStretch()

        left_layout.addWidget(self.info_widget)
        left_layout.addWidget(self.information)
        left_layout.addWidget(parameters_frame)
        left_layout.addWidget(self.button_update)


        right_layout.addWidget(section_title)
        right_layout.addWidget(self.layer_data_m)
        right_layout.addWidget(section_title_roi)

        right_layout.addWidget(self.button_roi1)
        right_layout.addWidget(self.button_roi2)
        right_layout.addWidget(self.button_roi3)
        right_layout.addWidget(self.button_roi4)
        right_layout.addWidget(self.button_roi5)

        # left_layout.addWidget(self.image_display_layer2)

        # left_layout.addStretch(stretch=1)
        # left_layout.addWidget(self.info_widget)

        main_layout.addWidget(title)
        main_layout.addWidget(splitter,1)

        self.stack.addWidget(page)


    def create_editor_style(self):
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
                   
                   QLabel#sectionTitleRoi {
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


    def show_rois_info(self,image):
        # print(image.rois_list[self.selected_roi-1].number)
        # print(image.rois_list[self.selected_roi-1].mean)

        self.roi_number_display.setText(f"<b>ROI:</b> {image.rois_list[self.selected_roi - 1].number}")
        self.roi_location_display.setText(f"<b>LOC:</b> {image.rois_list[self.selected_roi - 1].location}")
        self.roi_min_display.setText(f"<b>MIN:</b> {image.rois_list[self.selected_roi - 1].minimum}")
        self.roi_max_display.setText(f"<b>MAX:</b> {image.rois_list[self.selected_roi - 1].maximum}")
        self.roi_mean_display.setText(f"<b>MEAN:</b> {image.rois_list[self.selected_roi - 1].mean}")

        self.roi_location = image.rois_list[self.selected_roi - 1].location
        self.roi_number = image.rois_list[self.selected_roi - 1].number
        self.roi_min = image.rois_list[self.selected_roi - 1].minimum
        self.roi_max = image.rois_list[self.selected_roi - 1].maximum
        self.roi_mean = image.rois_list[self.selected_roi - 1].mean


    def show_image(self,image):
        pixmap = self.image.get_pixmap()
        size = int(500 * self.zoom)
        pixmap = pixmap.scaled(size,size,Qt.KeepAspectRatio,Qt.SmoothTransformation)

        self.image_display_layer.setPixmap(pixmap)

    def resetuj_roi(self):
        ...

    def anuluj(self):
        ...

    def zapisz(self):
        ...

    def select_roi(self, roi):
        self.selected_roi = roi
        # x = self.image.rois_list[self.selected_roi - 1].x
        # y = self.image.rois_list[self.selected_roi - 1].y
        x = self.image.rois_list[self.selected_roi - 1].move_x
        y = self.image.rois_list[self.selected_roi - 1].move_y
        d = float(self.image.rois_list[self.selected_roi - 1].diameter) * 3.2 / 10

        x_pocz = ...
        y_pocz = ...
        x_text = x/3.2
        y_text = y/3.2
        przesuniecie_x = ...
        przesuniecie_y = ...
        r_text = float(self.image.rois_list[self.selected_roi - 1].diameter) * 2

        self.input_x.setText(str(x) + " [px]    " + str(x_text) + " [cm]")
        self.input_y.setText(str(y) + "[px]    " + str(y_text) + " [cm]")
        self.input_diameter.setText(str(r_text) + " [px]    " + str(d) + " [cm]")

        self.button_update.setEnabled(True)
        # selected = self.image.rois_list[roi - 1]
        # self.roi_number_display.setText(f"ROI: {selected.number}")
        # self.x_edit = selected.points[0][0]
        # self.y_edit.setText(str(selected.points[0][1]))
        # self.r_edit.setText(str(selected.radius))

        self.show_rois_info(self.image)


    def update_roi(self,image,rois):
        if self.selected_roi is None:
            return

        roi = self.image.rois_list[self.selected_roi - 1]
        print(roi.number)
        roi.reset_position()
        if not self.x_edit.text():
            self.x_edit.setText("0")
        if not self.y_edit.text():
            self.y_edit.setText("0")
        if not self.d_edit.text():
            self.d_edit.setText(str(self.app.diameter))

        roi.set_move(float(self.x_edit.text()), float(self.y_edit.text()))
        # roi.move_x = int(self.x_edit.text())
        # roi.move_y = int(self.y_edit.text())
        print("x:" + str(roi.move_x) + "y:" + str(roi.move_y))
        diameter = float(self.d_edit.text()) * 10 / 3.2
        print(diameter)
        print(roi.move_x)
        print(roi.move_y)


        roi.set_position(diameter)
        # roi.x += x
        # roi.y += y
        # roi.radius = radius
        start(self.app.katalog_dicom, self.app.plik_wynikowy, self.app.diameter, self.app.odciete, images_list)

        self.select_roi(rois)

        print(roi.x)
        print(roi.y)
        print(roi.diameter)

        self.show_rois_info(self.image)





