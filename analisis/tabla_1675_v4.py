"""Tabla v4: la v3 más dos números que no valen nada (inferido), vistos en la segunda copia del 2026-12-30: 299 (f. 183r,1) y 96 (f. 185v,3);
y un segundo signo para «que»: 44, dos veces el 2 sobre una misma raya. La primera copia lo daba por 45. Sale en cuatro sitios y en los cuatro el sentido pide «que»: ff. 656v,15, 658r,h2, 658r,1 y 660r,h1 (inferido).
441 (f. 658r,1, dudoso, antes 391) tampoco vale nada. Ningún valor de la v3 cambia."""
import importlib.util
from pathlib import Path
s = importlib.util.spec_from_file_location("v3", Path(__file__).parent/"tabla_1675_v3.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
NULOS = v.NULOS + "299 96 441".split()
TABLA = {**v.TABLA, **{n: "" for n in NULOS}, "44": "que"}
leer = v.leer
