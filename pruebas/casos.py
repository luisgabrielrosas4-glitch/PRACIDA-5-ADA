"""Casos de prueba de la práctica.

Cada caso tiene un nombre, la entrada, el óptimo esperado (cuando se conoce
de antemano) y el motivo por el que se incluyó. Hay cuatro tipos:

* CLÁSICO   -> ejemplo de libro con respuesta conocida.
* BORDE     -> entradas vacías, capacidad/monto cero, sin solución, etc.
* VORAZ     -> casos donde una estrategia voraz falla (prueba de optimalidad).
* ESTRÉS    -> entradas donde la recursión ingenua explota (peor caso).
"""

# ---------------------------------------------------------------------------
# Mochila 0/1:  (nombre, pesos, valores, W, óptimo, tipo, motivo)
# ---------------------------------------------------------------------------
CASOS_MOCHILA = [
    ("M1 clásico", [1, 3, 4, 5], [1, 4, 5, 7], 7, 9, "CLÁSICO",
     "Ejemplo de libro: se eligen los objetos de peso 3 y 4."),
    ("M2 voraz falla", [10, 20, 30], [60, 100, 120], 50, 220, "VORAZ",
     "Por razón valor/peso el voraz toma 10+20 (160); el óptimo es 20+30 (220)."),
    ("M3 voraz falla 2", [5, 4, 3], [10, 7, 5], 7, 12, "VORAZ",
     "El voraz toma el de peso 5 (10) y ya no cabe nada; óptimo 4+3 (12)."),
    ("M4 capacidad 0", [2, 3], [5, 6], 0, 0, "BORDE",
     "Con W = 0 no cabe nada."),
    ("M5 sin objetos", [], [], 10, 0, "BORDE",
     "Lista vacía de objetos."),
    ("M6 nada cabe", [11, 12, 13], [5, 5, 5], 10, 0, "BORDE",
     "Todos los objetos pesan más que W."),
    ("M7 todo cabe", [1, 2, 3], [10, 20, 30], 100, 60, "BORDE",
     "La capacidad sobra: se toman todos."),
    ("M8 pesos iguales", [5] * 10, list(range(1, 11)), 25, 40, "CLÁSICO",
     "Mismo peso: deben elegirse los 5 de mayor valor (6..10)."),
]

# ---------------------------------------------------------------------------
# Cambio:  (nombre, monedas, monto, óptimo [None = imposible], tipo, motivo)
# ---------------------------------------------------------------------------
CASOS_CAMBIO = [
    ("C1 monedas MX", [1, 2, 5, 10, 20], 63, 5, "CLÁSICO",
     "Sistema canónico: 20+20+20+2+1."),
    ("C2 monedas EUA", [1, 5, 10, 25], 63, 6, "CLÁSICO",
     "25+25+10+1+1+1."),
    ("C3 voraz falla", [1, 3, 4], 6, 2, "VORAZ",
     "Voraz: 4+1+1 (3 monedas); óptimo: 3+3 (2)."),
    ("C4 voraz falla 2", [1, 5, 6, 9], 11, 2, "VORAZ",
     "Voraz: 9+1+1 (3); óptimo: 6+5 (2)."),
    ("C5 imposible", [3, 5], 7, None, "BORDE",
     "No existe forma de formar 7 con 3 y 5."),
    ("C6 voraz falla 3", [4, 5], 8, 2, "VORAZ",
     "Voraz toma 5 y se atora (no encuentra solución); óptimo 4+4."),
    ("C7 monto 0", [1, 2, 5], 0, 0, "BORDE",
     "Para 0 se usan 0 monedas."),
    ("C8 imposible", [2], 3, None, "BORDE",
     "Con monedas de 2 no se puede formar un impar."),
    ("C9 una moneda", [7], 49, 7, "BORDE",
     "Única denominación: 7 monedas de 7."),
]

# ---------------------------------------------------------------------------
# LCSq:  (nombre, X, Y, longitud óptima, tipo, motivo)
# ---------------------------------------------------------------------------
CASOS_LCSQ = [
    ("Q1 clásico CLRS", "ABCBDAB", "BDCABA", 4, "CLÁSICO",
     "Ejemplo de Cormen: BCBA / BDAB."),
    ("Q2 clásico", "AGGTAB", "GXTXAYB", 4, "CLÁSICO", "GTAB."),
    ("Q3 ADN", "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA",
     "GTCGTTCGGAATGCCGTTGCTCTGTAAA", 20, "CLÁSICO",
     "Ejemplo de ADN del libro de Cormen (GTCGTCGGAAGCCGGCCGAA)."),
    ("Q4 cadena vacía", "", "ABC", 0, "BORDE", "Una cadena vacía."),
    ("Q5 sin comunes", "AAAA", "BBBB", 0, "ESTRÉS",
     "Ningún carácter en común: peor caso de la recursión ingenua."),
    ("Q6 idénticas", "PROGRAMA", "PROGRAMA", 8, "BORDE",
     "Cadenas iguales: la LCSq es la cadena completa."),
    ("Q7 inversas", "ABCDEF", "FEDCBA", 1, "BORDE",
     "Cadena y su reverso sin repetidos: solo 1 carácter."),
]

# ---------------------------------------------------------------------------
# LCS (subcadena):  (nombre, X, Y, longitud óptima, tipo, motivo)
# ---------------------------------------------------------------------------
CASOS_LCS = [
    ("S1 clásico", "ABABC", "BABCA", 4, "CLÁSICO", "BABC."),
    ("S2 clásico", "GeeksforGeeks", "GeeksQuiz", 5, "CLÁSICO", "Geeks."),
    ("S3 subsec ≠ subcad", "ABCDEF", "AXBXCXDXEXF", 1, "CLÁSICO",
     "La LCSq mide 6 pero la LCS solo 1: muestra la diferencia."),
    ("S4 cadena vacía", "", "ABC", 0, "BORDE", "Una cadena vacía."),
    ("S5 sin comunes", "AAAA", "BBBB", 0, "ESTRÉS",
     "Sin caracteres comunes."),
    ("S6 idénticas", "PROGRAMA", "PROGRAMA", 8, "BORDE",
     "Cadenas iguales."),
    ("S7 al final", "XYZABCD", "ABCDXYZ", 4, "CLÁSICO",
     "Dos candidatas (XYZ y ABCD): debe ganar la más larga."),
]
