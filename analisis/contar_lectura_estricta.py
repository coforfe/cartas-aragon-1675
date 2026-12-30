"""Comprueba analisis/lectura_estricta_trece.md contra los signos y cuenta las palabras exactas. Uso: python3 -I analisis/contar_lectura_estricta.py .
Fuera de { }: todas las letras de la palabra salen, seguidas, de signos escritos y sin duda (?). Dentro de { }: suplida, corregida, cortada por el pliegue o con un signo dudoso.
u = v; el signo cu vale h o bu; se conserva la ortografía de la cifra. Si una palabra de fuera de las llaves no sale de los signos, el programa falla."""
import importlib.util, re, sys, unicodedata
from functools import lru_cache
from pathlib import Path
R = Path(sys.argv[1]); sys.setrecursionlimit(20000)
s = importlib.util.spec_from_file_location("v4", R/"analisis/tabla_1675_v4.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
def f(x): return re.sub("[^a-z1]", "", unicodedata.normalize("NFD", x.lower().replace("ñ", "1"))).replace("v", "u")
T = [[x.strip() for x in l.split("|")] for l in (R/"resultados/trece_cartas_transcripcion_v2.txt").read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
INI = [79, 169, 171, 179, 182, 185, 587, 588, 614, 656, 675, 658, 660]
def carta(k): n = int(re.match(r"\d+", k)[0]); return max(i for i in INI if i <= n)
def letras(c):
    """[(letra, segura)]; 0 = pliegue; / = palabras en claro. xe anula el signo anterior."""
    o = []
    for k, b in T:
        if carta(k) != c or ",h" in k: continue
        r = []
        for x in b.split():
            q = x.rstrip("?")
            if x[0] == "«": r.append([("/", True)])
            elif x == "[…]": r.append([("0", False)])
            elif q == "xe": assert r and r[-1] and r[-1][0][0] not in "/0", k; r.pop()
            else:
                assert q in v.TABLA, (k, x); r.append([("H" if q == "cu" else a, x[-1] != "?") for a in f(v.TABLA[q])])
        o += [y for z in r for y in z]
    return o
def exacta(w, L, p):
    """Posición tras la palabra w si sale de L desde p con signos seguros; si no, None. El segundo valor dice si se usó cu = bu."""
    i, bu = 0, False
    while i < len(w):
        if p >= len(L) or not L[p][1]: return None
        a = L[p][0]
        if a == w[i] or (a == "H" and w[i] == "h"): i += 1
        elif a == "H" and w[i:i+2] == "bu": i += 2; bu = True
        else: return None
        p += 1
    return p, bu
def dist(a, b):
    d = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        e = [i]
        for j, y in enumerate(b, 1): e.append(min(d[j]+1, e[-1]+1, d[j-1]+(x != y)))
        d = e
    return d[-1]
tot = [0, 0]; mal = 0; det = []; BU = []
for c, b in zip(INI, re.split(r"(?m)^## ", (R/"analisis/lectura_estricta_trece.md").read_text(encoding="utf8"))[1:]):
    tit, t = b.split("\n", 1); W = [w for w in t.split() if w != "//"]; L = letras(c)
    @lru_cache(None)
    def mejor(j, p):
        """Coste mínimo para casar las palabras j… con las letras p…; las de fuera de llaves, exactas."""
        while p < len(L) and L[p][0] == "/": p += 1
        if j == len(W): return (0, None) if all(x[0] in "0/" for x in L[p:]) else (10**6, None)
        o = (10**6, None)
        if p < len(L) and L[p][0] == "0": o = min(o, (mejor(j, p+1)[0], ("salta", p+1)), key=lambda z: z[0])
        w = f(W[j])
        if W[j][0] != "{":
            r = exacta(w, L, p)
            if r: o = min(o, (mejor(j+1, r[0])[0], ("si", p, r[0], r[1])), key=lambda z: z[0])
        else:
            for q in range(p, min(len(L), p+18)+1):
                if q > p and L[q-1][0] == "/": break
                a = "".join(x[0] for x in L[p:q]).lower(); o = min(o, (dist(a.replace("0", ""), w)+mejor(j+1, q)[0]+(0 if a != "" else .5), ("hueco", p, q)), key=lambda z: z[0])
        return o
    if mejor(0, 0)[0] >= 10**6:
        mal = 1
        def lejos(j, p): return j
        n = 0; pila = [(0, 0)]; vis = set()
        while pila:
            j, p = pila.pop()
            if (j, p) in vis: continue
            vis.add((j, p)); n = max(n, j)
            if j == len(W): continue
            if p < len(L) and L[p][0] in "0/": pila.append((j, p+1))
            if W[j][0] != "{":
                r = exacta(f(W[j]), L, p)
                if r: pila.append((j+1, r[0]))
            else: pila += [(j+1, q) for q in range(p, min(len(L), p+18)+1)]
        print(tit, "NO SALE DE LOS SIGNOS cerca de:", " ".join(W[max(0, n-4):n+2])); continue
    j = p = 0; h = 0
    while j < len(W):
        while p < len(L) and L[p][0] == "/": p += 1
        z = mejor(j, p)[1]
        if z[0] == "salta": p = z[1]; continue
        if z[0] == "hueco":
            h += 1; det.append(f"{tit.split('.')[0]}\t{W[j].strip('.,;:?!')}\t"+("".join((x[0].lower().replace("1", "ñ").replace("0", "[…]"))+("?" if not x[1] and x[0] != "0" else "") for x in L[z[1]:z[2]]) or "(nada)"))
        elif z[3]: BU.append(W[j].strip(".,;:"))
        p = z[2]; j += 1
    tot[0] += len(W)-h; tot[1] += len(W); print(f"{tit:<22} palabras {len(W):>4}  exactas {len(W)-h:>4}  en llaves {h:>3}  {100*(len(W)-h)/len(W):.1f} %")
print(f"{'Las trece':<22} palabras {tot[1]:>4}  exactas {tot[0]:>4}  en llaves {tot[1]-tot[0]:>3}  {100*tot[0]/tot[1]:.1f} %"); print("con cu = bu:", len(BU), " ".join(BU))
if not mal: (R/"resultados/lectura_estricta_huecos.tsv").write_text("carta\tpalabra\tlo que dan los signos\n"+"\n".join(det)+"\n", encoding="utf8")
sys.exit(mal)
