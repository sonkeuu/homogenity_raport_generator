import sys
from PySide6.QtWidgets import QApplication

from gui import Aplikacja



app = QApplication(sys.argv)

window = Aplikacja()
window.show()

sys.exit(app.exec())
