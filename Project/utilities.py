import pydicom
from PySide6.QtWidgets import QWidget, QGridLayout, QFrame, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, QUrl, QSize
from PySide6.QtWidgets import QStyle
from PySide6.QtGui import QDesktopServices, QImage, QPixmap
from image import Image
import numpy as np

def show_dicom(self, path):
    ds = pydicom.dcmread(path)

    image = ds.pixel_array

    # normalizacja do 0–255
    image = image.astype(np.float32)
    image -= image.min()

    if image.max() > 0:
        image = image / image.max() * 255

    image = image.astype(np.uint8)

    height, width = image.shape

    qimage = QImage(
        image.data,
        width,
        height,
        width,
        QImage.Format_Grayscale8
    )

    pixmap = QPixmap.fromImage(qimage)

    self.image_display_layer.setPixmap(pixmap)