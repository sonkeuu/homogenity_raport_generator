import os
import pydicom
import numpy as np

from roi import Roi

# klasa zdjęcia, gdzie na każdym jest po 5 ROI
class Image:
    def __init__(self,path,number,points,radius):
        self.rois_list = []

        self.path = path
        self.name = os.path.basename(path)
        self.number = number
        self.radius = radius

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
                radius=self.radius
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

    @property
    def uval(self):
        return round(
            (self.im_max - self.im_min) /
            (self.im_max + self.im_min) * 100,
            1
        )




