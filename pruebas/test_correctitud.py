"""Pruebas de correctitud y optimalidad.

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s pruebas -v
    # o bien:  python -m pytest pruebas -v

Qué se verifica:
1. Las tres versiones dan el óptimo esperado en los casos fijos (casos.py).
2. La solución reconstruida es VÁLIDA (cabe en la mochila / suma el monto /
   es subsecuencia o subcadena de ambas cadenas) y su valor coincide.
3. En cientos de entradas aleatorias pequeñas, las tres versiones coinciden
   con una búsqueda exhaustiva (fuerza bruta) -> prueba de optimalidad.
"""

import os
import random
import sys
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "src"))
sys.path.insert(0, AQUI)

import cambio  # noqa: E402
import lcs  # noqa: E402
import mochila  # noqa: E402
from casos import CASOS_CAMBIO, CASOS_LCS, CASOS_LCSQ, CASOS_MOCHILA  # noqa: E402

sys.setrecursionlimit(100_000)


# ---------------------------------------------------------------------------
# Validadores de soluciones
# ---------------------------------------------------------------------------
def valida_mochila(pesos, valores, W, r):
    sel = r.solucion
    assert len(set(sel)) == len(sel), "objeto repetido"
    assert sum(pesos[i] for i in sel) <= W, "excede la capacidad"
    assert sum(valores[i] for i in sel) == r.valor, "valor no coincide"


def valida_cambio(monedas, A, r):
    if r.valor is None:
        return
    assert sum(r.solucion) == A, "las monedas no suman el monto"
    assert len(r.solucion) == r.valor, "número de monedas no coincide"
    assert all(m in monedas for m in r.solucion), "moneda inexistente"


def valida_lcsq(X, Y, r):
    assert len(r.solucion) == r.valor
    assert lcs.es_subsecuencia(r.solucion, X) and lcs.es_subsecuencia(r.solucion, Y)


def valida_lcs(X, Y, r):
    assert len(r.solucion) == r.valor
    assert r.solucion in X and r.solucion in Y


class TestMochila(unittest.TestCase):
    def test_casos_fijos(self):
        for nombre, p, v, W, esperado, _, _ in CASOS_MOCHILA:
            for version, f in mochila.VERSIONES.items():
                with self.subTest(caso=nombre, version=version):
                    r = f(p, v, W)
                    self.assertEqual(r.valor, esperado)
                    valida_mochila(p, v, W, r)

    def test_voraz_no_es_optimo(self):
        r = mochila.mochila_voraz([10, 20, 30], [60, 100, 120], 50)
        self.assertEqual(r.valor, 160)  # < 220, el óptimo

    def test_aleatorio_vs_fuerza_bruta(self):
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 12)
            p = [rng.randint(1, 20) for _ in range(n)]
            v = [rng.randint(1, 50) for _ in range(n)]
            W = rng.randint(0, 60)
            opt = mochila.mochila_fuerza_bruta(p, v, W).valor
            for version, f in mochila.VERSIONES.items():
                r = f(p, v, W)
                self.assertEqual(r.valor, opt, (version, p, v, W))
                valida_mochila(p, v, W, r)


class TestCambio(unittest.TestCase):
    def test_casos_fijos(self):
        for nombre, monedas, A, esperado, _, _ in CASOS_CAMBIO:
            for version, f in cambio.VERSIONES.items():
                if version == "Ingenua" and A > 30:
                    continue  # C1 y C2 (monto 63) son inviables con la ingenua
                with self.subTest(caso=nombre, version=version):
                    r = f(monedas, A)
                    self.assertEqual(r.valor, esperado)
                    valida_cambio(monedas, A, r)

    def test_voraz_no_es_optimo(self):
        self.assertEqual(cambio.cambio_voraz([1, 3, 4], 6).valor, 3)
        self.assertIsNone(cambio.cambio_voraz([4, 5], 8).valor)

    def test_aleatorio_entre_versiones(self):
        # La fuerza bruta del cambio es la propia recursión ingenua (explora
        # todas las combinaciones); aquí comprobamos que las 3 coinciden y que
        # la solución reconstruida es válida.
        rng = random.Random(2)
        for _ in range(300):
            monedas = rng.sample(range(1, 15), rng.randint(1, 4))
            A = rng.randint(0, 20)
            res = {v: f(monedas, A) for v, f in cambio.VERSIONES.items()}
            valores = {r.valor for r in res.values()}
            self.assertEqual(len(valores), 1, (monedas, A, res))
            for r in res.values():
                valida_cambio(monedas, A, r)


class TestLCSq(unittest.TestCase):
    def test_casos_fijos(self):
        for nombre, X, Y, esperado, _, _ in CASOS_LCSQ:
            for version, f in lcs.VERSIONES_LCSQ.items():
                if version == "Ingenua" and len(X) + len(Y) > 30:
                    continue  # Q3 tarda demasiado con la versión ingenua
                with self.subTest(caso=nombre, version=version):
                    r = f(X, Y)
                    self.assertEqual(r.valor, esperado)
                    valida_lcsq(X, Y, r)

    def test_aleatorio_vs_fuerza_bruta(self):
        rng = random.Random(3)
        for _ in range(300):
            X = "".join(rng.choice("ABC") for _ in range(rng.randint(0, 9)))
            Y = "".join(rng.choice("ABC") for _ in range(rng.randint(0, 9)))
            opt = lcs.lcsq_fuerza_bruta(X, Y).valor
            for version, f in lcs.VERSIONES_LCSQ.items():
                r = f(X, Y)
                self.assertEqual(r.valor, opt, (version, X, Y))
                valida_lcsq(X, Y, r)


class TestLCS(unittest.TestCase):
    def test_casos_fijos(self):
        for nombre, X, Y, esperado, _, _ in CASOS_LCS:
            for version, f in lcs.VERSIONES_LCS.items():
                if version == "Ingenua" and len(X) + len(Y) > 22:
                    continue  # S2 tarda demasiado con la versión ingenua
                with self.subTest(caso=nombre, version=version):
                    r = f(X, Y)
                    self.assertEqual(r.valor, esperado)
                    valida_lcs(X, Y, r)

    def test_aleatorio_vs_fuerza_bruta(self):
        rng = random.Random(4)
        for _ in range(300):
            X = "".join(rng.choice("AB") for _ in range(rng.randint(0, 7)))
            Y = "".join(rng.choice("AB") for _ in range(rng.randint(0, 7)))
            opt = lcs.lcs_fuerza_bruta(X, Y).valor
            for version, f in lcs.VERSIONES_LCS.items():
                r = f(X, Y)
                self.assertEqual(r.valor, opt, (version, X, Y))
                valida_lcs(X, Y, r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
