"""python3 -I analisis/leer.py . transcripcion [...]"""
import sys, importlib.util
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_1675.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
for f in sys.argv[2:]:
    for l in (R/f).read_text(encoding="utf8").splitlines():
        if l and l[0] != "#": a, b = l.split("|")[:2]; print(a.strip(), "".join(t.leer(b)))
