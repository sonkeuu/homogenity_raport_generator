import os
import pydicom
import numpy as np
from PySide6.QtWidgets import QWidget, QGridLayout, QFrame, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QUrl, QSize
from PySide6.QtWidgets import QStyle
from PySide6.QtGui import QDesktopServices, QImage, QPixmap


from roi import Roi

# klasa zdjęcia, gdzie na każdym jest po 5 ROI
class Image:
    def __init__(self, path, number, points, diameter_cm):
        self.rois_list = []

        self.path = path
        self.name = os.path.basename(path)
        self.number = number
        self.diameter_cm = diameter_cm
        self.radius_cm = self.diameter_cm / 2

        self.spacing_x = None
        self.spacing_y = None
        self.image = None

        self.im_mean = None
        self.im_max = None
        self.im_min = None

        self.load_image()

    def load_image(self):
        ds = pydicom.dcmread(self.path)

        image = ds.pixel_array.astype(np.float32)

        slope = float(ds.get("RescaleSlope", 1))
        intercept = float(ds.get("RescaleIntercept", 0))

        self.image = image * slope + intercept

        self.spacing_y = float(ds.PixelSpacing[0])
        self.spacing_x = float(ds.PixelSpacing[1])

    def create_roi(self, points):
        self.rois_list.clear()

        for number, location in enumerate(points, start=1):
            roi = Roi(
                number=number,
                location=location,
                points=points,
                diameter_cm=self.diameter_cm
            )

            self.rois_list.append(roi)

    def analyse_roi(self):
        for roi in self.rois_list:
            roi.analyse(self.image)

    def calculate(self):
        roi_data = [roi.mean for roi in self.rois_list]

        self.im_min = round(min(roi_data), 3)
        self.im_max = round(max(roi_data), 3)
        self.im_mean = round(sum(roi_data) / len(roi_data), 3)

    def get_pixmap(self, size=200):
        image = self.image

        image_min = image.min()
        image_max = image.max()

        if image_max > image_min:
            normalized = (
                    (image - image_min) /
                    (image_max - image_min) *
                    255
            ).astype(np.uint8)
        else:
            normalized = np.zeros_like(image, dtype=np.uint8)

        height, width = normalized.shape

        qimage = QImage(
            normalized.data,
            width,
            height,
            width,
            QImage.Format_Grayscale8
        )

        return QPixmap.fromImage(qimage.copy())

        # pixmap = QPixmap.fromImage(qimage.copy())

        # return pixmap.scaled(
        #     size,
        #     size,
        #     Qt.KeepAspectRatio,
        #     Qt.SmoothTransformation
        # )

    @property
    def uval(self):
        return round(
            (self.im_max - self.im_min) /
            (self.im_max + self.im_min) * 100,
            1
        )
