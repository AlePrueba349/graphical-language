from PySide6.QtWidgets import (
    QGraphicsEllipseItem,
    QGraphicsTextItem,
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QMessageBox
)


class VariableNode(QGraphicsEllipseItem):

    def __init__(self, nombre):

        super().__init__(0, 0, 120, 70)

        self.nombre = nombre
        self.mensaje = ""
        self.canvas = None

        self.texto = QGraphicsTextItem("", self)
        self.actualizar_texto()

        self.texto.setPos(45, 20)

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

    def actualizar_texto(self):

        visible = self.nombre[:4]

        self.texto.setPlainText(visible)


    def nombre_existe(self, nombre):

        escena = self.scene()

        if escena is None:
            return False

        for item in escena.items():

            if not isinstance(item, VariableNode):
                continue

            if item is self:
                continue

            if item.nombre == nombre:
                return True

        return False

    def mouseDoubleClickEvent(self, event):

        dialog = VariableDialog(
            self.nombre,
            self.mensaje
        )

        if dialog.exec():

            nuevo_nombre = dialog.nombre.text().strip()

            if not nuevo_nombre:
                QMessageBox.warning(
                    None,
                    "Error",
                    "El nombre no puede estar vacío"
                )
                return

            if self.nombre_existe(nuevo_nombre):

                QMessageBox.warning(
                    None,
                    "Error",
                    f"Ya existe una nube llamada '{nuevo_nombre}'"
                )
                return

            self.nombre = nuevo_nombre

            self.mensaje = dialog.mensaje.toPlainText()

            self.actualizar_texto()

        super().mouseDoubleClickEvent(event)


class VariableDialog(QDialog):

    def __init__(self, nombre, mensaje):

        super().__init__()

        self.setWindowTitle("Editar Nube")

        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Nombre")
        )

        self.nombre = QLineEdit()

        self.nombre.setText(nombre)

        layout.addWidget(self.nombre)

        layout.addWidget(
            QLabel("Mensaje")
        )

        self.mensaje = QTextEdit()

        self.mensaje.setPlainText(mensaje)

        layout.addWidget(self.mensaje)

        guardar = QPushButton("Guardar")

        guardar.clicked.connect(
            self.accept
        )

        layout.addWidget(guardar)

        self.setLayout(layout)