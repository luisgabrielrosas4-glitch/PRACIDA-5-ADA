"""Genera las gráficas del reporte a partir de los CSV de resultados/.

    python graficas.py
"""

import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(RAIZ, "resultados")
SALIDA = os.path.join(RES, "graficas")

# Colores fijos por versión (siempre el mismo color para la misma versión) y
# un marcador distinto para no depender solo del color.
ESTILO = {
    "Ingenua":     dict(color="#257de0", marker="o"),
    "Memoización": dict(color="#f47230", marker="s"),
    "Tabulación":  dict(color="#00b894", marker="^"),
}
TEXTO, TEXTO_2, REJILLA = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": "#bdbdbd", "axes.labelcolor": TEXTO_2,
    "xtick.color": TEXTO_2, "ytick.color": TEXTO_2, "axes.titlecolor": TEXTO,
    "axes.titleweight": "bold", "axes.titlesize": 11, "axes.spines.top": False,
    "axes.spines.right": False, "legend.frameon": False, "figure.dpi": 110,
})


def leer(nombre):
    with open(os.path.join(RES, f"{nombre}.csv"), encoding="utf-8") as fh:
        filas = list(csv.DictReader(fh))
    datos = {}
    for f in filas:
        d = datos.setdefault(f["version"], {"x": [], "tiempo": [], "llamadas": [], "estados": [], "W": []})
        d["x"].append(float(f["tamano"]))
        d["tiempo"].append(max(float(f["tiempo_s"]), 1e-7))
        d["llamadas"].append(int(f["llamadas"]))
        d["estados"].append(int(f["estados"]))
        if f.get("W"):
            d["W"].append(int(f["W"]))
    return datos


def linea(ax, datos, version, x, y, etiqueta=True):
    est = ESTILO[version]
    ax.plot(x, y, color=est["color"], marker=est["marker"], markersize=5.5,
            linewidth=2, label=version, markeredgecolor="white", markeredgewidth=0.8)
    if etiqueta:  # etiqueta directa al final de la línea
        ax.annotate(version, (x[-1], y[-1]), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=9, color=TEXTO)


def estilo_ejes(ax, titulo, xl, yl, logx=False, logy=True):
    ax.set_title(titulo, loc="left")
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    if logx:
        ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")
    ax.grid(True, which="major", color=REJILLA, linewidth=0.8)
    ax.set_axisbelow(True)


def guardar(fig, nombre):
    os.makedirs(SALIDA, exist_ok=True)
    fig.tight_layout()
    fig.savefig(os.path.join(SALIDA, nombre), bbox_inches="tight")
    plt.close(fig)
    print("  ->", os.path.join("resultados", "graficas", nombre))


def grafica_tiempo(nombre_csv, archivo, titulo, xl, logx=False, eje_x="x", nota=None):
    datos = leer(nombre_csv)
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    for version in ESTILO:
        if version in datos:
            d = datos[version]
            linea(ax, datos, version, d[eje_x], d["tiempo"])
    estilo_ejes(ax, titulo, xl, "tiempo (s, escala log)", logx=logx)
    ax.legend(loc="upper left")
    ax.margins(x=0.12)
    if nota:
        fig.text(0.01, -0.02, nota, fontsize=8.5, color=TEXTO_2)
    guardar(fig, archivo)


def grafica_llamadas():
    """Llamadas recursivas: ingenua vs memoización, una gráfica por problema."""
    paneles = [("mochila_n", "Mochila", "n (objetos)"),
               ("cambio", "Cambio", "monto"),
               ("lcsq", "LCSq", "n (longitud)"),
               ("lcs", "LCS", "n (longitud)")]
    fig, ejes = plt.subplots(2, 2, figsize=(9, 6.4))
    for ax, (csvn, titulo, xl) in zip(ejes.flat, paneles):
        datos = leer(csvn)
        tope = max(datos["Ingenua"]["x"])
        for version in ("Ingenua", "Memoización"):
            d = datos[version]
            pares = [(x, y) for x, y in zip(d["x"], d["llamadas"]) if x <= tope]
            linea(ax, datos, version, [p[0] for p in pares], [p[1] for p in pares])
        estilo_ejes(ax, titulo, xl, "llamadas (log)")
        ax.margins(x=0.25)
        ax.set_xlim(left=0)
    ejes[0][0].legend(loc="upper left")
    fig.suptitle("Llamadas recursivas: la memoización elimina los subproblemas repetidos",
                 x=0.01, ha="left", fontweight="bold", color=TEXTO)
    guardar(fig, "llamadas_ingenua_vs_memo.png")


def grafica_estados_lcs():
    datos = leer("lcs_identicas")
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    for version in ("Memoización", "Tabulación"):
        d = datos[version]
        linea(ax, datos, version, d["x"], d["estados"])
    estilo_ejes(ax, "LCS con cadenas idénticas ('A'·n): estados guardados",
                "n (longitud)", "estados (log)", logx=True)
    ax.legend(loc="upper left")
    ax.margins(x=0.15)
    guardar(fig, "lcs_identicas_estados.png")


def main():
    grafica_tiempo("mochila_n", "mochila_tiempo_n.png", "Mochila 0/1: tiempo vs número de objetos",
                   "n (objetos), W = mitad del peso total", logx=True)
    grafica_tiempo("mochila_W", "mochila_tiempo_W.png",
                   "Mochila 0/1 con n = 16: tiempo vs capacidad W", "W (capacidad, escala log)",
                   logx=True, eje_x="W",
                   nota="Los pesos y W se multiplican por 1, 10, 100 y 1000: el óptimo (670) no cambia.")
    grafica_tiempo("cambio", "cambio_tiempo.png", "Cambio con monedas [1, 5, 10, 25]: tiempo vs monto",
                   "monto (escala log)", logx=True)
    grafica_tiempo("lcsq", "lcsq_tiempo.png", "Subsecuencia común más larga: tiempo vs longitud",
                   "n = |X| = |Y| (cadenas ACGT aleatorias, escala log)", logx=True)
    grafica_tiempo("lcs", "lcs_tiempo.png", "Subcadena común más larga: tiempo vs longitud",
                   "n = |X| = |Y| (cadenas ACGT aleatorias, escala log)", logx=True)
    grafica_llamadas()
    grafica_estados_lcs()


if __name__ == "__main__":
    main()
