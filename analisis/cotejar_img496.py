"""Coteja la lectura de la cifra de la imagen 496 (tabla v2, sin cambiarla) con el texto en claro de la época que va al lado.
python3 -I analisis/cotejar_img496.py . [otra_lectura.txt]   (la segunda, opcional: una lectura ajena ya descifrada, una línea por renglón)"""
import sys, re, difflib, importlib.util, json
from pathlib import Path
R = Path(sys.argv[1])
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_1675_v2.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
def norm(x):
    x = x.lower().replace('ñ', 'n')
    for a, b in (('v', 'u'), ('b', 'u'), ('y', 'i'), ('j', 'i'), ('h', '')): x = x.replace(a, b)
    return re.sub('[^a-z]', '', x)
def lado(txt, pag):
    return [l for l in txt if l.startswith(pag)]
tr = [l for l in (R/"resultados/transcripcion_v1_img496.txt").read_text(encoding="utf8").splitlines() if l and l[0] != '#']
mg = (R/"resultados/margen_img496.txt").read_text(encoding="utf8").splitlines()
claro = {'492v': mg[mg.index('# 492v, margen izquierdo')+1], '493r': mg[mg.index('# 493r, columna izquierda')+1]}
claro = {k: norm(re.sub(r'[\[\]{}]', '', v.replace('V.E.', 'VE'))) for k, v in claro.items()}
def medir(lect):
    out = {}
    for k in claro:
        A, B = norm(lect[k]), claro[k]
        m = difflib.SequenceMatcher(None, A, B, autojunk=False)
        out[k] = round(sum(b.size for b in m.get_matching_blocks())/len(B), 3)
    A = norm(lect['492v'] + lect['493r']); B = claro['492v'] + claro['493r']
    m = difflib.SequenceMatcher(None, A, B, autojunk=False)
    out['todo'] = round(sum(b.size for b in m.get_matching_blocks())/len(B), 3); return out
mia = {k: ''.join(''.join(t.leer(l.split('|')[1].replace('?', '').replace('…', ''))) for l in lado(tr, k)) for k in claro}
res = {"lectura_propia": medir(mia), "signos": sum(len(l.split('|')[1].split()) for l in tr)}
if len(sys.argv) > 2:
    o = Path(sys.argv[2]).read_text(encoding="utf8").splitlines()
    ajena = {'492v': ''.join(o[:6]), '493r': ''.join(o[6:])}
    res["lectura_ajena"] = medir(ajena)
print(json.dumps(res, ensure_ascii=False))
(R/"resultados/cotejo_img496.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
