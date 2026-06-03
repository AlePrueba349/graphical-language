from input_node import InputNode
from nodes import VariableNode
from output_node import OutputNode
from PySide6.QtWidgets import QMessageBox

class Interpreter:

    def __init__(self, canvas):

        self.canvas = canvas

        self.variables = {}

    def ejecutar(self):

        salidas = self.buscar_salidas()

        print()

        print("=== EJECUCIÓN ===")

        for salida in salidas:

            QMessageBox.information(
                None,
                "Salida",
                salida.texto_salida
            )

        print("=== FIN ===")
    
    def buscar_entradas(self):

        entradas = []

        for item in self.canvas.scene.items():

            if isinstance(
                item,
                InputNode
            ):
                entradas.append(item)

        return entradas
    
    def obtener_siguiente(self, nodo):

        siguientes = self.canvas.obtener_siguientes(
            nodo
        )

        if not siguientes:
            return None

        return siguientes[0]
    
    def pedir_numero(self, nombre):

        texto = input(
            f"Ingrese {nombre}: "
        )

        return float(texto)
    
    def ejecutar_input(self, nodo):

        siguiente = self.obtener_siguiente(
            nodo
        )

        if siguiente is None:

            print(
                "Input sin conexión"
            )

            return

        if not isinstance(
            siguiente,
            VariableNode
        ):

            print(
                "Input debe conectar a Variable"
            )

            return

        nombre = siguiente.nombre

        valor = self.pedir_numero(
            nombre
        )

        self.variables[
            nombre
        ] = valor

        print(
            "Guardado:",
            nombre,
            "=",
            valor
        )

    def buscar_salidas(self):

        salidas = []

        for item in self.canvas.scene.items():

            if isinstance(
                item,
                OutputNode
            ):
                salidas.append(item)

        return salidas