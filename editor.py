from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton
)

from canvas import Canvas
from interpreter import Interpreter


class Editor(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Lenguaje Visual")

        self.resize(1200, 800)

        # Widget principal
        central = QWidget()

        self.setCentralWidget(central)

        layout = QHBoxLayout()

        central.setLayout(layout)

        # Panel izquierdo
        panel = QVBoxLayout()

        self.btn_nube = QPushButton("Nueva Nube")
        self.btn_entrada = QPushButton("Entrada")
        self.btn_salida = QPushButton("Salida")

        self.btn_conectar = QPushButton(
            "Conectar"
        )

        self.btn_ejecutar = QPushButton(
            "Ejecutar"
        )

        panel.addWidget(self.btn_nube)
        panel.addWidget(self.btn_entrada)
        panel.addWidget(self.btn_salida)
        panel.addWidget(
            self.btn_conectar
        )
        panel.addWidget(
            self.btn_ejecutar
        )

        panel.addStretch()

        # Canvas
        self.canvas = Canvas()
        self.interpreter = Interpreter(
            self.canvas
        )

        layout.addLayout(panel)
        layout.addWidget(self.canvas)

        # Eventos
        self.btn_nube.clicked.connect(
            self.canvas.crear_nube
        )

        self.btn_entrada.clicked.connect(
            self.canvas.crear_entrada
        )

        self.btn_salida.clicked.connect(
            self.canvas.crear_salida
        )

        self.btn_conectar.clicked.connect(
            self.canvas.activar_conexion
        )

        self.btn_ejecutar.clicked.connect(
            self.interpreter.ejecutar
        )