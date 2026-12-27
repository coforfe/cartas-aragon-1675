"""Coteja la lectura de la cifra de los ff. 72r-73v (tabla v2, sin cambiarla) con la copia en claro del f. 75r.
python3 -I analisis/cotejar_f72_74.py ."""
import sys, re, difflib, importlib.util, json
from pathlib import Path
R = Path(sys.argv[1])
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_1675_v2.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
def norm(x):
    x = x.lower().replace('ñ', 'n')
    for a, b in (('v', 'u'), ('b', 'u'), ('y', 'i'), ('j', 'i'), ('ç', 'z'), ('h', '')): x = x.replace(a, b)
    return re.sub('[^a-z]', '', x)
sig, lin = [], []
for l in (R/"resultados/transcripcion_v1_f72_74.txt").read_text(encoding="utf8").splitlines():
    if l and l[0] != '#' and not l.startswith('74v') and l.split('|')[0].strip() not in ('73v,15', '73v,16'):
        a, b = l.split('|'); lin.append(a.strip()); sig += [x.rstrip('?') for x in b.split()]
lect = ''.join(t.leer(' '.join(x for x in sig if x)))   # tabla v2 tal cual; 'tu' queda sin leer
claro = (R/"resultados/copia_en_claro_f75r.txt").read_text(encoding="utf8").split('\n', 2)[2]
claro = re.sub(r'\[[^\]]*\]', lambda m: m.group(0)[1:-1], claro)
claro = claro.replace('Vuestra Eminencia', 'VEm').replace('Su Alteza', 'su alteza')
A, B = norm(lect.replace('VEm', 'vem')), norm(claro.replace('VEm', 'vem'))
m = difflib.SequenceMatcher(None, A, B, autojunk=False)
igual = sum(b.size for b in m.get_matching_blocks())
out = {"renglones": len(lin), "signos": len(sig), "letras_lectura": len(A), "letras_copia": len(B),
       "letras_coincidentes": igual, "proporcion_sobre_copia": round(igual/len(B), 3)}
dif = [(op, A[i1:i2], B[j1:j2]) for op, i1, i2, j1, j2 in m.get_opcodes() if op != 'equal']
out["diferencias"] = len(dif)
(R/"resultados/cotejo_f72_74.json").write_text(json.dumps({**out, "lista": dif}, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps(out, ensure_ascii=False)); print(dif)
# Control negativo: la misma lectura frente a otras copias en claro de este tomo (papeles 1 a 4), recortadas a la misma longitud.
ctl = {}
for k in (1, 2, 3, 4):
    o = (R/f"resultados/copia_en_claro_papel{k}.txt").read_text(encoding="utf8")
    o = norm('\n'.join(l for l in o.splitlines() if not l.startswith('#')))[:len(B)]
    mm = difflib.SequenceMatcher(None, A, o, autojunk=False)
    ctl[f"papel{k}"] = round(sum(b.size for b in mm.get_matching_blocks())/max(1, len(o)), 3)
print("control negativo", ctl)
d = json.loads((R/"resultados/cotejo_f72_74.json").read_text(encoding="utf8")); d["control_negativo"] = ctl
(R/"resultados/cotejo_f72_74.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
