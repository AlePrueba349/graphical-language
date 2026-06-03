from PySide6.QtWidgets import (
    QGraphicsEllipseItem,
    QGraphicsTextItem,
    QDialog,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton
)


class OutputNode(QGraphicsEllipseItem):

    def __init__(self):

        super().__init__(0, 0, 120, 80)

        self.texto_salida = ""

        self.canvas = None

        self.simbolo = QGraphicsTextItem(
            "(...)",
            self
        )

        self.simbolo.setPos(35, 10)

        self.descripcion = QGraphicsTextItem(
            "",
            self
        )

        self.descripcion.setPos(15, 40)

        self.setFlag(
            QGraphicsEllipseItem.GraphicsItemFlag.ItemIsMovable
        )

        self.setFlag(
            QGraphicsEllipseItem.GraphicsItemFlag.ItemIsSelectable
        )

    def mouseMoveEvent(self, event):

        super().mouseMoveEvent(event)

        if self.canvas:
            self.canvas.actualizar_conexiones()

    def mousePressEvent(self, event):
        event.accept()
        
        if self.canvas:
            self.canvas.procesar_click_nodo(self)

        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):

        dialog = OutputDialog(
            self.texto_salida
        )

        if dialog.exec():

            self.texto_salida = (
                dialog.texto.toPlainText()
            )

            self.actualizar()

        super().mouseDoubleClickEvent(event)

    def actualizar(self):

        visible = self.texto_salida[:12]

        self.descripcion.setPlainText(
            visible
        )


class OutputDialog(QDialog):

    def __init__(self, texto):

        super().__init__()

        self.setWindowTitle(
            "Salida"
        )

        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Texto")
        )

        self.texto = QTextEdit()

        self.texto.setPlainText(
            texto
        )

        layout.addWidget(
            self.texto
        )

        guardar = QPushButton(
            "Guardar"
        )

        guardar.clicked.connect(
            self.accept
        )

        layout.addWidget(
            guardar
        )

        self.setLayout(layout)