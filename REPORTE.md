# Práctica 5 · Programación Dinámica — Reporte de resultados

**Materia:** Análisis y Diseño de Algoritmos  
**Alumno:**  
**Fecha de entrega:** 4 de diciembre de 2026

---

## 1. Objetivo

Resolver tres problemas clásicos de programación dinámica —**mochila 0/1**, **cambio de monedas** y
**subsecuencia / subcadena común más larga**— en tres versiones cada uno (**recursión ingenua**,
**memoización** y **tabulación**) y comparar experimentalmente su **eficiencia** (tiempo, llamadas
recursivas, memoria) y su **optimalidad** (que la respuesta sea realmente la mejor posible).

## 2. Entorno y metodología

| | |
|---|---|
| Lenguaje | Python 3.13 (sin bibliotecas externas para los algoritmos) |
| Máquina | Linux x86_64, 2 núcleos, 8 GB de RAM |
| Tiempo | mejor de hasta 5 repeticiones con `time.perf_counter` |
| Límite | la versión ingenua deja de probarse en cuanto una corrida supera **1.5 s** |

Se midieron tres métricas para cada corrida:

* **Tiempo** (segundos).
* **Llamadas recursivas**: no depende de la máquina, así que muestra el crecimiento “puro” del algoritmo.
* **Estados guardados**: entradas del diccionario (memoización) o celdas de la tabla (tabulación). Es la medida de memoria.

Todas las versiones **reconstruyen la solución** (qué objetos, qué monedas, qué cadena), no solo el valor óptimo.

### 2.1 Casos de prueba (definidos con apoyo de IA)

Los casos se diseñaron en cuatro categorías para cubrir tanto la eficiencia como la optimalidad:

| Tipo | Para qué sirve | Ejemplos |
|---|---|---|
| **CLÁSICO** | Respuesta conocida de libro | Mochila `p=[1,3,4,5], v=[1,4,5,7], W=7 → 9`; LCSq `ABCBDAB / BDCABA → 4` |
| **BORDE** | Entradas vacías o degeneradas | `W = 0`, lista vacía, monto 0, cambio imposible, cadenas idénticas |
| **VORAZ** | Casos donde la estrategia voraz **no** es óptima | Cambio `[1,3,4]`, monto 6: voraz 4+1+1, óptimo 3+3 |
| **ESTRÉS** | Peor caso de la recursión ingenua | `"AAAA…"` vs `"BBBB…"` (sin caracteres en común) |

Además, para **verificar optimalidad** se compararon las tres versiones contra una **búsqueda
exhaustiva (fuerza bruta)** en 300 entradas aleatorias pequeñas por problema
(`pruebas/test_correctitud.py`), y se valida que cada solución reconstruida sea legal (cabe en la
mochila, las monedas suman el monto, la cadena es subsecuencia/subcadena de ambas).

Para medir la **eficiencia** se hicieron barridos de tamaño con entradas aleatorias de semilla fija
(reproducibles): número de objetos `n`, capacidad `W`, monto `A` y longitud de cadena `n`.

---

## 3. Recurrencias y complejidad teórica

| Problema | Recurrencia | Ingenua | Memoización | Tabulación |
|---|---|---|---|---|
| **Mochila 0/1** | `K(i,c) = max(K(i+1,c), v[i] + K(i+1, c−p[i]))` | `O(2ⁿ)` | `O(n·W)` | `O(n·W)` |
| **Cambio** | `C(a) = 1 + min C(a−m)` para cada moneda `m ≤ a` | `O(kᴬ)` | `O(k·A)` | `O(k·A)` |
| **LCSq** | igual → `1+L(i+1,j+1)`; distinto → `max(L(i+1,j), L(i,j+1))` | `O(2ᵐ⁺ⁿ)` | `O(m·n)` | `O(m·n)` |
| **LCS (subcadena)** | `S(i,j,k)`: continuar la racha `k` o reiniciarla en `(i−1,j)` y `(i,j−1)` | `O(3ᵐ⁺ⁿ)` | `O(m·n·min(m,n))`* | `O(m·n)` |

\* En la subcadena, la recursión natural lleva la longitud de la racha `k` como tercer parámetro; al
memoizar esa misma recursión el estado es `(i, j, k)`. La tabulación evita ese parámetro porque
`T[i][j] = T[i−1][j−1] + 1` ya guarda la racha que termina en `(i, j)`.

Mochila y cambio son **pseudo-polinomiales**: `O(n·W)` y `O(k·A)` dependen del *valor numérico*
de `W` o `A`, no del tamaño en bits de la entrada (ver §4.2).

---

## 4. Resultados

La tabla completa con los 31 casos fijos (valor, solución, llamadas, estados y tiempo de cada versión,
más el algoritmo voraz) está en [`resultados/casos_fijos.md`](resultados/casos_fijos.md). Los datos
crudos de cada experimento están en `resultados/*.csv`.

### 4.1 Mochila 0/1 — crece el número de objetos

![Mochila: tiempo vs n](resultados/graficas/mochila_tiempo_n.png)

| n | Ingenua | Memoización | Tabulación |
|---|---|---|---|
| 24 | 1.83 s · 19 559 662 llamadas | 0.98 ms · 6 303 llamadas · 3 253 estados | 0.27 ms · 5 550 celdas |
| 800 | — (inviable) | 1.99 s · 3 703 065 estados | 0.40 s · 4 937 364 celdas |

* La ingenua multiplica sus llamadas por ≈ 4 cada vez que `n` crece en 2, es decir, crece como `2ⁿ`.
  Con `n = 24` ya hace **3 100 veces más llamadas** que la memoización.
* Memoización y tabulación crecen de forma polinomial. La memoización guarda **solo los estados
  alcanzables** (75 % de las celdas en `n = 800`), pero es **≈ 5 veces más lenta** por el costo de
  las llamadas a función y del diccionario.

### 4.2 Mochila 0/1 — crece la capacidad W (n = 16 fijo)

![Mochila: tiempo vs W](resultados/graficas/mochila_tiempo_W.png)

Los pesos y `W` se multiplicaron por 1, 10, 100 y 1000: el problema es **el mismo** (óptimo = 670),
solo cambian los números.

| W | Ingenua | Memoización | Tabulación |
|---|---|---|---|
| 296 | 7.1 ms · 75 723 llamadas | 0.62 ms · 2 312 estados | 0.36 ms · 5 049 celdas |
| 296 000 | 7.4 ms · 75 723 llamadas | 1.04 ms · 2 312 estados | **310 ms** · 5 032 017 celdas |

Este es el resultado más interesante de la práctica: **la tabulación llena las `n·W` celdas aunque
casi ninguna se use**, así que su tiempo crece casi mil veces (de 0.36 ms a 310 ms) junto con `W`. La memoización solo visita los
2 312 estados que realmente se alcanzan, y **hasta la versión ingenua resulta 42 veces más rápida que
la tabulación** para `W = 296 000`. Esto ilustra que `O(n·W)` es pseudo-polinomial.

### 4.3 Cambio — crece el monto (monedas [1, 5, 10, 25])

![Cambio: tiempo vs monto](resultados/graficas/cambio_tiempo.png)

| Monto | Ingenua | Memoización | Tabulación |
|---|---|---|---|
| 55 | 4.79 s · 33 852 641 llamadas | 0.019 ms · 184 llamadas | 0.011 ms |
| 100 000 | — | 80 ms · 100 000 estados | 25 ms · 100 001 celdas |

* La ingenua multiplica su trabajo por ≈ 4.6 cada 5 unidades de monto: con 55 centavos ya tarda casi
  5 segundos, mientras que las versiones dinámicas resuelven **100 000** en milisegundos.
* Aquí memoización y tabulación guardan prácticamente los mismos estados (todo monto `< A` es
  alcanzable con la moneda de 1), así que la tabulación gana (≈ 3×) por no tener costo de recursión.
* La memoización con monto 100 000 necesita ~100 000 llamadas anidadas; se tuvo que subir el límite
  de recursión de Python (`sys.setrecursionlimit`) y la pila del hilo. La tabulación no tiene ese problema.

### 4.4 Subsecuencia común más larga (LCSq)

![LCSq: tiempo vs n](resultados/graficas/lcsq_tiempo.png)

| n | Ingenua | Memoización | Tabulación |
|---|---|---|---|
| 18 (aleatorio) | 4.50 s · 53 590 337 llamadas | 0.054 ms · 405 llamadas | 0.022 ms |
| 13 (peor caso `A…` vs `B…`) | 1.71 s · 20 801 199 llamadas | 0.039 ms · 169 estados | 0.012 ms |
| 1000 (aleatorio) | — | 0.29 s · 720 538 estados | 0.061 s · 1 002 001 celdas |

* En el **peor caso** (sin caracteres en común) la ingenua siempre se ramifica en dos, y el número de
  llamadas coincide exactamente con `2·C(2n, n) − 1` (para `n = 13`: 20 801 199).
* Con cadenas aleatorias la curva de la ingenua es irregular (por ejemplo `n = 17` tarda menos que
  `n = 16`): cada tamaño usa cadenas distintas y, cuando hay más coincidencias, la recursión toma la
  rama diagonal sin bifurcarse. Aun así, la tendencia es exponencial.
* Para `n = 1000` la memoización guarda el 72 % de la tabla, pero es ≈ 5 veces más lenta que la tabulación.

### 4.5 Subcadena común más larga (LCS)

![LCS: tiempo vs n](resultados/graficas/lcs_tiempo.png)

| n | Ingenua | Memoización | Tabulación |
|---|---|---|---|
| 12 | 1.68 s · 17 065 238 llamadas | 0.056 ms · 373 llamadas | 0.0075 ms |
| 1000 | — | 0.94 s · 1 333 563 estados | **0.039 s** · 1 002 001 celdas |

La ingenua es la que explota más rápido de toda la práctica (se ramifica en **tres**): con solo 12
caracteres ya rebasa el límite. En `n = 1000` la memoización es **24 veces más lenta** que la
tabulación y además guarda **más** estados que celdas tiene la tabla, por el parámetro extra `k`.

El peor caso de la memoización son dos cadenas idénticas (`"AAA…A"`): cada `(i, j)` se visita con
muchas rachas `k` distintas y los estados guardados son exactamente `n(n+1)(2n+1)/6 ≈ n³/3`:

![LCS: estados en cadenas idénticas](resultados/graficas/lcs_identicas_estados.png)

| n (cadenas idénticas) | Memoización | Tabulación |
|---|---|---|
| 150 | 1.02 s · 1 136 275 estados | 0.95 ms · 22 801 celdas |

### 4.6 Llamadas recursivas: ingenua vs memoización

![Llamadas recursivas](resultados/graficas/llamadas_ingenua_vs_memo.png)

En los cuatro problemas la ingenua sigue una recta en escala logarítmica (**crecimiento
exponencial**), mientras que la memoización crece lentamente (**polinomial**). La distancia entre
ambas curvas son los subproblemas que la recursión ingenua recalcula una y otra vez.

---

## 5. Optimalidad

* **Casos fijos:** las tres versiones obtuvieron el óptimo esperado en los **31 casos** (90 corridas
  correctas; la versión ingenua no se corrió en 3 casos —C1, C2 y Q3— porque tardaría horas).
* **Fuerza bruta:** en 300 entradas aleatorias por problema, el valor de las tres versiones coincide
  con la búsqueda exhaustiva y todas las soluciones reconstruidas son válidas. Los barridos de
  eficiencia también verifican que, en cada tamaño, todas las versiones den el mismo óptimo.
* **Comparación con algoritmos voraces:** el voraz falla en 6 de los casos:

| Caso | Voraz | Óptimo (DP) |
|---|---|---|
| Mochila `W=50`, pesos 10/20/30, valores 60/100/120 | 160 (objetos 10+20) | **220** (20+30) |
| Mochila `W=7`, pesos 5/4/3, valores 10/7/5 | 10 | **12** |
| Mochila clásica `W=7` | 8 | **9** |
| Cambio `[1,3,4]`, monto 6 | 3 monedas (4+1+1) | **2** (3+3) |
| Cambio `[1,5,6,9]`, monto 11 | 3 monedas (9+1+1) | **2** (6+5) |
| Cambio `[4,5]`, monto 8 | **no encuentra solución** | **2** (4+4) |

  En los sistemas de monedas reales (México `[1,2,5,10,20]`, EUA `[1,5,10,25]`) el voraz sí acierta
  porque son sistemas *canónicos*, pero la programación dinámica es correcta con **cualquier** conjunto
  de denominaciones.

Las tres versiones de cada problema implementan **la misma recurrencia**, así que siempre dan el mismo
óptimo; lo que cambia es cuánto cuesta obtenerlo.

---

## 6. Conclusiones

1. **La recursión ingenua es correcta pero inviable.** En los cuatro problemas su tiempo crece de forma
   exponencial y no pasa de entradas diminutas: `n = 24` objetos, monto 55, cadenas de 18 (LCSq) o de
   12 (LCS) caracteres en ~1.5–5 s.
2. **Memoización y tabulación resuelven en milisegundos lo que la ingenua no puede**: mochilas de 800
   objetos, montos de 100 000 y cadenas de 1 000 caracteres.
3. **La tabulación fue la más rápida** en casi todos los experimentos (entre 3 y 24 veces más que la
   memoización), porque recorre la tabla con ciclos y no paga el costo de llamadas a función ni de un
   diccionario. Además no tiene problemas de profundidad de recursión.
4. **La memoización gana cuando pocos estados son alcanzables.** En la mochila con capacidad enorme
   (`W = 296 000`) solo visitó 2 312 estados contra 5 millones de celdas de la tabla y fue ~300 veces más
   rápida. Esto muestra que `O(n·W)` es pseudo-polinomial.
5. **El diseño del estado importa.** En la subcadena, memoizar la recursión con el parámetro `k` cuesta
   hasta `O(n³)` estados; reformular el subproblema (“sufijo común que termina en `(i, j)`”) baja la
   tabulación a `O(n²)`.
6. **Optimalidad:** las tres versiones siempre coinciden con la fuerza bruta, mientras que las
   estrategias voraces fallan en la mochila 0/1 y en sistemas de monedas no canónicos.

---

## 7. Cómo reproducir

```bash
python -m unittest discover -s pruebas -v   # correctitud y optimalidad (< 1 s)
python experimentos.py                        # casos fijos + barridos (~30 s)
python graficas.py                            # regenera resultados/graficas/*.png (requiere matplotlib)
```
