from zmienne import points

# klasa pojedynczego okregu ROI
class Roi:
    def __init__(self, number,location, points, diameter):
        self.number = number
        self.location = location
        self.x, self.y = points[location]
        self.minimum = None
        self.maximum = None
        self.mean = None
        self.move_x = 0
        self.move_y = 0
        self.diameter = diameter
        self.radius = self.diameter / 2
        self.diameter_reset = 5

    def update_measures(self,minimum,maximum,mean):
        self.minimum = minimum
        self.maximum = maximum
        self.mean = mean

    def analyse(self, image):
        import numpy as np

        y, x = np.ogrid[:image.shape[0], :image.shape[1]]

        mask = (
            (x - self.x) ** 2 +
            (y - self.y) ** 2
            <= self.radius ** 2
        )

        roi_data = image[mask]

        self.minimum = round(float(roi_data.min()), 3)
        self.maximum = round(float(roi_data.max()), 3)
        self.mean = round(float(roi_data.mean()), 3)

    def set_position(self, diameter):
        self.x += self.move_x
        self.y += self.move_y
        self.diameter = diameter

    def reset_position(self):
        self.x, self.y = points[self.location]

    def set_move(self, movex, movey):
        self.move_x = movex
        self.move_y = movey
