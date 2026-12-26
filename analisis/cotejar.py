"""Lee un archivo de transcripción con la tabla cerrada y lo compara con el margen. python3 -I analisis/cotejar.py . transcripcion"""
import sys, re, difflib, importlib.util
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_1675.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
n = m = tot = sin = 0
for l in (R/sys.argv[2]).read_text(encoding="utf8").splitlines():
    if l.startswith("#") or not l.strip(): continue
    p = [x.strip() for x in l.split("|")]; v = t.leer(p[1]); a = re.sub(r"[ .]", "", "".join(v)).lower(); b = re.sub(r"[ .]", "", p[2]).lower()
    tot += len(v); sin += sum(x.startswith("[") for x in v)
    c = sum(x.size for x in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks()); n += 2*c; m += len(a)+len(b)
    print("  " if a == b else "* ", p[0], a, "" if a == b else "<> "+b)
print(f"signos {tot}, sin valor {sin}, coincidencia de letras {n/m:.3f}")
