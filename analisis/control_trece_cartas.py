"""¿Sale castellano por la clave o por azar? Trigramas del Quijote; la clave frente a 1000 claves con los mismos valores barajados (letras con letras, sílabas con sílabas).
Usa la transcripción v1 de las trece cartas, sin las decisiones posteriores y sin los signos dudosos. Semilla 20430012.
Uso: python3 -I analisis/control_trece_cartas.py . <Quijote en texto: Project Gutenberg n.º 2000, https://www.gutenberg.org/ebooks/2000>"""
import sys, re, random, math, unicodedata, importlib.util
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("v3", R/"analisis/tabla_1675_v3.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
def norm(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "1")); t = "".join(c for c in t if not unicodedata.combining(c)).replace("v", "u").replace("y", "i")
    return re.sub("[^a-z1]", "", t)
q = norm(Path(sys.argv[2]).read_text(encoding="utf8")); C3 = Counter(q[i:i+3] for i in range(len(q)-2)); C2 = Counter(q[i:i+2] for i in range(len(q)-1))
def punt(t): return sum(math.log((C3[t[i:i+3]]+.1)/(C2[t[i:i+2]]+2.7)) for i in range(len(t)-2)), max(len(t)-2, 0)
T = {**v.TABLA, "p.": ""}; G = {}
for l in (R/"resultados/trece_cartas_transcripcion_v1.txt").read_text(encoding="utf8").splitlines():
    if l and l[0] != "#": k, b = l.split("|"); G.setdefault(k.split(",")[0], []).append([x for x in b.split() if x[0] not in "«[" and not x.endswith("?")])
def total(T, por=False):
    D = {}
    for k, ls in G.items():
        a = n = 0
        for l in ls: p, m = punt(norm("".join(T.get(x, "") for x in l))); a += p; n += m
        D[k] = (a, n)
    g = sum(a for a, _ in D.values())/sum(n for _, n in D.values())
    return (g, {k: a/n for k, (a, n) in D.items()}) if por else g
usados = sorted({x for ls in G.values() for l in ls for x in l if T.get(x)}); g0, por = total(T, True); rng = random.Random(20430012)
let = [x for x in usados if len(T[x]) == 1]; sil = [x for x in usados if len(T[x]) == 2 and x != "281"]; az = []
for _ in range(1000):
    U = dict(T)
    for gr in (let, sil): vs = [T[x] for x in gr]; rng.shuffle(vs); U.update(zip(gr, vs))
    az.append(total(U))
rng2 = random.Random(1); ref = [punt(q[i:i+3000]) for i in (rng2.randrange(len(q)-3000) for _ in range(50))]
o = f"""Parecido con el castellano del Quijote (media del logaritmo de cada trigrama; más cerca de 0, más parecido)
signos en cifra, sin los dudosos: {sum(len(l) for ls in G.values() for l in ls)}; distintos usados: {len(usados)}
la clave: {g0:.3f}
mejor de 1000 claves barajadas: {max(az):.3f}; media: {sum(az)/1000:.3f}
el propio Quijote (50 trozos): {sum(a/n for a, n in ref)/50:.3f}
página a página: {" ".join(f"{k} {x:.2f}" for k, x in por.items())}
"""
(R/"resultados/trece_cartas_control.txt").write_text(o, encoding="utf8"); print(o)
