from PySide6.QtWidgets import (
    QGraphicsRectItem,
    QGraphicsTextItem
)
from PySide6.QtGui import QPen, QPainter
from PySide6.QtCore import Qt, QObject, QEvent
import re


from PySide6.QtWidgets import (
    QGraphicsRectItem,
    QGraphicsTextItem
)
from PySide6.QtGui import QPen, QPainter
from PySide6.QtCore import Qt, QObject, QEvent
import re


class FunctionBox(QObject, QGraphicsRectItem):

    HEADER_HEIGHT = 40
    MIN_WIDTH = 300
    MIN_HEIGHT = 200
    RESIZE_HANDLE = 20

    def __init__(self, nombre="ejecutar_main"):
        # 2. Inicializa ambos padres correctamente en Python
        QObject.__init__(self)
        QGraphicsRectItem.__init__(self, 0, 0, 500, 350)

        self.nombre_editable = nombre
        self.resizing = False

        # Apariencia base

        self.setPen(QPen(Qt.GlobalColor.black, 2))

        # HEADER TEXTOS

        self.titulo = QGraphicsTextItem("MAIN", self)
        self.titulo.setPos(10, 5)

        self.nombre = QGraphicsTextItem(self)
        self.nombre.setPlainText(self.nombre_editable)
        self.nombre.setTextInteractionFlags(Qt.NoTextInteraction)
        
        self.nombre.installEventFilter(self)

        # Flags iniciales
        self.setFlag(QGraphicsRectItem.GraphicsItemFlag.ItemIsMovable)
        self.setFlag(QGraphicsRectItem.GraphicsItemFlag.ItemIsSelectable)

        # Centrar el nombre por primera vez
        self.centrar_nombre_header()

    # CENTRADO DEL NOMBRE

    def centrar_nombre_header(self):
        rect = self.rect()
        # Ancho disponible restando un margen para que no choque con el indicador "MAIN/FUNC"
        ancho_texto = self.nombre.boundingRect().width()
        alto_texto = self.nombre.boundingRect().height()
        
        # Cálculo de coordenadas para centrar horizontal y verticalmente en el Header
        x_centrado = (rect.width() - ancho_texto) / 2
        y_centrado = (self.HEADER_HEIGHT - alto_texto) / 2
        
        # Evitamos que se encime con el título de la izquierda si el nombre es muy largo
        if x_centrado < 70:
            x_centrado = 70

        self.nombre.setPos(x_centrado, y_centrado)

    # VALIDACIONES Y SYNC

    def validar_y_guardar_nombre(self):
        texto_ingresado = self.nombre.toPlainText().strip()

        # Si se dejó vacío, restauramos el nombre anterior
        if not texto_ingresado:
            self.nombre.setPlainText(self.nombre_editable)
            self.terminar_edicion()
            return

        # Reemplazar espacios por guiones bajos
        texto_procesado = texto_ingresado.replace(" ", "_")

        # Reglas de función real (Solo letras, números y guiones bajos. No puede empezar con número)
        # Y removemos cualquier símbolo no permitido
        texto_procesado = re.sub(re.compile(r'[^a-zA-Z0-9_]'), '', texto_procesado)
        
        # Si empieza con un número, agregamos un guion bajo
        if texto_procesado and texto_procesado[0].isdigit():
            texto_procesado = "_" + texto_procesado

        # Si tras la limpieza quedó vacío por culpa de puros símbolos inválidos, restauramos el anterior
        if not texto_procesado:
            self.nombre.setPlainText(self.nombre_editable)
        else:
            self.nombre_editable = texto_procesado
            self.nombre.setPlainText(texto_procesado)

        self.terminar_edicion()

    def terminar_edicion(self):
        self.nombre.setTextInteractionFlags(Qt.NoTextInteraction)
        # Quitar la selección del texto para que no quede la barra parpadeando
        cursor = self.nombre.textCursor()
        cursor.clearSelection()
        self.nombre.setTextCursor(cursor)
        self.centrar_nombre_header()

    # CAPTURA DE ENTER (Filtro de Eventos)

    def eventFilter(self, watched, event):
        if watched == self.nombre:
            # Si se presiona una tecla estando en modo edición
            if event.type() == QEvent.Type.KeyPress:
                if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                    # Interceptamos el Enter, validamos y evitamos el salto de línea
                    self.validar_y_guardar_nombre()
                    return True
            
            # Si el usuario hace click en otro lado directamente
            elif event.type() == QEvent.Type.FocusOut:
                self.validar_y_guardar_nombre()
                return True
                
        return super().eventFilter(watched, event)


    # RESIZE

    def resize_area(self, pos):
        rect = self.rect()
        return (
            pos.x() >= rect.width() - self.RESIZE_HANDLE and
            pos.y() >= rect.height() - self.RESIZE_HANDLE
        )

    def mousePressEvent(self, event):
        if self.resize_area(event.pos()):
            self.resizing = True
            event.accept()
            return

        self.resizing = False
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.resizing:
            w = max(self.MIN_WIDTH, event.pos().x())
            h = max(self.MIN_HEIGHT, event.pos().y())

            self.setRect(0, 0, w, h)
            self.centrar_nombre_header() # Re-centrar texto mientras se estira la caja
            return

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self.resizing = False
        super().mouseReleaseEvent(event)

    # EDICIÓN INLINE DEL NOMBRE

    def mouseDoubleClickEvent(self, event):
        view = self.scene().views()[0]
        item = self.scene().itemAt(event.scenePos(), view.transform())

        if item == self.nombre:
            self.nombre.setTextInteractionFlags(Qt.TextEditorInteraction)
            self.nombre.setFocus()
            return

        super().mouseDoubleClickEvent(event)


    # PINTADO VISUAL

    def paint(self, painter, option, widget):
        super().paint(painter, option, widget)
        rect = self.rect()

        # HEADER background
        painter.fillRect(
            0, 0, rect.width(), self.HEADER_HEIGHT,
            Qt.GlobalColor.lightGray
        )

        # separador HEADER / BODY
        painter.setPen(QPen(Qt.GlobalColor.darkGray, 1))
        painter.drawLine(
            0, self.HEADER_HEIGHT, rect.width(), self.HEADER_HEIGHT
        )

        # indicador resize esquina
        x = rect.width()
        y = rect.height()

        painter.drawLine(x - 15, y, x, y - 15)
        painter.drawLine(x - 10, y, x, y - 10)
        painter.drawLine(x - 5, y, x, y - 5)