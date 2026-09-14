import sys
from PySide6.QtWidgets import QApplication

from gui import Aplikacja
from roi_editor import RoiEditor

app = QApplication(sys.argv)

window = Aplikacja()
window.show()
#
# app = QApplication(sys.argv)
# window = RoiEditor()
# window.show()

sys.exit(app.exec())
