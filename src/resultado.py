"""Estructura común que devuelven todos los algoritmos de la práctica.

Cada versión (ingenua, memoización, tabulación) regresa un objeto
``Resultado`` para poder compararlas con las mismas métricas:

* ``valor``     -> el óptimo (valor de la mochila, número de monedas, longitud).
* ``solucion``  -> la solución reconstruida (objetos, monedas, cadena).
* ``llamadas``  -> número de llamadas recursivas (0 en tabulación).
* ``estados``   -> número de subproblemas guardados en memoria
                   (entradas del diccionario en memoización, celdas de la
                   tabla en tabulación, 0 en la versión ingenua).
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Resultado:
    valor: Any
    solucion: Any = None
    llamadas: int = 0
    estados: int = 0
    extra: dict = field(default_factory=dict)
