from PySide6.QtWidgets import (
    QGraphicsView,
    QGraphicsScene
)

from nodes import VariableNode
from input_node import InputNode
from output_node import OutputNode

from connection import Connection
from models import ProgramConnection
from function_box import FunctionBox


class Canvas(QGraphicsView):

    def __init__(self):
        super().__init__()

        self.scene = QGraphicsScene()

        self.setScene(self.scene)

        self.crear_main()

        self.conexiones = []

        self.grafo = []

        self.contador = 1

        self.modo_conexion = False

        self.nodo_origen = None


    def crear_main(self):

        self.main_box = FunctionBox(
            "ejecutar_main"
        )

        self.main_box.setPos(
            50,
            50
        )

        self.scene.addItem(
            self.main_box
        )

    def debug_grafo(self):

        print("\n--- GRAFO ---")

        for conexion in self.grafo:

            print(
                type(conexion.origen).__name__,
                "->",
                type(conexion.destino).__name__
            )

    def obtener_siguientes(self, nodo):

        resultado = []

        for conexion in self.grafo:

            if conexion.origen is nodo:

                resultado.append(
                    conexion.destino
                )

        return resultado

    def actualizar_conexiones(self):

        for linea in self.conexiones:

            if not hasattr(linea, "origen"):
                continue

            origen = linea.origen
            destino = linea.destino

            centro_origen = origen.mapToScene(
                origen.boundingRect().center()
            )

            centro_destino = destino.mapToScene(
                destino.boundingRect().center()
            )

            linea.setLine(
                centro_origen.x(),
                centro_origen.y(),
                centro_destino.x(),
                centro_destino.y()
            )

    def mousePressEvent(self, event):

        item = self.itemAt(
            event.position().toPoint()
        )

        if item is None:

            self.nodo_origen = None

            self.modo_conexion = False

            print(
                "Conexión cancelada"
            )

        super().mousePressEvent(event)

    def activar_conexion(self):

        self.modo_conexion = True

        self.nodo_origen = None

        print("Modo conexión")

    def procesar_click_nodo(self, nodo):

        if not self.modo_conexion:
            return

        if self.nodo_origen is None:

            self.nodo_origen = nodo

            print(
                "Nodo origen seleccionado"
            )

            return

        destino = nodo

        if not self.conexion_valida(
            self.nodo_origen,
            destino
        ):

            self.nodo_origen = None

            self.modo_conexion = False

            return

        self.crear_linea(
            self.nodo_origen,
            destino
        )

        self.nodo_origen = None

        self.modo_conexion = False

    def conexion_valida(
        self,
        origen,
        destino
    ):

        if origen is destino:

            print(
                "No puedes conectar un nodo consigo mismo"
            )

            return False

        if self.existe_conexion(
            origen,
            destino
        ):

            print(
                "La conexión ya existe"
            )

            return False

        return True

    def existe_conexion(
        self,
        origen,
        destino
    ):

        for conexion in self.grafo:

            if (
                conexion.origen is origen
                and
                conexion.destino is destino
            ):

                return True

        return False

    def crear_linea(
        self,
        origen,
        destino
    ):

        linea = Connection(
            0,
            0,
            0,
            0
        )

        linea.origen = origen

        linea.destino = destino

        self.conexiones.append(
            linea
        )

        conexion = ProgramConnection(
            origen,
            destino
        )

        self.grafo.append(
            conexion
        )

        self.scene.addItem(
            linea
        )

        self.actualizar_conexiones()

        self.debug_grafo()

    def crear_salida(self):

        nodo = OutputNode()

        nodo.canvas = self

        nodo.setPos(
            500,
            200
        )

        self.scene.addItem(
            nodo
        )

    def crear_entrada(self):

        nodo = InputNode()

        nodo.canvas = self

        nodo.setPos(
            300,
            200
        )

        self.scene.addItem(
            nodo
        )

    def crear_nube(self):

        nombre = f"v{self.contador}"

        nube = VariableNode(
            nombre
        )

        nube.canvas = self

        nube.setPos(
            100 + self.contador * 20,
            100 + self.contador * 20
        )

        self.scene.addItem(
            nube
        )

        self.contador += 1