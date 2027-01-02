# Makine modellerinin ortak parçaları
from yapi import *
from kur import E as _E
UST, ALT = -1, 1                       # film merdanenin üstünden / altından (+x yönünde akarken)
BEYAZ, ACIK, GRI, ANT, KOYU = 0xe8e9e5, 0xcfd3d4, 0x9aa1a5, 0x4b5156, 0x2b2f33
MAVI, LACI, KIRMIZI, SARI, YESIL, TURKUAZ, TURUNCU, BORDO = 0x1d55a5, 0x17305e, 0xb01c1c, 0xf0b010, 0x1f8a4c, 0x12757a, 0xd9601a, 0x7a1f2b
MUREKKEP = [0xf2f2ee, 0xf0c010, 0xd61f6a, 0x1596c8, 0x141414, 0xe8690c, 0xae1016, 0x2b8a3e, 0x6a3a18, 0xcfd3cc]

def rulolar(y, L, g, yatak=True):  # L: (x, z, r, yon, tur)
    for a in L: y.merdane(a[0], a[5] if len(a) > 5 else 0, a[1], a[2], g, a[4], a[3], yatak, max(.014, min(.045, a[2] * .38)))
    return [(a[0], a[1], a[2], a[3]) for a in L]
def levha2(y, P, f, renk, t=.05, pah=.008):  # iki yan levha
    for s in (-1, 1): y.lev(P, s * f - t / 2, s * f + t / 2, renk, pah=pah)
def sehpa(y, x, z, r, g, tur, yon, renk=ANT, taraf=1, motor=True, kat=True, taban=True, geni=.62):
    """Bobin sehpası: iki A ayak, şişmeli mil, emniyet yatağı, tahrik/fren."""
    f = g / 2 + .22
    for s in (-1, 1):
        y.lev([(x - geni, 0), (x + geni, 0), (x + geni, .12), (x + .17, z - .18), (x + .17, z + .10), (x + .10, z + .17), (x - .10, z + .17), (x - .17, z + .10), (x - .17, z - .18), (x - geni, .12)], s * f - .05, s * f + .05, renk, pah=.01)
        y.sil(x, s * f, z, .095, .15, 'y', KOYU, 'boya', 24, ort=True); [y.civata(x + math.cos(a) * .125, s * f - s * .0 - .058, z + math.sin(a) * .125 if False else z + math.sin(a) * .125, .008, 'y') for a in (.78, 2.35, 3.93, 5.5)]
        y.sil(x, s * (f + .085), z, .06, .05, 'y', SARI if s * taraf < 0 else 'celik', 'boya' if s * taraf < 0 else 'celik', 18, ort=True)
    y.boru([(x - geni + .12, -f, .16), (x - geni + .12, f, .16)], .045, renk, 'boya', 12); y.boru([(x + geni - .12, -f, .16), (x + geni - .12, f, .16)], .045, renk, 'boya', 12)
    if taban: y.kutu(x - geni - .08, x + geni + .08, -f - .12, f + .12, 0, .035, KOYU, pah=.004)
    y.merdane(x, 0, z, r, g - .02, tur, yon, False, .038)
    if motor:
        q = taraf * (f + .16); y.k(x, q, z - .32, .30, .20, .42, 'gri', pah=.02); y.motor(x + .02, q + taraf * .28, max(.04, z - .36), .30, '-y' if taraf > 0 else 'y')
    if kat: y.kat(x, 0, geni * 2, 2 * f + .5, 0, z + .3)
def kabin(y, x0, x1, y0, y1, z0, z1, renk=BEYAZ, on=-1, kapi=2, panjur=True, serit=None, sup=True, kat=True):
    """Sac kabin; kapaklar on yüzünde (on=-1: -y, +1: +y)."""
    y.kutu(x0, x1, y0, y1, z0, z1, renk, pah=.014); w = (x1 - x0) / max(kapi, 1); q = y0 if on < 0 else y1; d = on
    if sup and z0 < .2: y.kutu(x0 + .02, x1 - .02, y0 + .02, y1 - .02, 0, max(z0, .07), KOYU, pah=0)
    for i in range(kapi):
        a, b = x0 + i * w + .012, x0 + (i + 1) * w - .012; y.kutu(a, b, min(q, q + d * .012), max(q, q + d * .012), z0 + .03, z1 - .03, renk, pah=.005)
        kx = b - .05 if i % 2 == 0 and kapi > 1 else a + .05; zz = (z0 + z1) / 2; y.kutu(kx - .014, kx + .014, min(q + d * .012, q + d * .035), max(q + d * .012, q + d * .035), zz - .06, zz + .06, KOYU, 'plastik', pah=.003)
        if panjur and z1 - z0 > .8:
            for k in range(6): y.kutu(a + w * .2, b - w * .2, min(q + d * .012, q + d * .018), max(q + d * .012, q + d * .018), z0 + .10 + k * .028, z0 + .114 + k * .028, KOYU, 'plastik', pah=0)
    if serit is not None: y.kutu(x0 - .003, x1 + .003, y0 - .016, y1 + .016, z1 - .22, z1 - .13, serit, pah=0)
    if kat: y.kat((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, 0 if z0 < .3 else z0, z1)
def konsol(y, x, yy, yon=0, ekran='hat', renk=ACIK, n=1, ust=KOYU):
    """Eğik yüzlü operatör kürsüsü; yüzü -y."""
    y.it((x, yy, 0), (0, 0, yon)); w = .42 * n + .1
    y.kutu(-w, w, -.16, .26, .06, .80, renk, pah=.012); y.kutu(-w + .02, w - .02, -.14, .24, 0, .06, KOYU, pah=0); y.it((0, 0, 0), (0, 0, pi/2)); y.lev([(-.24, .80), (.28, .80), (.28, 1.08), (-.02, 1.08), (-.24, .86)], -w, w, ust, pah=.01); y.cek()
    for k in range(n):
        q = (k - (n - 1) / 2) * .80; y.sil(q, .14, 1.06, .02, .22, 'z', GRI, 'boya', 12); y.kutu(q - .33, q + .33, .08, .125, 1.20, 1.62, KOYU, 'plastik', pah=.008); y.ekranl(ekran if k == 0 else ['gergi', 'kurutma', 'motor'][(k - 1) % 3], q, .0785, 1.41, .60, .375)
    eg = math.atan2(.22, .22); y.it((0, -.13, .97), (-eg, 0, 0))
    for i, c in enumerate((0x1f9a3c, 0xc01a14, 0xe8e8e4, 0x1a4fa8, 0xe0a010, 0xe8e8e4)): y.buton(-w + .14 + i * .075, -.002, -.03, c, i in (0, 1, 3)); 
    [y.sil(-w + .14 + i * .075, -.004, .045, .012, .01, 'y', KOYU, 'plastik', 12) for i in range(5)]; y.acil(w - .12, -.004, 0); y.cek(); y.kat(0, .05, 2 * w, .5, 0, 1.6); y.cek()
def panosira(y, x0, yy, n, yon=0, ekranlar=(1,), ad='PANO', w=.8, h=2.0, d=.5):
    """Elektrik panosu sırası (yüzü -y)."""
    y.it((x0, yy, 0), (0, 0, yon))
    for i in range(n): 
        y.pano(w * i + w / 2, 0, 0, w, h, d, 0, ekran=None); y.yazi(f'{ad} {i+1}', w * i + w / 2, -d / 2 - .006, h - .05, .34, .085, stil='koyu')
        y.yazi('400 V AC', w * i + w * .24, -d / 2 - .006, h - .30, .16, .16, stil='elektrik')
        if i in ekranlar: y.kutu(w * i + w * .2, w * i + w * .8, -d / 2 - .016, -d / 2, 1.32, 1.66, KOYU, 'plastik', pah=.004); y.ekranl('motor', w * i + w / 2, -d / 2 - .0175, 1.49, .44, .275)
        y.it((w * i + w * .24, -d / 2 - .002, 1.12)); y.sil(0, -.012, 0, .034, .014, 'y', SARI, 'plastik', 18); y.kutu(-.008, .008, -.034, -.012, -.030, .030, KIRMIZI, 'plastik', pah=.002); y.cek()
    y.cek()
def ikazk(y, x, yy, z): return y.ikaz(x, yy, z)
def koruma(y, x0, x1, yy, z0, z1, renk=SARI, n=2, kol=True, mal='cam'):
    """Saydam koruma kapağı (çerçeveli), y=sabit düzlem."""
    t = .018; w = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * w + .008, x0 + (i + 1) * w - .008
        for q in ((a, b, z0, z0 + .035), (a, b, z1 - .035, z1), (a, a + .035, z0, z1), (b - .035, b, z0, z1)): y.kutu(q[0], q[1], yy - t, yy + t, q[2], q[3], renk, pah=.003)
        y.yuzey((a + .03, yy, z0 + .03), (b - a - .06, 0, 0), (0, 0, z1 - z0 - .06), 0xdfe9ee, mal, cift=True)
        if kol: y.boru([(b - .06, yy - t, (z0 + z1) / 2 - .07), (b - .06, yy - t - .045, (z0 + z1) / 2 - .07), (b - .06, yy - t - .045, (z0 + z1) / 2 + .07), (b - .06, yy - t, (z0 + z1) / 2 + .07)], .008, KOYU, 'plastik', 7)
        y.kutu(a - .005, a + .05, yy - t - .03, yy - t, z1 - .12, z1 - .04, 0xe0b010, 'plastik', pah=.003)  # kapı anahtarı
def korumax(y, x, y0, y1, z0, z1, renk=SARI, mal='cam'):
    t = .018
    for q in ((y0, y1, z0, z0 + .035), (y0, y1, z1 - .035, z1), (y0, y0 + .035, z0, z1), (y1 - .035, y1, z0, z1)): y.kutu(x - t, x + t, q[0], q[1], q[2], q[3], renk, pah=.003)
    y.yuzey((x, y0 + .03, z0 + .03), (0, y1 - y0 - .06, 0), (0, 0, z1 - z0 - .06), 0xdfe9ee, mal, cift=True)
def platform(y, x0, x1, y0, y1, z, merd=None, kork='gkdb', renk=SARI, ayak=True):
    """Izgara platform; merd: (kenar, konum) 'b'/'d' x uçlarında, 'g'/'k' y uçlarında merdiven."""
    y.kutu(x0, x1, y0, y1, z - .035, z, 0x70767a, 'izgara', pah=0, uv=None); [y.kutu(x0, x1, q - .03, q + .03, z - .17, z - .035, GRI, pah=.004) for q in (y0 + .03, y1 - .03)]; [y.kutu(q - .03, q + .03, y0, y1, z - .17, z - .035, GRI, pah=.004) for q in (x0 + .03, x1 - .03)]
    if ayak: [y.kutu(a - .045, a + .045, b - .045, b + .045, 0, z - .1, GRI, pah=.006) for a in np.linspace(x0 + .06, x1 - .06, max(2, int((x1 - x0) / 2.6) + 1)) for b in (y0 + .06, y1 - .06)]
    mk, mp, mw = (merd + (.8,))[:3] if merd else (None, 0, 0)
    def kenar(k, a, b):
        if k in kork and math.hypot(b[0] - a[0], b[1] - a[1]) > .15: y.korkuluk([a, b], 1.05, renk, z)
    K = {'g': ((x0, y0), (x1, y0)), 'k': ((x0, y1), (x1, y1)), 'b': ((x0, y0), (x0, y1)), 'd': ((x1, y0), (x1, y1))}
    for k, (a, b) in K.items():
        if k == mk:
            if k in 'gk': kenar(k, a, (mp - mw / 2, a[1])); kenar(k, (mp + mw / 2, a[1]), b)
            else: kenar(k, a, (a[0], mp - mw / 2)); kenar(k, (a[0], mp + mw / 2), b)
        else: kenar(k, a, b)
    if merd:
        n = max(3, round(z / .2)); L = z * 1.05; ang = {'b': pi, 'd': 0, 'g': -pi/2, 'k': pi/2}[mk]; o = {'b': (x0, mp), 'd': (x1, mp), 'g': (mp, y0), 'k': (mp, y1)}[mk]
        y.it((*o, 0), (0, 0, ang))
        for i in range(1, n): h = z - z * i / n; a = L * i / n; y.kutu(a - .02, a + L / n + .01, -mw / 2 + .03, mw / 2 - .03, h - .03, h, 0x5b6165, 'izgara', pah=0)
        for s in (-1, 1):
            q = s * mw / 2; y.lev([(0, z), (0, z - .22), (L - .05, 0), (L + .18, 0)], q - .015, q + .015, GRI, pah=.002); y.boru([(.02, q, z + 1.0), (L + .05, q, 1.0), (L + .05, q, .02)], .021, renk, 'boya', 10); y.boru([(.02, q, z + 1.0), (.02, q, z)], .019, renk, 'boya', 8); y.boru([(L * .5, q, z / 2 + 1.0), (L * .5, q, z / 2)], .016, renk, 'boya', 8)
        a = y.dunya((0, -mw / 2, 0)); b = y.dunya((L, mw / 2, 0)); y.meta.setdefault('rampa2', []).append([round(float(v), 3) for v in (*y.dunya((0, 0, 0))[:2], *y.dunya((L, 0, 0))[:2])] + [mw, z]); y.cek()
    a = y.dunya((x0, y0, 0)); b = y.dunya((x1, y1, 0)); y.meta.setdefault('platform', []).append([round(float(min(a[0], b[0])), 3), round(float(min(a[1], b[1])), 3), round(float(max(a[0], b[0])), 3), round(float(max(a[1], b[1])), 3), z])
def ekstruder(y, x, yy, z, L, r=.13, yon=0, renk=MAVI, huni=True, bolge=5, motor=1.0, kapak=0xb9bec1, ad=None, fan=True):
    """Ekstruder: +x yönünde eriyik verir. x = kovan başı; motor ve redüktör arkada. z = kovan ekseni."""
    y.it((x, yy, 0), (0, 0, yon)); R = r * 1.75
    y.kutu(-1.75 * motor, L * .96, -.42 * motor, .42 * motor, 0, .12, KOYU, pah=.01); y.kutu(-1.7 * motor, L * .9, -.34 * motor, .34 * motor, .12, z - R - .10, renk, pah=.02)
    y.lev([(-.95 * motor, z - R - .10), (.0, z - R - .10), (.0, z + R * 1.05), (-.10, z + R * 1.3), (-.82 * motor, z + R * 1.3), (-.95 * motor, z + R * .9)], -.33 * motor, .33 * motor, renk, pah=.02); y.sil(-.03, 0, z, R * 1.1, .10, 'x', KOYU, 'boya', 28)
    y.motor(-1.45 * motor, 0, z - R - .10, .72 * motor, 'x', renk=renk); y.sil(-.98 * motor, 0, z - R * .0, .09, .2, 'x', 'sari', 'boya', 16)
    y.sil(0.05, 0, z, r * .8, L, 'x', 'celik', 'celik', 24); w = (L - .55) / bolge
    for i in range(bolge):
        a = .50 + i * w; y.sil(a + .01, 0, z, R, w - .03, 'x', kapak, 'celik', 28, pah=.01); y.kutu(a + w * .3, a + w * .7, -.05, .05, z + R - .01, z + R + .05, KOYU, pah=.006); y.kablo([(a + w * .5, 0, z + R + .05), (a + w * .5, .06, z + R + .13), (a + w * .5, .30, z + R + .10), (a + w * .5, .34, z - R - .05)], .009, 'turuncu')
        if fan: y.sil(a + w * .5, 0, z - R - .16, R * .62, .14, 'z', ANT, 'boya', 18); y.k(a + w * .5, 0, z - R - .24, R * 1.0, R * 1.0, .08, KOYU, pah=.01)
        y.sil(a + w * .25, -R * .98, z, .007, .05, 'y', 'pirinc', 'celik', 8)
    if huni:
        y.k(.30, 0, z + r * .6, .22, .22, .25, GRI, pah=.01); y.torna(.30, 0, z + r * .6 + .25, [(.07, 0), (.08, .02), (.30, .42), (.30, .78), (.28, .82), (.0, .84)], 'z', 0xc9ced0, 'krom', 30); y.kutu(.30 - .055, .30 + .055, -.305, -.29, z + r * .6 + .48, z + r * .6 + .95, 0xbfe3f0, 'cam2', pah=0)
        y.boru([(.30, .0, z + r * .6 + 1.08), (.30, .0, z + r * .6 + 1.45), (.30, .9, z + r * .6 + 1.7)], .035, 0xbfd8df, 'cam2', 10)
    y.kat(L / 2 - .9 * motor, 0, L + 1.8 * motor, .9 * motor, 0, z + R)
    if ad: y.yazi(ad, L * .3, -.345 * motor, (z - R) * .55, .34, .11, stil='koyu')
    y.cek()
def boruh(y, P, r, renk=GRI, mal='boya', flans=True):
    y.boru(P, r, renk, mal, 16)
    if flans:
        for a, b in zip(P[:-1], P[1:]):
            a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d)
            if L < 1.2: continue
            e = 'xyz'[int(np.argmax(np.abs(d)))]; n = int(L / 2.4)
            for k in range(1, n + 1): p = a + d * k / (n + 1); y.sil(*p, r * 1.5, .03, e, renk, mal, 18, ort=True)
def servo(y, x, yy, z, yon='y', b=.10):
    e = {'y': 1, '-y': -1}[yon]; y.k(x, yy + e * b * .8, z - b * .55, b * 1.1, b * 1.6, b * 1.1, KOYU, pah=.008); y.k(x, yy + e * b * 1.9, z - b * .48, b * .95, b * .6, b * .95, 0x1b1d20, pah=.006); y.k(x, yy + e * b * 1.1, z + b * .55, b * .4, b * .9, b * .25, KOYU, pah=.004)
def levha_ad(y, a, b, x, yy, h=3.4, yon=0, w=1.9):
    """Asma makine tabelası: bordo üst, beyaz alt (iki yüzlü)."""
    y.it((x, yy, h), (0, 0, yon)); y.kutu(-w/2, w/2, -.02, .02, -w * .17, w * .17, GRI, pah=.004)
    for q in (0, pi): y.it((0, 0, 0), (0, 0, q)); y.yazi(f'{a}|{b}', 0, -.021, 0, w - .03, w * .34 - .03, stil='tabela'); y.cek()
    [y.boru([(s * w * .42, 0, w * .17), (s * w * .42, 0, 2.4)], .006, 'galvaniz', 'celik', 5) for s in (-1, 1)]; y.cek()
def bobinpalet(y, x, yy, n=(4, 3), r=.13, h=.25, kat=3, tur='bobinB', yon=0, strec=False):
    y.it((x, yy, 0), (0, 0, yon)); y.palet(0, 0)
    for k in range(kat):
        for a in range(n[0]):
            for b in range(n[1]): y.meta['merdane'].append([*[round(float(v), 3) for v in y.dunya((-.6 + (a + .5) * 1.2 / n[0], -.4 + (b + .5) * .8 / n[1], .145 + h / 2 + k * (h + .004)))], r, h, tur, 0, 1])
    if strec: y.kutu(-.62, .62, -.42, .42, .10, .16 + kat * h, 0xdfe9ee, 'cam', pah=.03)
    y.kat(0, 0, 1.25, .85, 0, .15 + kat * h); y.cek()
