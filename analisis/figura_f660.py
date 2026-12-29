"""Figura de la tercera tanda: los cuatro primeros renglones del f. 660r con el valor de cada signo debajo. La posición de cada signo se midió a ojo en la foto.
Uso: python3 -I analisis/figura_f660.py ."""
import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf', 27)
s = importlib.util.spec_from_file_location("v3", R/"analisis/tabla_1675_v3.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
TR = dict(l.split(" | ") for l in (R/"resultados/trece_cartas_transcripcion_v2.txt").read_text(encoding="utf8").splitlines() if l[0] != "#")
im = Image.open(R/'datos/derivados/img663.jpeg').convert('RGB'); X0, ANCHO = 1280, 965   # la página 660r, sin el margen
L = [(1, 250, "148 210 265 320 368 417 473 523 572 618 663 712 770 837 908 945 995"), (2, 335, "135 200 257 310 365 428 493 548 602 660 714 785 845 903 948 1005"),
     (3, 420, "127 177 236 283 333 400 468 533 580 655 712 768 828 883 945 1000"), (4, 508, "128 188 224 277 325 370 448 505 556 612 677 750 838 880 960")]
K = 1.25; W = int(ANCHO*K); M = Image.new('RGB', (W, 0)); tiras = []
for n, y, xs in L:
    sg, xs = TR[f"660r,{n}"].split(), [int(x)+1200-X0 for x in xs.split()]; assert len(sg) == len(xs), (n, len(sg), len(xs))
    c = im.crop((X0, y-46, X0+ANCHO, y+50)).resize((W, int(96*K)), Image.LANCZOS); t = Image.new('RGB', (W, c.height+44), 'white'); t.paste(c, (0, 0)); d = ImageDraw.Draw(t)
    for q, x in zip(sg, xs): d.text((x*K, c.height+20), {"278": "V.Em."}.get(q, v.TABLA[q.rstrip("?")]), fill=(190, 20, 20), font=F, anchor='mm')
    tiras.append(t)
M = Image.new('RGB', (W, sum(t.height for t in tiras)+12*(len(tiras)-1)), 'white'); y = 0
for t in tiras: M.paste(t, (0, y)); y += t.height+12
M.save(R/'docs/img/f660.jpg', quality=88); print(M.size)
