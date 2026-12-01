"""Experimentos de eficiencia y optimalidad.

Uso (desde la raíz del repositorio):

    python experimentos.py            # corre todo (~5 min)
    python experimentos.py --rapido   # tamaños reducidos (~30 s)

Genera:
    resultados/casos_fijos.md        tabla de los casos de prueba (3 versiones + voraz)
    resultados/<experimento>.csv     tiempos, llamadas y estados por tamaño
    resultados/graficas/*.png        (con graficas.py)

Métricas:
    tiempo_s   mejor tiempo de varias repeticiones (perf_counter)
    llamadas   número de llamadas recursivas (independiente de la máquina)
    estados    subproblemas guardados (entradas del memo / celdas de la tabla)
"""

import csv
import os
import platform
import random
import sys
import threading
import time

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "src"))
sys.path.insert(0, os.path.join(RAIZ, "pruebas"))

import cambio  # noqa: E402
import lcs  # noqa: E402
import mochila  # noqa: E402
from casos import CASOS_CAMBIO, CASOS_LCS, CASOS_LCSQ, CASOS_MOCHILA  # noqa: E402

RESULTADOS = os.path.join(RAIZ, "resultados")
LIMITE_S = 1.5          # si la ingenua tarda más que esto, no se prueban tamaños mayores
RAPIDO = "--rapido" in sys.argv


# ---------------------------------------------------------------------------
# Utilidades de medición
# ---------------------------------------------------------------------------
def medir(f, *args, presupuesto=0.4, max_rep=5):
    """Ejecuta f(*args) y devuelve (resultado, mejor_tiempo).
    Repite mientras haya presupuesto para reducir el ruido."""
    t0 = time.perf_counter()
    r = f(*args)
    mejor = time.perf_counter() - t0
    total, rep = mejor, 1
    while rep < max_rep and total + mejor < presupuesto:
        t0 = time.perf_counter()
        f(*args)
        dt = time.perf_counter() - t0
        mejor = min(mejor, dt)
        total += dt
        rep += 1
    return r, mejor


def barrido(nombre, versiones, tamanos_por_version, generar, columnas_extra=()):
    """Corre cada versión sobre sus tamaños. La versión ingenua se detiene en
    cuanto supera LIMITE_S. Escribe un CSV y regresa las filas."""
    filas = []
    for version, f in versiones.items():
        for t in tamanos_por_version[version]:
            args, extra = generar(t)
            r, dt = medir(f, *args)
            fila = {"version": version, "tamano": t, "tiempo_s": f"{dt:.6g}",
                    "llamadas": r.llamadas, "estados": r.estados, "optimo": r.valor}
            fila.update(extra)
            filas.append(fila)
            print(f"  {nombre:<16} {version:<12} n={t:<8} {dt:10.5f}s  "
                  f"llamadas={r.llamadas:<12} estados={r.estados:<10} óptimo={r.valor}")
            if dt > LIMITE_S:
                print(f"  {nombre:<16} {version:<12} supera {LIMITE_S}s: se detiene aquí")
                break
    # Verificación de optimalidad: en cada tamaño todas las versiones que
    # corrieron deben dar el mismo óptimo.
    por_tamano = {}
    for fila in filas:
        por_tamano.setdefault(fila["tamano"], set()).add(fila["optimo"])
    inconsistentes = [t for t, s in por_tamano.items() if len(s) > 1]
    assert not inconsistentes, f"{nombre}: óptimos distintos en {inconsistentes}"

    os.makedirs(RESULTADOS, exist_ok=True)
    campos = ["version", "tamano", "tiempo_s", "llamadas", "estados", "optimo", *columnas_extra]
    with open(os.path.join(RESULTADOS, f"{nombre}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    return filas


def cadena_aleatoria(rng, n, alfabeto="ACGT"):
    return "".join(rng.choice(alfabeto) for _ in range(n))


# ---------------------------------------------------------------------------
# 1) Casos fijos: tabla comparativa
# ---------------------------------------------------------------------------
def tabla_casos_fijos():
    lineas = ["# Resultados de los casos de prueba fijos", "",
              "Generado por `experimentos.py`. `llamadas` = llamadas recursivas, "
              "`estados` = subproblemas guardados. `—` = no se ejecutó por ser inviable "
              "(tardaría minutos u horas).", ""]

    def fmt_val(v):
        return "imposible" if v is None else v

    def fmt_sol(s):
        if s is None:
            return "sin solución"
        if isinstance(s, str):
            return f"`{s}`" if s else "`\"\"`"
        return str(s)

    def bloque(titulo, casos, versiones, llamar, voraz=None, puede_ingenua=lambda c: True):
        lineas.extend([f"## {titulo}", "",
                       "| Caso | Tipo | Esperado | Versión | Óptimo | Solución | Llamadas | Estados | Tiempo (ms) |",
                       "|---|---|---|---|---|---|---|---|---|"])
        for caso in casos:
            nombre, tipo, esperado = caso[0], caso[-2], caso[-3]
            for version, f in versiones.items():
                if version == "Ingenua" and not puede_ingenua(caso):
                    lineas.append(f"| {nombre} | {tipo} | {fmt_val(esperado)} | {version} | — | — | — | — | — |")
                    continue
                r, dt = medir(llamar(f), *caso[1:-3])
                ok = "✔" if r.valor == esperado else "✘"
                lineas.append(f"| {nombre} | {tipo} | {fmt_val(esperado)} | {version} | {fmt_val(r.valor)} {ok} | "
                              f"{fmt_sol(r.solucion)} | {r.llamadas:,} | {r.estados:,} | {dt*1000:.3f} |")
            if voraz:
                r = voraz(*caso[1:-3])
                ok = "✔" if r.valor == esperado else "✘ no óptimo"
                lineas.append(f"| {nombre} | {tipo} | {fmt_val(esperado)} | *Voraz* | {fmt_val(r.valor)} {ok} | "
                              f"{fmt_sol(r.solucion)} | – | – | – |")
        lineas.append("")

    ident = lambda f: f  # noqa: E731
    bloque("Mochila 0/1", CASOS_MOCHILA, mochila.VERSIONES, ident, mochila.mochila_voraz)
    bloque("Cambio (mínimo de monedas)", CASOS_CAMBIO, cambio.VERSIONES, ident, cambio.cambio_voraz,
           puede_ingenua=lambda c: c[2] <= 30)
    bloque("Subsecuencia común más larga (LCSq)", CASOS_LCSQ, lcs.VERSIONES_LCSQ, ident,
           puede_ingenua=lambda c: len(c[1]) + len(c[2]) <= 30)
    bloque("Subcadena común más larga (LCS)", CASOS_LCS, lcs.VERSIONES_LCS, ident,
           puede_ingenua=lambda c: len(c[1]) + len(c[2]) <= 22)

    os.makedirs(RESULTADOS, exist_ok=True)
    with open(os.path.join(RESULTADOS, "casos_fijos.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas))
    print("  -> resultados/casos_fijos.md")


# ---------------------------------------------------------------------------
# 2) Experimentos de escalamiento
# ---------------------------------------------------------------------------
def exp_mochila_n():
    """Crece el número de objetos n; W = mitad del peso total."""
    def generar(n):
        rng = random.Random(1000 + n)
        p = [rng.randint(1, 30) for _ in range(n)]
        v = [rng.randint(1, 100) for _ in range(n)]
        W = sum(p) // 2
        return (p, v, W), {"W": W}

    pequenos = list(range(2, 31, 2))
    grandes = [50, 100, 200, 400, 800] if not RAPIDO else [50, 100]
    tam = {"Ingenua": pequenos, "Memoización": pequenos + grandes, "Tabulación": pequenos + grandes}
    return barrido("mochila_n", mochila.VERSIONES, tam, generar, ("W",))


def exp_mochila_W():
    """n = 16 fijo; los pesos y W se multiplican por un factor. El óptimo NO
    cambia, pero W sí: muestra que O(n·W) es pseudo-polinomial."""
    rng = random.Random(7)
    n = 16
    p0 = [rng.randint(1, 100) for _ in range(n)]
    v = [rng.randint(1, 100) for _ in range(n)]
    W0 = sum(p0) // 2

    def generar(f):
        return ([x * f for x in p0], v, W0 * f), {"W": W0 * f}

    factores = [1, 10, 100, 1000] if not RAPIDO else [1, 10, 100]
    tam = {k: factores for k in mochila.VERSIONES}
    return barrido("mochila_W", mochila.VERSIONES, tam, generar, ("W",))


def exp_cambio():
    """Monedas de EUA [1, 5, 10, 25]; crece el monto."""
    monedas = [1, 5, 10, 25]

    def generar(A):
        return (monedas, A), {}

    pequenos = list(range(5, 101, 5))
    grandes = [250, 500, 1000, 10_000, 100_000] if not RAPIDO else [250, 1000]
    tam = {"Ingenua": pequenos, "Memoización": pequenos + grandes, "Tabulación": pequenos + grandes}
    return barrido("cambio", cambio.VERSIONES, tam, generar)


def exp_lcsq():
    """Cadenas aleatorias de ADN (ACGT) de la misma longitud n."""
    def generar(n):
        rng = random.Random(2000 + n)
        return (cadena_aleatoria(rng, n), cadena_aleatoria(rng, n)), {}

    pequenos = list(range(1, 21))
    grandes = [25, 50, 100, 200, 400, 800, 1000] if not RAPIDO else [25, 50, 100, 200]
    tam = {"Ingenua": pequenos, "Memoización": pequenos + grandes, "Tabulación": pequenos + grandes}
    return barrido("lcsq", lcs.VERSIONES_LCSQ, tam, generar)


def exp_lcsq_peor():
    """Peor caso de la ingenua: sin caracteres en común ('A'*n vs 'B'*n)."""
    def generar(n):
        return ("A" * n, "B" * n), {}

    pequenos = list(range(1, 17))
    tam = {"Ingenua": pequenos, "Memoización": pequenos, "Tabulación": pequenos}
    return barrido("lcsq_peor", lcs.VERSIONES_LCSQ, tam, generar)


def exp_lcs():
    """Subcadena: cadenas aleatorias ACGT de longitud n."""
    def generar(n):
        rng = random.Random(3000 + n)
        return (cadena_aleatoria(rng, n), cadena_aleatoria(rng, n)), {}

    pequenos = list(range(1, 15))
    grandes = [25, 50, 100, 200, 400, 800, 1000] if not RAPIDO else [25, 50, 100, 200]
    tam = {"Ingenua": pequenos, "Memoización": pequenos + grandes, "Tabulación": pequenos + grandes}
    return barrido("lcs", lcs.VERSIONES_LCS, tam, generar)


def exp_lcs_identicas():
    """Subcadena con cadenas idénticas 'A'*n: peor caso de la memoización,
    porque el estado incluye la racha k -> O(n^3) estados."""
    def generar(n):
        return ("A" * n, "A" * n), {}

    tam_memo = [5, 10, 25, 50, 100, 150] if not RAPIDO else [5, 10, 25, 50]
    tam = {"Memoización": tam_memo, "Tabulación": tam_memo + ([200, 400, 800] if not RAPIDO else [])}
    versiones = {k: lcs.VERSIONES_LCS[k] for k in tam}
    return barrido("lcs_identicas", versiones, tam, generar)


def main():
    print(f"Python {platform.python_version()} · {platform.platform()} · {platform.processor() or platform.machine()}")
    print("\n[1] Casos fijos")
    tabla_casos_fijos()
    for titulo, exp in [("Mochila, n crece", exp_mochila_n),
                        ("Mochila, W crece", exp_mochila_W),
                        ("Cambio, monto crece", exp_cambio),
                        ("LCSq aleatoria", exp_lcsq),
                        ("LCSq peor caso", exp_lcsq_peor),
                        ("LCS aleatoria", exp_lcs),
                        ("LCS idénticas", exp_lcs_identicas)]:
        print(f"\n[*] {titulo}")
        exp()
    print("\nListo. Ahora ejecuta: python graficas.py")


if __name__ == "__main__":
    # La memoización de cambio con monto 100 000 hace ~100 000 llamadas
    # anidadas: se sube el límite de recursión y la pila del hilo.
    sys.setrecursionlimit(10**6)
    threading.stack_size(512 * 1024 * 1024)
    hilo = threading.Thread(target=main)
    hilo.start()
    hilo.join()
