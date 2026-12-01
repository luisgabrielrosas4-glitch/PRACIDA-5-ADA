"""Problema del cambio (mínimo número de monedas).

Dado un conjunto de denominaciones (con cantidad ilimitada de cada una) y un
monto A, encontrar el menor número de monedas que suman exactamente A.
Si no es posible formar A se devuelve ``None``.

Recurrencia:

    C(0) = 0
    C(a) = 1 + min{ C(a - m) : m en monedas, m <= a }     (inf si no hay opción)

Complejidades (k = número de denominaciones):
    ingenua      O(k^(A/m_min)) tiempo (exponencial en el monto)
    memoización  O(k·A) tiempo,  O(A) memoria
    tabulación   O(k·A) tiempo,  O(A) memoria
"""

from resultado import Resultado

INF = float("inf")


def _normaliza(monedas):
    return sorted(set(m for m in monedas if m > 0))


# ---------------------------------------------------------------------------
# 1) Recursión ingenua
# ---------------------------------------------------------------------------
def cambio_ingenuo(monedas, A):
    monedas = _normaliza(monedas)
    llamadas = 0

    def C(a):
        """Devuelve (num_monedas, tupla_de_monedas)."""
        nonlocal llamadas
        llamadas += 1
        if a == 0:
            return 0, ()
        mejor = (INF, ())
        for m in monedas:
            if m > a:
                break
            cnt, usadas = C(a - m)
            if cnt + 1 < mejor[0]:
                mejor = (cnt + 1, (m,) + usadas)
        return mejor

    cnt, usadas = C(A)
    if cnt == INF:
        return Resultado(None, None, llamadas, 0)
    return Resultado(cnt, sorted(usadas, reverse=True), llamadas, 0)


# ---------------------------------------------------------------------------
# 2) Memoización
# ---------------------------------------------------------------------------
def cambio_memo(monedas, A):
    monedas = _normaliza(monedas)
    memo = {}          # a -> (num_monedas, moneda_elegida)
    llamadas = 0

    def C(a):
        nonlocal llamadas
        llamadas += 1
        if a == 0:
            return 0
        if a in memo:
            return memo[a][0]
        mejor, elegida = INF, None
        for m in monedas:
            if m > a:
                break
            r = C(a - m) + 1
            if r < mejor:
                mejor, elegida = r, m
        memo[a] = (mejor, elegida)
        return mejor

    cnt = C(A)
    if cnt == INF:
        return Resultado(None, None, llamadas, len(memo))
    usadas, a = [], A
    while a > 0:
        m = memo[a][1]
        usadas.append(m)
        a -= m
    return Resultado(cnt, sorted(usadas, reverse=True), llamadas, len(memo))


# ---------------------------------------------------------------------------
# 3) Tabulación
# ---------------------------------------------------------------------------
def cambio_tabulacion(monedas, A):
    monedas = _normaliza(monedas)
    T = [INF] * (A + 1)        # T[a] = mínimo de monedas para formar a
    elegida = [0] * (A + 1)
    T[0] = 0
    for a in range(1, A + 1):
        for m in monedas:
            if m > a:
                break
            if T[a - m] + 1 < T[a]:
                T[a] = T[a - m] + 1
                elegida[a] = m

    if T[A] == INF:
        return Resultado(None, None, 0, A + 1)
    usadas, a = [], A
    while a > 0:
        usadas.append(elegida[a])
        a -= elegida[a]
    return Resultado(T[A], sorted(usadas, reverse=True), 0, A + 1)


# ---------------------------------------------------------------------------
# Referencia: algoritmo voraz (la moneda más grande posible). NO siempre óptimo.
# ---------------------------------------------------------------------------
def cambio_voraz(monedas, A):
    usadas, a = [], A
    for m in sorted(set(monedas), reverse=True):
        while m <= a:
            usadas.append(m)
            a -= m
    if a != 0:
        return Resultado(None, None)
    return Resultado(len(usadas), usadas)


VERSIONES = {
    "Ingenua": cambio_ingenuo,
    "Memoización": cambio_memo,
    "Tabulación": cambio_tabulacion,
}
