"""Las trece cartas sin copia en claro. Aplica las decisiones a la transcripción v1 (que no se toca), saca lo que da la clave, comprueba contra ello la lectura
escrita a mano (analisis/trece_cartas_texto.md) y compone las dos lecturas y el bloque <!-- trece --> de los README. Uso: python3 -I analisis/trece_cartas.py ."""
import csv, difflib, importlib.util, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]); RES = R/"resultados"
s = importlib.util.spec_from_file_location("v3", R/"analisis/tabla_1675_v3.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
# 1. transcripción v2 = v1 + decisiones
D = {}
for r in csv.DictReader((RES/"trece_cartas_decisiones.tsv").open(encoding="utf8"), delimiter="\t"):
    if r["antes"] not in ("(nada)", r["despues"]): D.setdefault(r["renglon"], []).append((r["antes"], r["despues"]))
n = sum(map(len, D.values())); T2 = []
for l in (RES/"trece_cartas_transcripcion_v1.txt").read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    k, b = (x.strip() for x in l.split("|"))
    for a, c in D.pop(k, []):
        assert f" {b} ".count(f" {a} ") == 1, (k, a); b = f" {b} ".replace(f" {a} ", f" {c} ").strip()
    T2.append((k, b))
assert not D, D
(RES/"trece_cartas_transcripcion_v2.txt").write_text("# trece_cartas_transcripcion_v1.txt con las decisiones de trece_cartas_decisiones.tsv. La escribe analisis/trece_cartas.py.\n"+"".join(f"{k} | {b}\n" for k, b in T2), encoding="utf8")
# 2. lo que da la clave, renglón a renglón
def val(x):
    if x[0] == "«": return " "+x.replace("_", " ")+" "
    if x == "[…]": return "[…]"
    d = x.endswith("?"); q = x.rstrip("?"); return v.TABLA.get(q, "["+q+"]")+("?" if d else "")
LIT = [(k, re.sub(" +", " ", "".join(val(x) for x in b.split())).strip()) for k, b in T2]
(RES/"trece_cartas_literal.txt").write_text("# Lo que da la clave (analisis/tabla_1675_v3.py). «…» = en claro en la carta; ? = signo dudoso; […] = tapado por el pliegue; [xe] = anula el signo anterior.\n"+"".join(f"{k:<9}{x}\n" for k, x in LIT), encoding="utf8")
# 3. la lectura escrita a mano
C = []
for b in re.split(r"(?m)^## ", (R/"analisis/trece_cartas_texto.md").read_text(encoding="utf8"))[1:]:
    h, t = b.split("\n", 1); es, en = t.split("\n---\n"); C.append((*h.split("|"), es.strip(), en.strip()))
ini = sorted(int(c[0]) for c in C); G = {i: [] for i in ini}
for k, x in LIT: G[max(i for i in ini if i <= int(re.match(r"\d+", k)[0]))].append((k, x))
def let(x):
    x = unicodedata.normalize("NFD", x.lower().replace("ñ", "1")); x = re.sub("[^a-z1]", "", x)
    for a, b in (("h", ""), ("v", "u"), ("b", "u"), ("y", "i"), ("j", "g"), ("x", "s"), ("z", "c"), ("np", "mp"), ("q", "c"), ("rr", "r"), ("ss", "s")): x = x.replace(a, b)
    return x
tot = [0, 0]
for c in C:
    a = let(re.sub(r"\[[^\]]*\]", "", " ".join(re.sub("«[^»]*»", "", x) for k, x in G[int(c[0])] if ",h" not in k)).replace("VEm", "vem"))
    b = let(re.sub(r"\[[^\]]*\]", "", re.sub(r"\*[^*]*\*", "", c[6])))
    m = sum(q.size for q in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks()); tot[0] += 2*m; tot[1] += len(a)+len(b)
    print(f"f. {c[1]:<10} clave {len(a):>4} letras, lectura {len(b):>4}; coinciden {2*m/(len(a)+len(b)):.3f}")
print(f"decisiones aplicadas: {n}; cartas: {len(C)}; coincidencia de la lectura con la clave, sin contar ortografía: {tot[0]/tot[1]:.3f}")
# 4. las dos lecturas
CAB = {"es": """# Trece cartas en cifra del cardenal de Aragón, 1675-1677: lectura

Biblioteca Nacional de España, Mss/2043. Lectura del 2026-12-29, mirando el visor de la Biblioteca. **Es un borrador de un solo lector: falta que lo revise una persona experta.** [In English](lectura_trece_cartas_1675_1677.en.md) · [Los cuatro papeles y las otras dos cartas](lectura_cartas_aragon_1675.md) · [Portada](README.es.md)

## En pocas palabras

Hemos recorrido el tomo entero. Casi todas sus cartas en cifra llevan la solución de la época al margen o tienen una copia en claro en otra hoja. Estas trece no: no les hemos encontrado copia. Once son del cardenal Pascual de Aragón a su hermano D. Pedro; las otras dos se las cruzan el cardenal y el duque de Segorbe.

- **Diciembre de 1675 a marzo de 1676.** El miedo a que vuelva Valenzuela, el favorito de la reina madre. Qué hará Medinaceli. Con quién casar al Rey.
- **Marzo de 1677.** Don Juan José de Austria ya gobierna. La reina madre está en Aranjuez y no quiere ver en qué situación ha quedado. El cardenal se queja de que lo usan «como correo» y no quiere ir con el Rey a Aragón.

## Qué está comprobado y qué no

- **Comprobado.** La clave se cerró antes, con otras hojas del tomo, y aquí no se ha cambiado ningún valor. Lo que da se parece al castellano: en una medida hecha con el *Quijote*, estas cartas sacan −2,16 y el propio *Quijote* −2,08. La mejor de 1.000 claves barajadas se queda en −3,44 (`analisis/control_trece_cartas.py`).
- **Comprobado, palabra por palabra.** De 1.547 palabras, 1.351 (87,3 %) salen enteras de los signos, sin suplir ni corregir nada. A la mayoría de las demás las corta el pliegue; 53 llevan algún signo dudoso. Se ven en la [lectura estricta](analisis/lectura_estricta_trece.md), con la ortografía de la cifra.
- **Inferido.** Lo que va entre corchetes [ ] lo tapa el pliegue del tomo y se completa por el sentido. «(?)» marca una lectura insegura; «[…]», lo que no hemos podido completar.
- **Inferido.** Los números 291, 296, 361, 396, 616, 621 y quizá 916 (de forma dudosa) no valen nada, como otros de tres cifras ya conocidos.
- **NO VERIFICADO.** Copió los signos un solo lector que ya conocía la clave. En esta mano se parecen mucho `ga` y `ya` (na, la), `ge` y `ye` (ne, le) y `go` y `yo` (no, lo); donde la forma no bastaba, decidió el sentido. No hay copia de la época con que compararla.
- **Sin hacer.** Lo que va en claro solo se ha copiado en parte: aparece en cursiva y a veces resumido. Las posdatas están casi todas sin copiar.

**Lecturas anteriores.** Del **f. 660r** ya había una casi completa: la publicó Cyphersolver el 27 de diciembre de 2026, con nuestra clave ([lectura 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md), para Brice Dudout). La nuestra coincide con ella y añade lo que allí quedaba abierto. De las otras doce no hemos encontrado ninguna lectura anterior. No hemos podido consultar la biografía del cardenal escrita por Estenaga ni los libros de Maura, que podrían citar alguna.

La ortografía, la puntuación y los acentos son modernos. Debajo de cada carta, plegado, está lo que da la clave renglón a renglón.

""", "en": """# Thirteen letters in cipher of the Cardinal of Aragón, 1675-1677: a reading

Biblioteca Nacional de España, Mss/2043. Read on 2026-12-29 in the library's viewer. **This is a draft by a single reader: it still needs review by an expert.** [En español](lectura_trece_cartas_1675_1677.md) · [The four papers and the other two letters](lectura_cartas_aragon_1675.en.md) · [Front page](README.md)

## In a few words

We have gone through the whole volume. Almost all its cipher letters carry a solution of the period in the margin, or have a clear copy on another leaf. These thirteen do not: we have found no copy of them. Eleven are from Cardinal Pascual de Aragón to his brother Don Pedro; the other two passed between the cardinal and the Duke of Segorbe.

- **December 1675 to March 1676.** The fear that Valenzuela, the Queen Mother's favourite, may return. What Medinaceli will do. Whom the King should marry.
- **March 1677.** Don Juan José de Austria now governs. The Queen Mother is at Aranjuez and will not see where she has been left. The cardinal complains that he is used “as a courier” and does not want to go to Aragon with the King.

## What is checked and what is not

- **Checked.** The key was closed earlier, with other leaves of the volume, and no value has been changed here. What it gives looks like Spanish: on a measure made with *Don Quixote*, these letters score −2.16 and *Don Quixote* itself −2.08. The best of 1,000 shuffled keys stays at −3.44 (`analisis/control_trece_cartas.py`).
- **Checked, word by word.** Of 1,547 words, 1,351 (87.3%) come whole from the signs, with nothing supplied or corrected. The fold cuts most of the others; 53 have a doubtful sign. They can be seen in the [strict reading](analisis/lectura_estricta_trece.md), in the spelling of the cipher.
- **Inferred.** What stands in square brackets [ ] is hidden by the fold of the volume and completed from the sense. “(?)” marks an uncertain reading; “[…]”, what we could not complete.
- **Inferred.** The numbers 291, 296, 361, 396, 616, 621 and perhaps 916 (its shape is doubtful) mean nothing, like other three-figure numbers already known.
- **NOT VERIFIED.** The signs were copied by a single reader who already knew the key. In this hand `ga` and `ya` (na, la), `ge` and `ye` (ne, le), and `go` and `yo` (no, lo) look very much alike; where the shape was not enough, the sense decided. There is no copy of the period to compare it with.
- **Not done.** The parts in clear have been copied only in part: they are in italics, and sometimes summarised. The postscripts are almost all uncopied.

**Earlier readings.** For **f. 660r** there was already an almost complete one: Cyphersolver published it on 27 December 2026, made with our key ([reading 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md), for Brice Dudout). Ours agrees with it and adds what was left open there. Of the other twelve we have found no earlier reading. We have not been able to consult Estenaga's biography of the cardinal or Maura's books, which might quote some of them.

The translation follows our modernised Spanish text. Below each letter, folded, is what the key gives, line by line.

"""}
TIT = {"es": ("Lo que da la clave, renglón a renglón", "Lo que se lee"), "en": ("What the key gives, line by line (in Spanish)", "Reading")}
for e, f in (("es", "lectura_trece_cartas_1675_1677.md"), ("en", "lectura_trece_cartas_1675_1677.en.md")):
    o = [CAB[e]]
    for i, c in enumerate(C, 1):
        o.append(f"## {i}. {c[2 if e == 'es' else 3]} ({'ff.' if '-' in c[1] else 'f.'} {c[1]})\n\n**{c[4 if e == 'es' else 5].replace(' · ', '. ')}.**\n\n{c[6 if e == 'es' else 7]}\n\n<details><summary>{TIT[e][0]}</summary>\n\n```text\n"+"\n".join(f"{k:<9}{x}" for k, x in G[int(c[0])])+"\n```\n\n</details>\n\n")
    (R/f).write_text("".join(o).rstrip()+"\n", encoding="utf8"); print(f, "escrito")
# 5. el bloque de los README
def bloque(e):
    j = 0 if e == "es" else 1
    f = [f"| {i} | {c[1]} | {c[2+j].split(' · ')[1].split(' (el día')[0].split(' (the day')[0].split(' (inferido por')[0].split(' (inferred from')[0]} | {c[2+j].split(' · ')[0]} | {c[4+j].split(' · ')[0]} |" for i, c in enumerate(C, 1)]
    cab = ("| N.º | Folios | Lugar y fecha | De quién a quién | De qué habla |", "| No. | Folios | Place and date | From whom to whom | What it is about |")[j]
    t = ["| Español | Inglés |" if e == "es" else "| Spanish | English |", "|:---|:---|"]
    for i, c in enumerate(C, 1):
        t.append(f"| **{i}. {c[2]} ({c[1]})** | **{i}. {c[3]} ({c[1]})** |"); a, b = c[6].split("\n\n"), c[7].split("\n\n"); assert len(a) == len(b); t += [f"| {x} | {y} |" for x, y in zip(a, b)]
    return cab+"\n|:---:|:---:|:---:|:---|:---|\n"+"\n".join(f)+f"\n\n<details>\n<summary><b>{('Las trece cartas enteras, en español y en inglés', 'The thirteen letters in full, in Spanish and English')[j]}</b></summary>\n\n"+"\n".join(t)+"\n\n</details>\n"
for e, f in (("es", "README.es.md"), ("en", "README.md")):
    p = R/f; x = p.read_text(encoding="utf8"); a, b = "<!-- trece -->", "<!-- /trece -->"
    if x.count(a) != 1: print(f, "sin marcas <!-- trece -->"); continue
    p.write_text(x[:x.index(a)+len(a)]+"\n"+bloque(e)+"\n"+x[x.index(b):], encoding="utf8"); print(f, "escrito")
