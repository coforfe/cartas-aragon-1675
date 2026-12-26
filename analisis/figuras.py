"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras.py .
Separa los signos de cada renglón por los huecos más anchos y los casa con la transcripción."""
import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); OUT = R/'docs/img'; OUT.mkdir(parents=True, exist_ok=True)
s = importlib.util.spec_from_file_location("t2", R/"analisis/tabla_1675_v2.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
F = lambda n: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf', n); ROJO = (190, 20, 20)
img = lambda n: Image.open(R/f'datos/derivados/img{n}.jpeg').convert('RGB')
X0 = 1100
Y = {'28r': (30, 262, 1196, [(212,185),(293,270),(383,362),(470,452),(567,543),(660,642),(755,745),(855,845),(950,940),(1045,1045),(1150,1148),(1245,1243),(1342,1333),(1437,1427),(1528,1512),(1617,1610)]),
     '50r': (52, 222, 1176, [(235,212),(342,312),(450,430),(568,538),(685,660),(795,770),(910,880),(1022,1000),(1135,1120),(1242,1235),(1360,1345),(1470,1450),(1580,1535),(1690,1635)])}
TR = {}
for k in "13":
    for l in (R/f'resultados/transcripcion_v1_papel{k}.txt').read_text().splitlines():
        if l[0] != '#': a, b = l.split(' | '); TR[a] = b.split()
def renglon(f, i, alto=44):
    n, xa, xb, ys = Y[f]; a, b = ys[i-1]; W = xb-xa; m = (b-a)/W
    return img(n).transform((W, 2*alto), Image.AFFINE, (1, 0, X0+xa, m, 1, a-alto), Image.BICUBIC)
def signos(f, i):
    c = renglon(f, i); g = c.convert('L').load(); sg = TR[f'{f},{i}']
    ink = [sum(g[x, y] < 150 for y in range(18, 72)) for x in range(c.width)]
    tr, x = [], 0  # trozos de tinta seguidos
    while x < c.width:
        if ink[x]:
            a = x
            while x < c.width and ink[x]: x += 1
            if sum(ink[a:x]) > 14: tr.append((a, x-1))
        x += 1
    ancho = lambda q: {'2': 24, '6': 16, '7': 14, 'r': 30, 'a': 24, '+': 22, 'o': 14, 'oo': 24, 'o-': 34, 'a+': 32}.get(q, 40 if q[0] == 'g' else 32 if len(q) == 2 else 48)
    INF = 1e18; n, m = len(sg), len(tr); C = [[INF]*(m+1) for _ in range(n+1)]; P = [[0]*(m+1) for _ in range(n+1)]; C[0][0] = 0
    for q in range(1, n+1):
        for e in range(q, m+1):
            for b in range(max(q-1, e-5), e):
                if C[q-1][b] < INF:
                    dentro = sum((tr[z+1][0]-tr[z][1])**1.5 for z in range(b, e-1))
                    v = C[q-1][b] + ((tr[e-1][1]-tr[b][0]+1-ancho(sg[q-1]))/7)**2 + dentro/6
                    if v < C[q][e]: C[q][e], P[q][e] = v, b
    e, S = m, []
    for q in range(n, 0, -1): b = P[q][e]; S.append((sg[q-1], tr[b][0], tr[e-1][1])); e = b
    return c, S[::-1]
def linea(f, i, k=1.75):
    c, S = signos(f, i); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS); D = Image.new('RGB', (c.width, c.height+44), 'white'); D.paste(c, (0, 0)); d = ImageDraw.Draw(D)
    for s_, a, b in S: d.text(((a+b)/2*k, c.height+20), {'281':'V.E.','278':'V.Em.','910':'·'}.get(s_, t.TABLA.get(s_, '?')), fill=ROJO, font=F(27), anchor='mm')
    return D
def junta(nombre, *fs):
    D = Image.new('RGB', (max(f.width for f in fs), sum(f.height for f in fs)+14*(len(fs)-1)), 'white'); y = 0
    for f in fs: D.paste(f, (0, y)); y += f.height+14
    D.save(OUT/nombre, quality=88); print(nombre, D.size)
junta('linea.jpg', linea('28r', 1), linea('28r', 2), linea('28r', 3))
if len(sys.argv) > 2: junta('../../'+sys.argv[2], *[linea(f, i, 1.3) for f in Y for i in range(1, len(Y[f][3])+1)])
# cartilla: solo renglones en que se ha comprobado a ojo que cada signo cae sobre su valor
hay = {}
for f, ls in (('50r', (1, 2, 4, 5, 6, 7, 9, 12, 13, 14)), ('28r', (1, 2, 3, 7, 8, 10, 11))):
    for i in ls:
        c, S = signos(f, i)
        for s_, a, b in S: hay.setdefault(s_, c.crop((max(0, a-5), 8, min(c.width, b+6), 86)))
v = lambda q: {'281': 'V. E.', '278': 'V. Em.', 'r': 'u, v', 'cu': 'h, bu'}.get(q, t.TABLA[q])
S = [q for q in "16 13 20 7 19 14 12 cu 10 11 a+ 9 a o- 6 2 oo y + o r 15 18".split()+"21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 ga ge gi go gu go~ ta te ti to tu ca ce ci co da de di du ya yo yu 45 281 278".split() if q in hay]
L, col = 118, 11; D = Image.new('RGB', (L*col, (L+34)*-(-len(S)//col)), 'white'); d = ImageDraw.Draw(D)
for n, q in enumerate(S):
    x, y = n % col*L, n//col*(L+34); c = hay[q]; k = min((L-10)/c.width, (L-10)/c.height, 1.9); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS)
    D.paste(c, (x+(L-c.width)//2, y+(L-c.height)//2)); d.rectangle((x+2, y+2, x+L-3, y+L-3), outline=(200, 200, 200)); d.text((x+L/2, y+L+14), v(q), fill=ROJO, font=F(24), anchor='mm')
D.save(OUT/'cartilla.jpg', quality=90); print('cartilla.jpg', D.size, len(S))
# el papel en cifra (f. 28r) y su copia en claro (f. 29r)
a = img(30).crop((1180, 40, 2330, 960)); b = img(31).crop((1180, 40, 2330, 960)); d = ImageDraw.Draw(a); d.rectangle((1360-1180, 160-40, 2310-1180, 250-40), outline=(200, 20, 20), width=4)
d = ImageDraw.Draw(b); d.rectangle((1290-1180, 225-40, 2010-1180, 330-40), outline=(200, 20, 20), width=4)
junta('cifra_y_copia.jpg', a, b)
