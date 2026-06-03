# main.py
from PySide6.QtWidgets import QApplication
from editor import Editor

import sys

app = QApplication(sys.argv)

window = Editor()
window.show()

app.exec()