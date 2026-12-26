"""Tabla cerrada (v1) de la cifra del cardenal de Aragón, 1675. Sacada SOLO de la imagen 138 y su solución al margen.
FIL = casillas no vistas en la imagen 138 que predice la regla de filas (inferidas)."""
VIS = {**dict(zip("6 7 10 11 12 13 14 15 16 18 19 2 20".split(), "p d i j g b f y a z e q c".split())),
 "a": "n", "a+": "l", "r": "u", "oo": "r", "y": "r", "+": "s", "o": "t", "o-": "o", "cu": "h", "281": "VE", "45": "que", "910": " . ", "310": " . ",
 "21": "pa", "22": "pe", "23": "pi", "24": "po", "25": "pu", "26": "sa", "27": "se", "28": "si", "29": "so", "30": "su",
 "31": "ma", "32": "me", "33": "mi", "34": "mo", "35": "mu", "36": "ta", "37": "te", "38": "ti", "39": "to", "40": "tu",
 "ya": "la", "ye": "le", "yi": "li", "yo": "lo", "yu": "lu", "ta": "da", "te": "de", "ti": "di", "to": "do",
 "ca": "va", "ce": "ve", "ci": "vi", "de": "fe", "di": "fi", "du": "fu", "ga": "na", "ge": "ne", "gi": "ni", "go": "no", "gu": "nu", "go~": "ño"}
FIL = {"tu": "du", "co": "vo", "da": "fa", "do": "fo"}
TABLA = {**FIL, **VIS}
def leer(signos): return [TABLA.get(s, "[" + s + "]") for s in signos.split()]
