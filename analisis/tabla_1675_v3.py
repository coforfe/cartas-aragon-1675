"""Tabla v3: la v2 más lo que añaden las trece cartas leídas el 2026-12-29. Ningún valor anterior cambia.
ge~ = ñe («desengañe»); seis números más que no valen nada (inferido, por la regla de los de tres cifras); p. = el signo «xe» a final de frase, que hace de punto (inferido)."""
import importlib.util
from pathlib import Path
s = importlib.util.spec_from_file_location("v2", Path(__file__).parent/"tabla_1675_v2.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
NULOS = v.NULOS + "291 296 361 396 616 621 916".split()
TABLA = {**v.TABLA, "ga~": "ña", "ge~": "ñe", "p.": " . ", **{n: "" for n in NULOS}}
leer = v.leer
