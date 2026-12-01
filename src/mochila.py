"""Problema de la mochila 0/1.

Dados n objetos con peso p[i] y valor v[i] y una capacidad W, elegir un
subconjunto de objetos cuyo peso total no exceda W y cuyo valor sea máximo.

Recurrencia (objetos i..n-1 y capacidad c):

    K(i, c) = 0                                        si i = n o c = 0
    K(i, c) = K(i+1, c)                                si p[i] > c
    K(i, c) = max( K(i+1, c), v[i] + K(i+1, c - p[i]) )  en otro caso

Complejidades:
    ingenua      O(2^n) tiempo,      O(n) pila
    memoización  O(n·W) tiempo,      O(n·W) memoria (solo estados alcanzados)
    tabulación   O(n·W) tiempo,      O(n·W) memoria (todas las celdas)
"""

from resultado import Resultado


# ---------------------------------------------------------------------------
# 1) Recursión ingenua
# ---------------------------------------------------------------------------
def mochila_ingenua(pesos, valores, W):
    n = len(pesos)
    llamadas = 0

    def K(i, c):
        """Devuelve (mejor_valor, tupla_de_indices_elegidos)."""
        nonlocal llamadas
        llamadas += 1
        if i == n or c == 0:
            return 0, ()
        sin_i = K(i + 1, c)
        if pesos[i] > c:
            return sin_i
        val, sel = K(i + 1, c - pesos[i])
        con_i = (val + valores[i], (i,) + sel)
        return con_i if con_i[0] > sin_i[0] else sin_i

    valor, seleccion = K(0, W)
    return Resultado(valor, list(seleccion), llamadas, 0)


# ---------------------------------------------------------------------------
# 2) Memoización (top-down): misma recursión + diccionario
# ---------------------------------------------------------------------------
def mochila_memo(pesos, valores, W):
    n = len(pesos)
    memo = {}
    llamadas = 0

    def K(i, c):
        nonlocal llamadas
        llamadas += 1
        if i == n or c == 0:
            return 0
        clave = i * (W + 1) + c
        if clave in memo:
            return memo[clave]
        mejor = K(i + 1, c)
        if pesos[i] <= c:
            con_i = valores[i] + K(i + 1, c - pesos[i])
            if con_i > mejor:
                mejor = con_i
        memo[clave] = mejor
        return mejor

    valor = K(0, W)
    total_llamadas = llamadas  # no contamos las consultas de la reconstrucción

    # Reconstrucción: recorrer las decisiones usando los valores ya guardados.
    seleccion, c = [], W
    for i in range(n):
        if c == 0:
            break
        if pesos[i] <= c and K(i, c) != K(i + 1, c):
            seleccion.append(i)
            c -= pesos[i]
    return Resultado(valor, seleccion, total_llamadas, len(memo))


# ---------------------------------------------------------------------------
# 3) Tabulación (bottom-up)
# ---------------------------------------------------------------------------
def mochila_tabulacion(pesos, valores, W):
    n = len(pesos)
    # T[i][c] = mejor valor usando los objetos i..n-1 con capacidad c
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        p, v = pesos[i], valores[i]
        fila, sig = T[i], T[i + 1]
        for c in range(W + 1):
            mejor = sig[c]
            if p <= c and v + sig[c - p] > mejor:
                mejor = v + sig[c - p]
            fila[c] = mejor

    seleccion, c = [], W
    for i in range(n):
        if T[i][c] != T[i + 1][c]:
            seleccion.append(i)
            c -= pesos[i]
    return Resultado(T[0][W], seleccion, 0, (n + 1) * (W + 1))


# ---------------------------------------------------------------------------
# Referencias para verificar optimalidad
# ---------------------------------------------------------------------------
def mochila_fuerza_bruta(pesos, valores, W):
    """Prueba los 2^n subconjuntos. Solo para n pequeño (verificación)."""
    n = len(pesos)
    mejor, mejor_sel = 0, []
    for mascara in range(1 << n):
        p = v = 0
        for i in range(n):
            if mascara >> i & 1:
                p += pesos[i]
                v += valores[i]
        if p <= W and v > mejor:
            mejor = v
            mejor_sel = [i for i in range(n) if mascara >> i & 1]
    return Resultado(mejor, mejor_sel)


def mochila_voraz(pesos, valores, W):
    """Heurística voraz por razón valor/peso. NO garantiza el óptimo."""
    orden = sorted(range(len(pesos)), key=lambda i: valores[i] / pesos[i], reverse=True)
    c, total, sel = W, 0, []
    for i in orden:
        if pesos[i] <= c:
            c -= pesos[i]
            total += valores[i]
            sel.append(i)
    return Resultado(total, sorted(sel))


VERSIONES = {
    "Ingenua": mochila_ingenua,
    "Memoización": mochila_memo,
    "Tabulación": mochila_tabulacion,
}
