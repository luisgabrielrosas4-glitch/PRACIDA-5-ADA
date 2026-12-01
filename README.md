# Práctica 5 · Programación Dinámica (ADA)

Mochila 0/1, cambio de monedas, subsecuencia común más larga (LCSq) y subcadena común más larga (LCS),
cada uno en tres versiones: **recursión ingenua**, **memoización** y **tabulación**.

📄 **Reporte de resultados:** [REPORTE.md](REPORTE.md)

## Estructura

```
src/
  mochila.py        mochila 0/1 (3 versiones + fuerza bruta + voraz)
  cambio.py         mínimo de monedas (3 versiones + voraz)
  lcs.py            LCSq y LCS (3 versiones cada una + fuerza bruta)
  resultado.py      estructura común: valor, solución, llamadas, estados
pruebas/
  casos.py          casos de prueba (clásicos, borde, voraz, estrés)
  test_correctitud.py  correctitud y optimalidad vs fuerza bruta
experimentos.py     mide tiempo, llamadas y estados; escribe resultados/*.csv
graficas.py         genera resultados/graficas/*.png
resultados/         CSV, tabla de casos fijos y gráficas
```

## Uso

Requiere Python 3.10+ (las gráficas usan `matplotlib`).

```bash
python -m unittest discover -s pruebas -v   # pruebas
python experimentos.py                        # experimentos (~30 s); --rapido para una versión corta
python graficas.py                            # gráficas
```

Ejemplo de uso directo:

```python
import sys; sys.path.insert(0, "src")
from mochila import mochila_tabulacion
from cambio import cambio_memo
from lcs import lcsq_tabulacion, lcs_tabulacion

mochila_tabulacion([10, 20, 30], [60, 100, 120], 50)  # valor=220, solucion=[1, 2]
cambio_memo([1, 3, 4], 6)                             # valor=2,   solucion=[3, 3]
lcsq_tabulacion("ABCBDAB", "BDCABA")                  # valor=4,   solucion='BDAB'
lcs_tabulacion("ABABC", "BABCA")                      # valor=4,   solucion='BABC'
```
