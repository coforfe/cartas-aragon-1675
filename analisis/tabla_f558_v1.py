"""Tabla de la segunda cifra del tomo (f. 558), sacada SOLO del f. 558r con el texto en claro del f. 556r.
Cerrada el 2026-12-30 antes de abrir el texto en claro del f. 558v. No se cambia: las correcciones, en archivo nuevo."""
# Valores vistos en el f. 558r frente a su texto en claro
DIRECTOS = {
 "p": "e", "18": "e", "q": "l", "L": "a", "24+": "a", "13": "i", "B": "i", "δ": "o", "22": "o", "lo": "u",
 "r": "n", "21": "n", "n": "c", "o": "d", "đ": "s", "ɔ": "p", "9": "r", "m": "v", "3": "g", "2": "f", "‡": "h", "s": "j",
 "tac": "da", "tec": "de", "tic": "di", "toc": "do", "tuc": "du",
 "ga": "ra", "gi": "ri", "go": "ro",
 "fe": "le", "fo": "lo", "chi": "ti", "ip": "si", "ep": "se", "up": "su", "ax": "na", "ix": "ni",
 "xa": "va", "29": "me", "39": "me", "30": "mi", "31": "mo", "32": "mu", "‡‡": "que",
 "mor": "Rey", "163": "Nuncio", "20ɔ": "Señor"}
# Filas: la consonante cambia y la vocal se conserva
FILAS = [("t%sc", "d%s"), ("g%s", "r%s"), ("f%s", "l%s"), ("ch%s", "t%s"), ("%sp", "s%s"), ("%sx", "n%s"), ("x%s", "v%s")]
POR_FILA = {"28": "ma"}
for v in "aeiou":
    for a, b in FILAS:
        POR_FILA.setdefault(a % v, b % v)
POR_FILA = {k: v for k, v in POR_FILA.items() if k not in DIRECTOS}
TABLA = {**DIRECTOS, **POR_FILA}
