"""Tabla v2 (edición). La v1 quedó sellada y no se toca. Cambios vistos DESPUÉS de la prueba 1:
9 = m («importa», 28r); 278 = V. Em. (copia en claro del f. 32r); cu = h y también bu/vu («buscan», «bueno», «enhorabuena»);
los números de tres cifras distintos de 278 y 281 no valen nada; xe = anula el signo que tiene debajo o delante."""
import importlib.util
from pathlib import Path
s = importlib.util.spec_from_file_location("t", Path(__file__).parent/"tabla_1675.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
TABLA = {**t.TABLA, "9": "m", "278": "VEm"}
NULOS = "310 316 328 355 391 610 691 810 861 881 890 891".split()  # 910 cierra frase
for n in NULOS + ["310"]: TABLA[n] = ""
def leer(sg):
    out = []; sg = sg.split()
    for i, x in enumerate(sg):
        if x == "xe": out.pop() if sg[i-1:i] != ["45"] else None; continue
        out.append(TABLA.get(x, "[" + x + "]"))
    return out
