"""Prueba 1: la tabla cerrada en la parte apartada (imagen 139). python3 -I analisis/prueba_reserva.py ."""
import sys, re, json, random, difflib, importlib.util
from pathlib import Path
R = Path(sys.argv[1]); SEED = 20280001
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_1675.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
MARGEN = {  # solución de la época, repartida por líneas de cifra; leída DESPUÉS de guardar los signos
"136v,1":"las fatalidades que podemos esper","136v,2":"mentar en todas partes esta","136v,3":"imavera y el verano que es lo","136v,4":"deve de dar menos cuidado segu",
"136v,5":"lo ciego que estan todos","136v,6":"l presidente sera arto que no","136v,7":"ue lo que es fuerza por an","136v,8":"ion o enpeño en que se ha me",
"137r,1":"y mas conociendo como esta do","137r,2":"medinaceli es notable y en ca","137r,3":"so de duda hizo ve mui vien en no soltar","137r,4":"prenda que quando los parientes nos",
"137r,5":"buscan sin gran temeridad podre","137r,6":"mos persuadirnos a que es mas in"}
L = [x.split("|") for x in (R/"resultados/transcripcion_v1_reserva_signos.txt").read_text(encoding="utf8").splitlines() if x and x[0] != "#"]
L = [(a.strip(), b.split()) for a, b in L]
lim = lambda x: re.sub(r"[ .]", "", x).lower()
def nota(T):
    n = m = 0; out = []
    for f, sg in L:
        a, b = lim("".join(T.get(x, "") for x in sg)), lim(MARGEN[f])
        n += 2*sum(x.size for x in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks()); m += len(a)+len(b); out.append((f, a, b))
    return n/m, out
v, out = nota(t.TABLA)
for f, a, b in out: print(" " if a == b else "*", f, a, "" if a == b else "<> "+b)
S = [x for _, l in L for x in l]; sin = [x for x in S if x not in t.TABLA]
rng = random.Random(SEED); K = sorted(t.TABLA); V = [t.TABLA[k] for k in K]; az = []
for _ in range(1000):
    w = V[:]; rng.shuffle(w); az.append(nota(dict(zip(K, w)))[0])
r = dict(signos=len(S), sin_valor=sin, con_valor=1-len(sin)/len(S), coincidencia=round(v, 4), lineas_identicas=sum(a == b for _, a, b in out), lineas=len(out), azar_media=round(sum(az)/1000, 4), azar_max=round(max(az), 4), superan=sum(x >= v for x in az))
print(r); (R/"resultados/prueba1_reserva.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
