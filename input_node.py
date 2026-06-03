from PySide6.QtWidgets import (
    QGraphicsRectItem,
    QGraphicsTextItem,
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox
)


class InputNode(QGraphicsRectItem):

    def __init__(self):

        super().__init__(0, 0, 120, 60)

        self.variable = ""
        self.tipo = "Num"
        self.canvas = None

        self.texto = QGraphicsTextItem(
            "IN Num",
            self
        )

        self.texto.setPos(25, 20)

        self.setFlag(
            QGraphicsRectItem.GraphicsItemFlag.ItemIsMovable
        )

        self.setFlag(
            QGraphicsRectItem.GraphicsItemFlag.ItemIsSelectable
        )

    def mouseMoveEvent(self, event):

        super().mouseMoveEvent(event)

        if self.canvas:
            self.canvas.actualizar_conexiones()

    def mousePressEvent(self, event):
        self.setZValue(1)

        event.accept() 

        if self.canvas:
            self.canvas.procesar_click_nodo(self)

        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):

        dialog = InputDialog(
            self.variable,
            self.tipo
        )

        if dialog.exec():

            self.variable = dialog.variable.text()

            self.tipo = dialog.tipo.currentText()

            self.actualizar()

        super().mouseDoubleClickEvent(event)

    def actualizar(self):

        texto = f"IN {self.tipo}"

        self.texto.setPlainText(texto)


class InputDialog(QDialog):

    def __init__(self, variable, tipo):

        super().__init__()

        self.setWindowTitle(
            "Entrada"
        )

        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Variable")
        )

        self.variable = QLineEdit()

        self.variable.setText(variable)

        layout.addWidget(
            self.variable
        )

        layout.addWidget(
            QLabel("Tipo")
        )

        self.tipo = QComboBox()

        self.tipo.addItems([
            "Num",
            "String",
            "Bool"
        ])

        self.tipo.setCurrentText(tipo)

        layout.addWidget(
            self.tipo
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