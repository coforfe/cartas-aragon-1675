"""Lee el f. 558 con la tabla. Uso: python3 -I analisis/leer_f558.py . [r|v]"""
import re, sys, pathlib, importlib.util
raiz = pathlib.Path(sys.argv[1]); parte = sys.argv[2] if len(sys.argv) > 2 else ""
e = importlib.util.spec_from_file_location("t", raiz/"analisis/tabla_f558_v1.py"); t = importlib.util.module_from_spec(e); e.loader.exec_module(t)
tot = dire = fila = 0
for l in (raiz/"resultados/f558_transcripcion_v1.txt").read_text().splitlines():
    if l.startswith("#") or not l.startswith(parte): continue
    ren, cuerpo = l.split("\t"); sal = []
    for x in re.findall(r"«[^»]*»|\||\S+", cuerpo):
        if x.startswith("«") or x == "|": sal.append(x); continue
        s = x.rstrip("?"); tot += 1; dire += s in t.DIRECTOS; fila += s in t.POR_FILA
        sal.append(t.TABLA.get(s, "[" + s + "]"))
    print(ren + "\t" + " ".join(sal))
print(f"# signos {tot}; con valor directo {dire}; por fila {fila}; sin valor {tot-dire-fila}")
