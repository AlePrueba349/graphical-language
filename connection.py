from PySide6.QtWidgets import QGraphicsLineItem
from PySide6.QtGui import QPen
from PySide6.QtCore import Qt


class Connection(QGraphicsLineItem):

    def __init__(self, x1, y1, x2, y2):

        super().__init__(x1, y1, x2, y2)

        self.setPen(
            QPen(
                Qt.GlobalColor.black,
                2
            )
        )