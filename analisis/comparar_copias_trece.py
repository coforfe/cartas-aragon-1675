"""Compara las copias de los signos de las trece cartas.
Uso: python3 -I analisis/comparar_copias_trece.py .   Escribe resultados/copias_trece_acuerdo.txt
1 = primera copia (trece_cartas_transcripcion_v1.txt); L1 = lector 1, que conoce la tabla (solo dos cartas); L2, L3 y L4 = lectores a ciegas.
Dos cuentas: exacta, y con g = y (na/la, no/lo, ne/le), que esta mano escribe muy parecidas. Un signo dado con dos opciones (x|y) cuenta como desacuerdo."""
import re, sys
from difflib import SequenceMatcher
from pathlib import Path
RES = Path(sys.argv[1])/"resultados"
def leer(f, cambio=None):
    d = {}
    for l in (RES/f).read_text(encoding="utf8").splitlines():
        if l.startswith("#") or " | " not in l: continue
        k, t = l.split(" | ", 1); p, n = k.split(",")
        if cambio: p = cambio[p]
        t = re.sub(r"«[^»]*»|\S*\[[^\]]*\]|…|(?<!\S)\.(?!\S)", " ", t)
        d[f"{p},{n}"] = ["xe" if s == "p." else s.replace("?", "") for s in t.split() if s.replace("?", "")]  # «p.» es como apuntó la primera copia el signo xe a final de frase
    return d
def gy(s): return "/".join(re.sub(r"^[gy](?=[aeiou])", "g", x) for x in s.split("|"))
def igual(a, b, laxo):
    A, B = a.split("|"), b.split("|")
    if laxo: A, B = [gy(x) for x in A], [gy(x) for x in B]
    return len(A) == len(B) == 1 and A == B
def cotejo(x, y, laxo):
    ok = tot = 0; dif = []
    for k in x:
        if k not in y: continue
        a, b = x[k], y[k]; f = (lambda s: gy(s)) if laxo else (lambda s: s)
        m = SequenceMatcher(None, [f(s) for s in a], [f(s) for s in b], autojunk=False)
        for op, i, j, u, v in m.get_opcodes():
            n = max(j-i, v-u); tot += n
            if op == "equal": ok += n
            else: dif.append((k, " ".join(a[i:j]) or "—", " ".join(b[u:v]) or "—"))
    return ok, tot, dif
def ginoy(x, y):
    """De los signos que las dos copias dan como g+vocal o y+vocal en el mismo sitio, en cuántos eligen la misma letra."""
    n = m = 0
    for k in x:
        if k not in y: continue
        a, b = x[k], y[k]
        for op, i, j, u, v in SequenceMatcher(None, [gy(s) for s in a], [gy(s) for s in b], autojunk=False).get_opcodes():
            if op == "equal":
                for p, q in zip(a[i:j], b[u:v]):
                    if re.match(r"[gy][aeiou]", p) and "|" not in q: n += 1; m += p[0] == q[0]
    return m, n
v1 = leer("trece_cartas_transcripcion_v1.txt")
O = ["# Acuerdo entre copias de los signos (analisis/comparar_copias_trece.py). «g = y»: contando go/yo, ga/ya, ge/ye, gi/yi y gu/yu como la misma forma."]
for nombre, fl1, fl2, cam in (("Ff. 182r-183r", "carta11_copia2_lector1.txt", "carta11_copia2_lector2.txt", {"A": "182r", "B": "182v", "C": "183r"}),
                              ("Ff. 185v-186r", "carta12_copia2_lector1.txt", "carta12_copia2_lector2.txt", {"D": "185v", "E": "186r"})):
    if not (RES/fl2).exists(): print("falta", fl2); continue
    a, b = leer(fl1), leer(fl2, cam); c = {k: v1[k] for k in a}
    assert sorted(a) == sorted(b), nombre
    O.append(f"\n## {nombre}")
    for t, x, y in (("L1 con L2", a, b), ("1 con L2", c, b), ("1 con L1", c, a)):
        e = cotejo(x, y, False); g = cotejo(x, y, True)
        z = ginoy(x, y); O.append(f"{t:<10} g o y, la misma letra: {z[0]} de {z[1]}")
        O.append(f"{t:<10} exacta {e[0]} de {e[1]} ({100*e[0]/e[1]:.1f} %)   g = y {g[0]} de {g[1]} ({100*g[0]/g[1]:.1f} %)")
    O.append("Diferencias L1 / L2, con g = y:")
    O += [f"  {k:<8} {x}  /  {y}" for k, x, y in cotejo(a, b, True)[2]]
    O.append("Diferencias 1 / L1:")
    O += [f"  {k:<8} {x}  /  {y}" for k, x, y in cotejo(c, a, False)[2]]
T = [0, 0, 0, 0]
for nombre, f in (("Ff. 79r-80v, 169r-170v, 171r-172r y 179r-v", "cartas_1_4_copia2_lector3.txt"), ("Ff. 587r-589r, 614r-615r, 656r-660r y 675r-v", "cartas_7_13_copia2_lector4.txt")):
    if not (RES/f).exists(): print("falta", f); continue
    b = leer(f)
    if "79r,1" in b: b = {(f"179r,{int(k[5:])-1}" if k.startswith("179r,") else k): x for k, x in b.items()}  # el lector 3 cuenta como renglón 1 el que aquí es el 0
    b = {(f"{k[:5]}{'h' if int(k[5:]) < 3 else ''}{int(k[5:])-(2 if int(k[5:]) > 2 else 0)}" if k[:5] in ("658r,", "660r,") else k): x for k, x in b.items()}  # el lector 4 cuenta como 1 y 2 los dos renglones de la dirección (h1 y h2)
    c = {k: x for k, x in v1.items() if k in b}; solo = sorted(set(b)-set(v1))
    e = cotejo(c, b, False); g = cotejo(c, b, True); L = f[-5]; T = [T[0]+e[0], T[1]+e[1], T[2]+g[0], T[3]+g[1]]
    O.append(f"\n## {nombre}\n1 con L{L}   exacta {e[0]} de {e[1]} ({100*e[0]/e[1]:.1f} %)   g = y {g[0]} de {g[1]} ({100*g[0]/g[1]:.1f} %)")
    z = ginoy(c, b); O.append(f"Donde las dos ven una sílaba con g o con y, eligen la misma letra {z[0]} de {z[1]} veces")
    if solo: O.append("Renglones que solo tiene el lector: "+", ".join(solo))
    O.append(f"Diferencias 1 / L{L}, con g = y:"); O += [f"  {k:<8} {x}  /  {y}" for k, x, y in g[2]]
(RES/"copias_trece_acuerdo.txt").write_text("\n".join(O)+"\n", encoding="utf8"); print("\n".join(O))
