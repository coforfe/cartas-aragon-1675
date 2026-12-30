"""Escribe en los README la clave y la lectura, entre sus marcas <!-- … -->, y el texto de las dos lecturas. Comprueba antes que la lectura
en español es, letra a letra, lo que da la clave. Uso: python3 -I analisis/generar_textos.py ."""
import sys, re, unicodedata, difflib, importlib.util
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1])
def mod(n): s = importlib.util.spec_from_file_location(n, R/f"analisis/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T, L = mod("tabla_1675_v4"), mod("texto_lectura")
# 1. la lectura contra la edición
def let(x): x = unicodedata.normalize("NFD", x.lower().replace("ñ", "~")); return "".join(c for c in x if c.isalpha() or c == "~").replace("v", "u").replace("y", "i").replace("j", "i")
ed = re.split(r"# Papel \d\n", (R/"resultados/edicion_v2.txt").read_text(encoding="utf8"))[1:]
for k, (e, (_, _, ps)) in enumerate(zip(ed, L.P), 1):
    a = let("".join(l.split(" ", 1)[1].replace("[ga~]", "ña") for l in e.splitlines() if ",m" not in l))
    b = let(re.sub(r"\[[^\]]*\]", "", " ".join(x for x, _ in ps)))
    dif = [(a[i-3:i]+"·"+a[i:j], b[m:n]) for o, i, j, m, n in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != "equal"]
    print("papel", k, len(a), "letras; diferencias clave/lectura:", dif)
# 2. la clave
F = [f for f in sorted((R/"resultados").glob("transcripcion_v1_*.txt")) if "f660" not in f.name]  # el f. 660r va con las trece cartas, copiado entero
N = Counter(q for f in F for l in f.read_text(encoding="utf8").splitlines() if l and l[0] != "#" for q in l.split("|")[1].split())
N.update(q.rstrip("?") for l in (R/"resultados/trece_cartas_transcripcion_v2.txt").read_text(encoding="utf8").splitlines() if l[0] != "#" for q in l.split("|")[1].split() if q[0] != "«" and q != "[…]"); tot = sum(N.values())
FORMA = {"r": ("una u baja y tendida", "a low, flat u"), "oo": ("un ocho tumbado, ∞", "a figure 8 on its side, ∞"), "y": ("una y con la cola gruesa", "a y with a thick tail"), "o-": ("una o cruzada por una raya", "an o crossed by a line"), "o": ("una o pequeña", "a small o"),
 "+": ("una cruz", "a cross"), "a": ("una a", "an a"), "a+": ("una a con lazo", "an a with a loop"), "cu": ("cu", "cu")}
LET = "16 13 20 7 19 14 12 cu 10 11 a+ 9 a o- 6 2 oo y + o r 15 18".split(); VAL = {"r": "u, v", "cu": "h; también bu", "20": "c, ç", "13": "b, v"}
FIL = {"p": "21 22 23 24 25", "s": "26 27 28 29 30", "m": "31 32 33 34 35", "t": "36 37 38 39 40", "n": "ga ge gi go gu", "ñ": "ga~ ge~ - go~ -", "l": "ya ye yi yo yu", "d": "ta te ti to tu", "v, b": "ca ce ci co cu", "f": "da de di do du"}
nov = [q for v in FIL.values() for q in v.split() if q != "-" and not N[q]]
nul = [q for q in N if q in T.NULOS]; nuevos = len(set(nul)-set(T.v.v.NULOS)); nueve = N["9"]
AST = "\\*"
def clave(e):
    t = lambda a, b: a if e else b; mil = f"{tot:,}" if not e else f"{tot:,}".replace(",", ".")
    letra = lambda q: (VAL.get(q, T.TABLA[q]) if e else VAL.get(q, T.TABLA[q]).replace("también", "also"))
    como = lambda q: FORMA[q][0 if e else 1] if q in FORMA else t("el número ", "the number ")+q
    return f'''## {t("La clave y el sistema de cifrado", "The key and the cipher system")}

{t("**Qué sistema es.** Un **silabario con letras**. Cada signo vale por una letra o por una sílaba de consonante y vocal. No hay lista de palabras: solo tienen signo propio «que» y los tratamientos «V. E.» y «V. Em.». Las palabras van seguidas, sin separar. Algunos números de tres cifras no valen nada.", "**What system it is.** A **syllabary with letters**. Each sign stands for a letter or for a syllable of consonant and vowel. There is no list of words: only “que” and the forms of address “V. E.” (Your Excellency) and “V. Em.” (Your Eminence) have a sign of their own. The words run on, with no gaps. Some three-figure numbers mean nothing.")}

{t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. La hemos **reconstruido** con una carta del mismo tomo que lleva la solución de la época al margen (ff. 135v-136r). No la hemos encontrado escrita.", "**What the key is.** It is a table of equivalences, not a secret word. We have **reconstructed** it from a letter in the same volume that carries its solution, of the period, in the margin (ff. 135v-136r). We have not found it written down.")}

![{t("Cartilla con una foto de cada signo y, debajo en rojo, lo que vale", "Chart with a photo of each sign and, below in red, what it stands for")}](docs/img/cartilla.jpg)

*{t("Un ejemplo de los signos más usados. Fotos: Biblioteca Nacional de España, Mss/2043, ff. 28r y 50r, CC BY 4.0; recortadas y ampliadas.", "One example of the most used signs. Photos: Biblioteca Nacional de España, Mss/2043, ff. 28r and 50r, CC BY 4.0; cropped and enlarged.")}*

**{t("1. Las sílabas.", "1. The syllables.")}** {t("La tabla va por filas, con las vocales en orden. Los números siguen la cuenta; las sílabas escritas cambian de consonante: se escribe «ta» y se lee «da».", "The table goes by rows, with the vowels in order. The numbers run on; the written syllables change their consonant: “ta” is written and “da” is read.")}

| | a | e | i | o | u |
|:---:|:---:|:---:|:---:|:---:|:---:|
{chr(10).join(f"| **{c}** | " + " | ".join("" if q == "-" else f"`{q}`"+(AST if q in nov else "") for q in v.split()) + " |" for c, v in FIL.items())}

{AST + t(" No sale en los textos leídos: la pone la regla de la fila (inferido).", " Does not occur in the texts we have read: supplied by the rule of the row (inferred).")+chr(10)+chr(10) if nov else ""}**{t("2. Las letras.", "2. The letters.")}** {t(f"Entre las dos cartas primeras, los cinco papeles, la página 496 y las trece cartas hemos copiado {mil} signos.", f"From the first two letters, the five papers, page 496 and the thirteen letters we have copied {mil} signs.")}

| {t("Letra", "Letter")} | {t("Cómo es el signo", "What the sign looks like")} | {t("Veces", "Times")} |
|:---:|:---|:---:|
{chr(10).join(f"| **{letra(q)}** | {como(q)} | {N[q]} |" for q in LET)}

**{t("3. Los demás.", "3. The rest.")}**

| {t("Signo", "Sign")} | {t("Vale", "Stands for")} | {t("Veces", "Times")} |
|:---:|:---|:---:|
| `45`, `44` | que | {N["45"]+N["44"]} |
| `281` | V. E. ({t("vuestra excelencia", "Your Excellency")}) | {N["281"]} |
| `278` | V. Em. ({t("vuestra eminencia", "Your Eminence")}) | {N["278"]} |
| `910` | {t("fin de frase, como un punto", "end of a sentence, like a full stop")} | {N["910"]} |
| `xe` | {t("anula el signo anterior; al final de una frase parece un punto (inferido)", "cancels the sign before it; at the end of a sentence it seems to be a full stop (inferred)")} | {N["xe"]+N["p."]} |
| {", ".join(f"`{q}`" for q in sorted(nul))} | {t("nada", "nothing")} | {sum(N[q] for q in nul)} |

![{t("Tres renglones en cifra y, debajo de cada signo, su valor", "Three lines of cipher with the value below each sign")}](docs/img/linea.jpg)

*{t("Folio 28r: «He visto lo que V. E. me dice, y yo he ovedecido a V. E. con haver dicho ayer como iva a Madrid». En rojo, lo que vale cada signo.", "Folio 28r: “I have seen what Your Excellency tells me, and I have obeyed you by saying yesterday that I was going to Madrid”. In red, the value of each sign.")} {t("Foto: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortada y con los valores añadidos.", "Photo: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the values added.")}*

{t(f"**Cuánta seguridad hay.** La tabla se cerró con una página y acertó en la siguiente. Después se añadieron tres valores, ya con los papeles delante: `9` (m), que sale solo {nueve} {'vez' if nueve == 1 else 'veces'}, `278` y el «bu» de `cu`. Con las trece cartas se añadieron `44`, un segundo signo para «que», y {nuevos} números que no valen nada (inferido). Ningún valor anterior ha cambiado.", f"**How certain it is.** The table was closed with one page and worked on the next. Three values were added later, with the papers in view: `9` (m), which occurs only {nueve} {'time' if nueve == 1 else 'times'}, `278`, and the “bu” of `cu`. The thirteen letters added `ge~` (ñe) and {nuevos} numbers that mean nothing (inferred). No earlier value has changed.")}
'''
def texto(e):
    f = []
    for a, b, ps in L.P: f.append(f"| **{a}** | **{b}** |"); f += [f"| {x} | {y} |" for x, y in ps]
    return ("| Español | Inglés |" if e else "| Spanish | English |")+"\n|:---|:---|\n"+"\n".join(f)+"\n"
def solo(e): return "\n\n".join(f"### {p[0 if e else 1]}\n\n"+"\n\n".join(x[0 if e else 1] for x in p[2]) for p in L.P)+"\n"
B = {"README.es.md": dict(clave=clave(True), texto=texto(True)), "README.md": dict(clave=clave(False), texto=texto(False)),
     "lectura_cartas_aragon_1675.md": dict(texto=solo(True)), "lectura_cartas_aragon_1675.en.md": dict(texto=solo(False))}
for f, d in B.items():
    p = R/f
    if not p.exists(): continue
    s = p.read_text(encoding="utf8")
    for m, c in d.items(): a, b = f"<!-- {m} -->", f"<!-- /{m} -->"; assert s.count(a) == s.count(b) == 1, (f, m); s = s[:s.index(a)+len(a)]+"\n"+c+"\n"+s[s.index(b):]
    p.write_text(s, encoding="utf8"); print(f, "escrito")
print(tot, "signos; no vistos:", nov, "; nulos:", nul)
