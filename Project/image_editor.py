from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtCore import Qt, QPoint


class ImageEditor(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.image = QPixmap()

        self.zoom = 1.0
        self.offset = QPoint(0, 0)

        self.dragging = False
        self.last_mouse_position = QPoint()

        self.setMinimumSize(400, 400)
        self.setMouseTracking(True)

    def set_image(self, image):
        if isinstance(image, QPixmap):
            self.image = image
        else:
            self.image = QPixmap(image)

        self.zoom = 1.0
        self.offset = QPoint(0, 0)

        self.update()

    def paintEvent(self, event):
        if self.image.isNull():
            return

        painter = QPainter(self)

        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        painter.translate(self.offset)

        width = int(self.image.width() * self.zoom)
        height = int(self.image.height() * self.zoom)

        painter.drawPixmap(
            0,
            0,
            width,
            height,
            self.image
        )

    def wheelEvent(self, event):
        mouse_pos = event.position().toPoint()

        old_zoom = self.zoom

        if event.angleDelta().y() > 0:
            self.zoom *= 1.15
        else:
            self.zoom /= 1.15

        self.zoom = max(0.1, min(self.zoom, 10.0))

        scale = self.zoom / old_zoom

        self.offset = mouse_pos - (mouse_pos - self.offset) * scale

        self.update()

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.last_mouse_position = event.position().toPoint()

    def mouseMoveEvent(self, event):

        if self.dragging:

            current_position = event.position().toPoint()

            difference = (
                current_position
                - self.last_mouse_position
            )

            self.offset += difference

            self.last_mouse_position = current_position

            self.update()

    def mouseReleaseEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.dragging = False

    def zoom_in(self):
        self.zoom *= 1.2
        self.zoom = min(self.zoom, 10.0)
        self.update()

    def zoom_out(self):
        self.zoom *= 0.8
        self.zoom = max(self.zoom, 0.1)
        self.update()