"""Cuenta signo a signo la lectura sellada del f. 558v contra su texto en claro (ff. 556r-v).
Uso: python3 -I analisis/comprobar_f558.py . > resultados/f558_comprobacion_v1.txt"""
import re, sys, random, pathlib, importlib.util
raiz = pathlib.Path(sys.argv[1])
e = importlib.util.spec_from_file_location("t", raiz/"analisis/tabla_f558_v1.py"); t = importlib.util.module_from_spec(e); e.loader.exec_module(t)
# Lo que pide el texto en claro para cada signo, con las abreviaturas resueltas (Ex.a = ecelencia, D Ant.o = don Antonio)
CLARO = {
 "v01": "e c e le n c i a ni e l", "v02": "do n a n to ni o de to", "v03": "do Nuncio", "v04": "a i n mu ni da d e l Nuncio",
 "v07": "me di na ma", "v08": "te ne r e l Rey", "v09": "la Rey na", "v10": "i n qui", "v11": "to la u ni",
 "v12": "Señor do n j u a n", "v13": "a g u a r da r a que", "v14": "vi ni e se - se qui", "v15": "e ta"}
pares = []
for l in (raiz/"resultados/f558_transcripcion_v1.txt").read_text().splitlines():
    if not l.startswith("v"): continue
    ren, cuerpo = l.split("\t"); cuerpo = re.sub(r"«[^»]*»|\|", " ", cuerpo); s = [x.rstrip("?") for x in cuerpo.split()]
    if not s: continue
    c = CLARO[ren].split(); assert len(c) == len(s), ren
    pares += [(ren, a, b) for a, b in zip(s, c)]
con = [(r, a, b) for r, a, b in pares if a in t.TABLA]
def cuenta(T): return sum(T[a] == b for _, a, b in con)
n = len(con); ok = cuenta(t.TABLA)
print(f"signos {len(pares)}; con valor {n}; aciertos {ok}; proporcion {ok/n:.3f} (pasa con 0,80)")
for nom, D in (("vistos en el f. 558r", t.DIRECTOS), ("puestos por la fila", t.POR_FILA)):
    s = [(a, b) for _, a, b in con if a in D]; print(f"  {nom}: {sum(D[a]==b for a,b in s)} de {len(s)}")
print("fallos:", "; ".join(f"{r} {a}: tabla {t.TABLA[a]}, claro {b}" for r, a, b in con if t.TABLA[a] != b))
rng = random.Random(20285581); usados = sorted({a for _, a, _ in con} | set(t.DIRECTOS)); val = [t.TABLA[k] for k in usados]; m = []
for _ in range(1000):
    v = val[:]; rng.shuffle(v); m.append(cuenta(dict(zip(usados, v)))/n)
m.sort(); print(f"control, valores barajados: media {sum(m)/1000:.3f}; maximo de 1000 {m[-1]:.3f}")
