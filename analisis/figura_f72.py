"""Figura de la segunda tanda: principio de la cifra del f. 72r y de su copia en claro del f. 75r.
Uso: python3 -I analisis/figura_f72.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf', 30)
a = Image.open(R/'datos/derivados/img74.jpeg').convert('RGB').crop((1270, 150, 2270, 520))   # f. 72r, renglones 1-4
b = Image.open(R/'datos/derivados/img77.jpeg').convert('RGB')
b = b.crop((b.width//2 + 20, 150, b.width//2 + 1120, 470))                                     # f. 75r, renglones 1-4
W = 1100; a = a.resize((W, int(a.height*W/a.width))); b = b.resize((W, int(b.height*W/b.width)))
M = Image.new('RGB', (W, a.height + b.height + 100), 'white'); d = ImageDraw.Draw(M)
d.text((12, 6), 'Cifra, f. 72r', fill=(190, 20, 20), font=F); M.paste(a, (0, 46))
d.text((12, a.height + 54), 'Copia de la época, f. 75r', fill=(190, 20, 20), font=F); M.paste(b, (0, a.height + 96))
(R/'docs/img').mkdir(parents=True, exist_ok=True); M.save(R/'docs/img/f72_y_copia.jpg', quality=88); print(M.size)
