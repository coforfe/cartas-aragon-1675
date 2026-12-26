"""Salida literal de la tabla v2, y cotejo de los cuatro papeles con sus copias en claro (ff. 29r, 32r, 48r y 49r). python3 -I analisis/edicion.py ."""
import sys, re, json, difflib, random, unicodedata, importlib.util
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t2", R/"analisis/tabla_1675_v2.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
def lineas(f): return [[x.strip() for x in l.split("|")][:2] for l in (R/"resultados"/f).read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
def limpia(x):  # iguala grafías de la época: b/v/u, i/y, ç/z/c, h, dobles
    x = unicodedata.normalize("NFD", x.lower().replace("ñ", "~")); x = "".join(c for c in x if c.isalpha() or c == "~")
    for a, b in (("v","u"),("b","u"),("y","i"),("z","c"),("h",""),("mp","np"),("mf","nf"),("mu","nu"),("~","n")): x = x.replace(a, b)
    return re.sub(r"(.)\1", r"\1", x)
out, n, sin, tx = [], 0, [], {}
for k in "1234":
    L = lineas(f"transcripcion_v1_papel{k}.txt"); out.append(f"# Papel {k}"); tx[k] = ""
    for a, b in L:
        v = t.leer(b); n += len(b.split()); sin += [x for x in v if x[:1] == "["]; out.append(a + " " + "".join(v)); tx[k] += "" if ",m" in a else "".join(v)
(R/"resultados/edicion_v2.txt").write_text("\n".join(out) + "\n", encoding="utf8")
C = {k: (R/f"resultados/copia_en_claro_papel{k}.txt").read_text(encoding="utf8").split("\n", 1)[1] for k in "1234"}
r = dict(signos=n, sin_valor=sin)
def sim(a, b): return 2*sum(x.size for x in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks())/(len(a)+len(b))
for k in "1234":  # la copia del papel 2 sigue en el f. 32v, no descargado: se compara hasta donde llega
    a, c = limpia(tx[k]).replace("sennor", "").replace("senor", ""), limpia(C[k]).replace("senor", "")
    if k == "2": a = a[:a.index("osunaelalmirante") + 16]
    r[f"papel{k}"] = dict(su_copia=round(sim(a, c), 3), mejor_copia_ajena=round(max(sim(a, limpia(C[q])) for q in "1234" if q != k), 3))
print("\n".join(out)); print(r); (R/"resultados/edicion_v2.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
