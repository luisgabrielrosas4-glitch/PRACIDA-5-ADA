"""Subsecuencia común más larga (LCSq) y subcadena común más larga (LCS).

* Subsecuencia: caracteres en el mismo orden pero NO necesariamente contiguos.
  "ABCBDAB" y "BDCABA" -> "BCBA" o "BDAB" (longitud 4).
* Subcadena: caracteres contiguos.
  "ABABC" y "BABCA" -> "BABC" (longitud 4).

Recurrencia LCSq (sufijos X[i:], Y[j:]):

    L(i, j) = 0                               si i = m o j = n
    L(i, j) = 1 + L(i+1, j+1)                 si X[i] = Y[j]
    L(i, j) = max( L(i+1, j), L(i, j+1) )     en otro caso

Recurrencia LCS (prefijos X[:i], Y[:j]; k = longitud de la racha actual):

    S(i, j, k) = k                                           si i = 0 o j = 0
    S(i, j, k) = max( k, S(i-1, j-1, k+1) si X[i-1] = Y[j-1],
                      S(i-1, j, 0), S(i, j-1, 0) )

    En tabulación basta con  T[i][j] = T[i-1][j-1] + 1  si coinciden, 0 si no,
    y la respuesta es el máximo de toda la tabla.

Complejidades (m = |X|, n = |Y|):
    LCSq ingenua      O(2^(m+n))        LCS ingenua      O(3^(m+n))
    LCSq memoización  O(m·n)            LCS memoización  O(m·n·min(m,n)) peor caso
    LCSq tabulación   O(m·n)            LCS tabulación   O(m·n)
"""

from resultado import Resultado


# ===========================================================================
#  SUBSECUENCIA COMÚN MÁS LARGA (LCSq)
# ===========================================================================
def lcsq_ingenua(X, Y):
    m, n = len(X), len(Y)
    llamadas = 0

    def L(i, j):
        """Devuelve la subsecuencia común más larga de X[i:] y Y[j:]."""
        nonlocal llamadas
        llamadas += 1
        if i == m or j == n:
            return ""
        if X[i] == Y[j]:
            return X[i] + L(i + 1, j + 1)
        a = L(i + 1, j)
        b = L(i, j + 1)
        return a if len(a) >= len(b) else b

    s = L(0, 0)
    return Resultado(len(s), s, llamadas, 0)


def lcsq_memo(X, Y):
    m, n = len(X), len(Y)
    memo = {}
    llamadas = 0

    def L(i, j):
        nonlocal llamadas
        llamadas += 1
        if i == m or j == n:
            return 0
        clave = i * (n + 1) + j
        if clave in memo:
            return memo[clave]
        if X[i] == Y[j]:
            r = 1 + L(i + 1, j + 1)
        else:
            a = L(i + 1, j)
            b = L(i, j + 1)
            r = a if a >= b else b
        memo[clave] = r
        return r

    longitud = L(0, 0)

    # Reconstrucción caminando por los valores memorizados
    def val(i, j):
        return 0 if i == m or j == n else memo.get(i * (n + 1) + j, 0)

    res, i, j = [], 0, 0
    while i < m and j < n:
        if X[i] == Y[j]:
            res.append(X[i])
            i += 1
            j += 1
        elif val(i + 1, j) >= val(i, j + 1):
            i += 1
        else:
            j += 1
    return Resultado(longitud, "".join(res), llamadas, len(memo))


def lcsq_tabulacion(X, Y):
    m, n = len(X), len(Y)
    # T[i][j] = LCSq de X[i:] y Y[j:]
    T = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        xi, fila, sig = X[i], T[i], T[i + 1]
        for j in range(n - 1, -1, -1):
            if xi == Y[j]:
                fila[j] = 1 + sig[j + 1]
            else:
                a, b = sig[j], fila[j + 1]
                fila[j] = a if a >= b else b

    res, i, j = [], 0, 0
    while i < m and j < n:
        if X[i] == Y[j]:
            res.append(X[i])
            i += 1
            j += 1
        elif T[i + 1][j] >= T[i][j + 1]:
            i += 1
        else:
            j += 1
    return Resultado(T[0][0], "".join(res), 0, (m + 1) * (n + 1))


# ===========================================================================
#  SUBCADENA COMÚN MÁS LARGA (LCS)
# ===========================================================================
def lcs_ingenua(X, Y):
    llamadas = 0

    def S(i, j, k):
        """Mejor (longitud, fin_en_X) considerando X[:i], Y[:j] con una racha
        de k coincidencias que termina en X[i+k-1]."""
        nonlocal llamadas
        llamadas += 1
        mejor = (k, i + k)
        if i == 0 or j == 0:
            return mejor
        if X[i - 1] == Y[j - 1]:
            mejor = max(mejor, S(i - 1, j - 1, k + 1))
        mejor = max(mejor, S(i - 1, j, 0), S(i, j - 1, 0))
        return mejor

    longitud, fin = S(len(X), len(Y), 0)
    return Resultado(longitud, X[fin - longitud:fin], llamadas, 0)


def lcs_memo(X, Y):
    m, n = len(X), len(Y)
    memo = {}
    llamadas = 0
    base_k = (m + 1) * (n + 1)

    def S(i, j, k):
        nonlocal llamadas
        llamadas += 1
        mejor = (k, i + k)
        if i == 0 or j == 0:
            return mejor
        clave = k * base_k + i * (n + 1) + j
        if clave in memo:
            return memo[clave]
        if X[i - 1] == Y[j - 1]:
            mejor = max(mejor, S(i - 1, j - 1, k + 1))
        mejor = max(mejor, S(i - 1, j, 0), S(i, j - 1, 0))
        memo[clave] = mejor
        return mejor

    longitud, fin = S(m, n, 0)
    return Resultado(longitud, X[fin - longitud:fin], llamadas, len(memo))


def lcs_tabulacion(X, Y):
    m, n = len(X), len(Y)
    # T[i][j] = longitud del sufijo común más largo de X[:i] y Y[:j]
    T = [[0] * (n + 1) for _ in range(m + 1)]
    mejor, fin = 0, 0
    for i in range(1, m + 1):
        xi, fila, ant = X[i - 1], T[i], T[i - 1]
        for j in range(1, n + 1):
            if xi == Y[j - 1]:
                v = ant[j - 1] + 1
                fila[j] = v
                if v > mejor:
                    mejor, fin = v, i
    return Resultado(mejor, X[fin - mejor:fin], 0, (m + 1) * (n + 1))


# ===========================================================================
#  Referencias de fuerza bruta (solo entradas pequeñas)
# ===========================================================================
def es_subsecuencia(s, X):
    it = iter(X)
    return all(c in it for c in s)


def lcsq_fuerza_bruta(X, Y):
    """Enumera las 2^|X| subsecuencias de X y se queda con la más larga que
    también es subsecuencia de Y."""
    m = len(X)
    mejor = ""
    for mascara in range(1 << m):
        s = "".join(X[i] for i in range(m) if mascara >> i & 1)
        if len(s) > len(mejor) and es_subsecuencia(s, Y):
            mejor = s
    return Resultado(len(mejor), mejor)


def lcs_fuerza_bruta(X, Y):
    """Prueba todas las subcadenas de X (O(m^2)) y busca cada una en Y."""
    mejor = ""
    for i in range(len(X)):
        for j in range(i + len(mejor) + 1, len(X) + 1):
            if X[i:j] in Y:
                mejor = X[i:j]
    return Resultado(len(mejor), mejor)


VERSIONES_LCSQ = {
    "Ingenua": lcsq_ingenua,
    "Memoización": lcsq_memo,
    "Tabulación": lcsq_tabulacion,
}

VERSIONES_LCS = {
    "Ingenua": lcs_ingenua,
    "Memoización": lcs_memo,
    "Tabulación": lcs_tabulacion,
}
