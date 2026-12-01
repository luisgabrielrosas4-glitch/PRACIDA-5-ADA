# Resultados de los casos de prueba fijos

Generado por `experimentos.py`. `llamadas` = llamadas recursivas, `estados` = subproblemas guardados. `—` = no se ejecutó por ser inviable (tardaría minutos u horas).

## Mochila 0/1

| Caso | Tipo | Esperado | Versión | Óptimo | Solución | Llamadas | Estados | Tiempo (ms) |
|---|---|---|---|---|---|---|---|---|
| M1 clásico | CLÁSICO | 9 | Ingenua | 9 ✔ | [1, 2] | 22 | 0 | 0.002 |
| M1 clásico | CLÁSICO | 9 | Memoización | 9 ✔ | [1, 2] | 21 | 12 | 0.003 |
| M1 clásico | CLÁSICO | 9 | Tabulación | 9 ✔ | [1, 2] | 0 | 40 | 0.002 |
| M1 clásico | CLÁSICO | 9 | *Voraz* | 8 ✘ no óptimo | [0, 3] | – | – | – |
| M2 voraz falla | VORAZ | 220 | Ingenua | 220 ✔ | [1, 2] | 14 | 0 | 0.002 |
| M2 voraz falla | VORAZ | 220 | Memoización | 220 ✔ | [1, 2] | 14 | 7 | 0.003 |
| M2 voraz falla | VORAZ | 220 | Tabulación | 220 ✔ | [1, 2] | 0 | 204 | 0.007 |
| M2 voraz falla | VORAZ | 220 | *Voraz* | 160 ✘ no óptimo | [0, 1] | – | – | – |
| M3 voraz falla 2 | VORAZ | 12 | Ingenua | 12 ✔ | [1, 2] | 11 | 0 | 0.001 |
| M3 voraz falla 2 | VORAZ | 12 | Memoización | 12 ✔ | [1, 2] | 11 | 6 | 0.002 |
| M3 voraz falla 2 | VORAZ | 12 | Tabulación | 12 ✔ | [1, 2] | 0 | 32 | 0.002 |
| M3 voraz falla 2 | VORAZ | 12 | *Voraz* | 10 ✘ no óptimo | [0] | – | – | – |
| M4 capacidad 0 | BORDE | 0 | Ingenua | 0 ✔ | [] | 1 | 0 | 0.000 |
| M4 capacidad 0 | BORDE | 0 | Memoización | 0 ✔ | [] | 1 | 0 | 0.001 |
| M4 capacidad 0 | BORDE | 0 | Tabulación | 0 ✔ | [] | 0 | 3 | 0.001 |
| M4 capacidad 0 | BORDE | 0 | *Voraz* | 0 ✔ | [] | – | – | – |
| M5 sin objetos | BORDE | 0 | Ingenua | 0 ✔ | [] | 1 | 0 | 0.000 |
| M5 sin objetos | BORDE | 0 | Memoización | 0 ✔ | [] | 1 | 0 | 0.000 |
| M5 sin objetos | BORDE | 0 | Tabulación | 0 ✔ | [] | 0 | 11 | 0.000 |
| M5 sin objetos | BORDE | 0 | *Voraz* | 0 ✔ | [] | – | – | – |
| M6 nada cabe | BORDE | 0 | Ingenua | 0 ✔ | [] | 4 | 0 | 0.001 |
| M6 nada cabe | BORDE | 0 | Memoización | 0 ✔ | [] | 4 | 3 | 0.001 |
| M6 nada cabe | BORDE | 0 | Tabulación | 0 ✔ | [] | 0 | 44 | 0.002 |
| M6 nada cabe | BORDE | 0 | *Voraz* | 0 ✔ | [] | – | – | – |
| M7 todo cabe | BORDE | 60 | Ingenua | 60 ✔ | [0, 1, 2] | 15 | 0 | 0.002 |
| M7 todo cabe | BORDE | 60 | Memoización | 60 ✔ | [0, 1, 2] | 15 | 7 | 0.002 |
| M7 todo cabe | BORDE | 60 | Tabulación | 60 ✔ | [0, 1, 2] | 0 | 404 | 0.016 |
| M7 todo cabe | BORDE | 60 | *Voraz* | 60 ✔ | [0, 1, 2] | – | – | – |
| M8 pesos iguales | CLÁSICO | 40 | Ingenua | 40 ✔ | [5, 6, 7, 8, 9] | 1,275 | 0 | 0.112 |
| M8 pesos iguales | CLÁSICO | 40 | Memoización | 40 ✔ | [5, 6, 7, 8, 9] | 81 | 40 | 0.011 |
| M8 pesos iguales | CLÁSICO | 40 | Tabulación | 40 ✔ | [5, 6, 7, 8, 9] | 0 | 286 | 0.013 |
| M8 pesos iguales | CLÁSICO | 40 | *Voraz* | 40 ✔ | [5, 6, 7, 8, 9] | – | – | – |

## Cambio (mínimo de monedas)

| Caso | Tipo | Esperado | Versión | Óptimo | Solución | Llamadas | Estados | Tiempo (ms) |
|---|---|---|---|---|---|---|---|---|
| C1 monedas MX | CLÁSICO | 5 | Ingenua | — | — | — | — | — |
| C1 monedas MX | CLÁSICO | 5 | Memoización | 5 ✔ | [20, 20, 20, 2, 1] | 283 | 63 | 0.030 |
| C1 monedas MX | CLÁSICO | 5 | Tabulación | 5 ✔ | [20, 20, 20, 2, 1] | 0 | 64 | 0.015 |
| C1 monedas MX | CLÁSICO | 5 | *Voraz* | 5 ✔ | [20, 20, 20, 2, 1] | – | – | – |
| C2 monedas EUA | CLÁSICO | 6 | Ingenua | — | — | — | — | — |
| C2 monedas EUA | CLÁSICO | 6 | Memoización | 6 ✔ | [25, 25, 10, 1, 1, 1] | 216 | 63 | 0.025 |
| C2 monedas EUA | CLÁSICO | 6 | Tabulación | 6 ✔ | [25, 25, 10, 1, 1, 1] | 0 | 64 | 0.012 |
| C2 monedas EUA | CLÁSICO | 6 | *Voraz* | 6 ✔ | [25, 25, 10, 1, 1, 1] | – | – | – |
| C3 voraz falla | VORAZ | 2 | Ingenua | 2 ✔ | [3, 3] | 24 | 0 | 0.004 |
| C3 voraz falla | VORAZ | 2 | Memoización | 2 ✔ | [3, 3] | 14 | 6 | 0.003 |
| C3 voraz falla | VORAZ | 2 | Tabulación | 2 ✔ | [3, 3] | 0 | 7 | 0.002 |
| C3 voraz falla | VORAZ | 2 | *Voraz* | 3 ✘ no óptimo | [4, 1, 1] | – | – | – |
| C4 voraz falla 2 | VORAZ | 2 | Ingenua | 2 ✔ | [6, 5] | 73 | 0 | 0.010 |
| C4 voraz falla 2 | VORAZ | 2 | Memoización | 2 ✔ | [6, 5] | 28 | 11 | 0.004 |
| C4 voraz falla 2 | VORAZ | 2 | Tabulación | 2 ✔ | [6, 5] | 0 | 12 | 0.003 |
| C4 voraz falla 2 | VORAZ | 2 | *Voraz* | 3 ✘ no óptimo | [9, 1, 1] | – | – | – |
| C5 imposible | BORDE | imposible | Ingenua | imposible ✔ | sin solución | 4 | 0 | 0.001 |
| C5 imposible | BORDE | imposible | Memoización | imposible ✔ | sin solución | 4 | 4 | 0.001 |
| C5 imposible | BORDE | imposible | Tabulación | imposible ✔ | sin solución | 0 | 8 | 0.001 |
| C5 imposible | BORDE | imposible | *Voraz* | imposible ✔ | sin solución | – | – | – |
| C6 voraz falla 3 | VORAZ | 2 | Ingenua | 2 ✔ | [4, 4] | 4 | 0 | 0.001 |
| C6 voraz falla 3 | VORAZ | 2 | Memoización | 2 ✔ | [4, 4] | 4 | 3 | 0.001 |
| C6 voraz falla 3 | VORAZ | 2 | Tabulación | 2 ✔ | [4, 4] | 0 | 9 | 0.001 |
| C6 voraz falla 3 | VORAZ | 2 | *Voraz* | imposible ✘ no óptimo | sin solución | – | – | – |
| C7 monto 0 | BORDE | 0 | Ingenua | 0 ✔ | [] | 1 | 0 | 0.001 |
| C7 monto 0 | BORDE | 0 | Memoización | 0 ✔ | [] | 1 | 0 | 0.001 |
| C7 monto 0 | BORDE | 0 | Tabulación | 0 ✔ | [] | 0 | 1 | 0.001 |
| C7 monto 0 | BORDE | 0 | *Voraz* | 0 ✔ | [] | – | – | – |
| C8 imposible | BORDE | imposible | Ingenua | imposible ✔ | sin solución | 2 | 0 | 0.001 |
| C8 imposible | BORDE | imposible | Memoización | imposible ✔ | sin solución | 2 | 2 | 0.001 |
| C8 imposible | BORDE | imposible | Tabulación | imposible ✔ | sin solución | 0 | 4 | 0.001 |
| C8 imposible | BORDE | imposible | *Voraz* | imposible ✔ | sin solución | – | – | – |
| C9 una moneda | BORDE | 7 | Ingenua | — | — | — | — | — |
| C9 una moneda | BORDE | 7 | Memoización | 7 ✔ | [7, 7, 7, 7, 7, 7, 7] | 8 | 7 | 0.002 |
| C9 una moneda | BORDE | 7 | Tabulación | 7 ✔ | [7, 7, 7, 7, 7, 7, 7] | 0 | 50 | 0.004 |
| C9 una moneda | BORDE | 7 | *Voraz* | 7 ✔ | [7, 7, 7, 7, 7, 7, 7] | – | – | – |

## Subsecuencia común más larga (LCSq)

| Caso | Tipo | Esperado | Versión | Óptimo | Solución | Llamadas | Estados | Tiempo (ms) |
|---|---|---|---|---|---|---|---|---|
| Q1 clásico CLRS | CLÁSICO | 4 | Ingenua | 4 ✔ | `BDAB` | 309 | 0 | 0.024 |
| Q1 clásico CLRS | CLÁSICO | 4 | Memoización | 4 ✔ | `BDAB` | 54 | 31 | 0.007 |
| Q1 clásico CLRS | CLÁSICO | 4 | Tabulación | 4 ✔ | `BDAB` | 0 | 56 | 0.004 |
| Q2 clásico | CLÁSICO | 4 | Ingenua | 4 ✔ | `GTAB` | 1,079 | 0 | 0.083 |
| Q2 clásico | CLÁSICO | 4 | Memoización | 4 ✔ | `GTAB` | 68 | 36 | 0.009 |
| Q2 clásico | CLÁSICO | 4 | Tabulación | 4 ✔ | `GTAB` | 0 | 56 | 0.004 |
| Q3 ADN | CLÁSICO | 20 | Ingenua | — | — | — | — | — |
| Q3 ADN | CLÁSICO | 20 | Memoización | 20 ✔ | `GTCGTCGGAAGCCGGCCGAA` | 1,024 | 589 | 0.140 |
| Q3 ADN | CLÁSICO | 20 | Tabulación | 20 ✔ | `GTCGTCGGAAGCCGGCCGAA` | 0 | 870 | 0.045 |
| Q4 cadena vacía | BORDE | 0 | Ingenua | 0 ✔ | `""` | 1 | 0 | 0.000 |
| Q4 cadena vacía | BORDE | 0 | Memoización | 0 ✔ | `""` | 1 | 0 | 0.000 |
| Q4 cadena vacía | BORDE | 0 | Tabulación | 0 ✔ | `""` | 0 | 4 | 0.000 |
| Q5 sin comunes | ESTRÉS | 0 | Ingenua | 0 ✔ | `""` | 139 | 0 | 0.009 |
| Q5 sin comunes | ESTRÉS | 0 | Memoización | 0 ✔ | `""` | 33 | 16 | 0.005 |
| Q5 sin comunes | ESTRÉS | 0 | Tabulación | 0 ✔ | `""` | 0 | 25 | 0.002 |
| Q6 idénticas | BORDE | 8 | Ingenua | 8 ✔ | `PROGRAMA` | 9 | 0 | 0.001 |
| Q6 idénticas | BORDE | 8 | Memoización | 8 ✔ | `PROGRAMA` | 9 | 8 | 0.002 |
| Q6 idénticas | BORDE | 8 | Tabulación | 8 ✔ | `PROGRAMA` | 0 | 81 | 0.005 |
| Q7 inversas | BORDE | 1 | Ingenua | 1 ✔ | `F` | 535 | 0 | 0.037 |
| Q7 inversas | BORDE | 1 | Memoización | 1 ✔ | `F` | 57 | 31 | 0.007 |
| Q7 inversas | BORDE | 1 | Tabulación | 1 ✔ | `F` | 0 | 49 | 0.003 |

## Subcadena común más larga (LCS)

| Caso | Tipo | Esperado | Versión | Óptimo | Solución | Llamadas | Estados | Tiempo (ms) |
|---|---|---|---|---|---|---|---|---|
| S1 clásico | CLÁSICO | 4 | Ingenua | 4 ✔ | `BABC` | 948 | 0 | 0.087 |
| S1 clásico | CLÁSICO | 4 | Memoización | 4 ✔ | `BABC` | 83 | 33 | 0.012 |
| S1 clásico | CLÁSICO | 4 | Tabulación | 4 ✔ | `BABC` | 0 | 36 | 0.002 |
| S2 clásico | CLÁSICO | 5 | Ingenua | 5 ✔ | `Geeks` | 1,939,578 | 0 | 181.940 |
| S2 clásico | CLÁSICO | 5 | Memoización | 5 ✔ | `Geeks` | 317 | 141 | 0.046 |
| S2 clásico | CLÁSICO | 5 | Tabulación | 5 ✔ | `Geeks` | 0 | 140 | 0.006 |
| S3 subsec ≠ subcad | CLÁSICO | 1 | Ingenua | 1 ✔ | `F` | 53,596 | 0 | 4.997 |
| S3 subsec ≠ subcad | CLÁSICO | 1 | Memoización | 1 ✔ | `F` | 149 | 71 | 0.021 |
| S3 subsec ≠ subcad | CLÁSICO | 1 | Tabulación | 1 ✔ | `A` | 0 | 84 | 0.003 |
| S4 cadena vacía | BORDE | 0 | Ingenua | 0 ✔ | `""` | 1 | 0 | 0.000 |
| S4 cadena vacía | BORDE | 0 | Memoización | 0 ✔ | `""` | 1 | 0 | 0.001 |
| S4 cadena vacía | BORDE | 0 | Tabulación | 0 ✔ | `""` | 0 | 4 | 0.000 |
| S5 sin comunes | ESTRÉS | 0 | Ingenua | 0 ✔ | `""` | 139 | 0 | 0.013 |
| S5 sin comunes | ESTRÉS | 0 | Memoización | 0 ✔ | `""` | 33 | 16 | 0.005 |
| S5 sin comunes | ESTRÉS | 0 | Tabulación | 0 ✔ | `""` | 0 | 25 | 0.001 |
| S6 idénticas | BORDE | 8 | Ingenua | 8 ✔ | `PROGRAMA` | 93,557 | 0 | 8.779 |
| S6 idénticas | BORDE | 8 | Memoización | 8 ✔ | `PROGRAMA` | 233 | 96 | 0.038 |
| S6 idénticas | BORDE | 8 | Tabulación | 8 ✔ | `PROGRAMA` | 0 | 81 | 0.004 |
| S7 al final | CLÁSICO | 4 | Ingenua | 4 ✔ | `ABCD` | 7,837 | 0 | 0.716 |
| S7 al final | CLÁSICO | 4 | Memoización | 4 ✔ | `ABCD` | 133 | 58 | 0.019 |
| S7 al final | CLÁSICO | 4 | Tabulación | 4 ✔ | `ABCD` | 0 | 64 | 0.003 |
