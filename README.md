# Graphical Language

**Graphical Language** es un proyecto de un entorno de programación visual y uso de entorno gráfico.

Permite construir programas conectando nodos dentro de un canvas interactivo, con soporte para funciones, entradas, salidas y ejecución de lógica.

---

## Características actuales

- Editor visual basado en `QGraphicsView`
- Creación de nodos:
  - Variables (nubes)
  - Input
  - Output
- Sistema de conexiones entre nodos
- Función principal (`main`) como contenedor visual
- Movimiento libre de elementos en el canvas
- Redimensionamiento del contenedor principal
- Sistema base de ejecución (interpreter inicial)

---

## Concepto

El proyecto busca representar la programación como un grafo ejecutable:

- Los **nodos** representan instrucciones o datos
- Las **conexiones** representan flujo de ejecución o dependencia
- El **canvas** representa el programa completo
- Las **funciones** actúan como scopes ejecutables

---

## Ejecución

### Requisitos

- Python 3.10+
- PySide6

### Instalación

```bash
pip install PySide6