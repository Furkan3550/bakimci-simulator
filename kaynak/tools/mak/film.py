from ortak import *
def _kalip(y, x, z, w, renk=0xa9aeb1, civ=None, yon=1):
    """T kalıp: gövde, üstte ayar cıvataları, altta ağız."""
    y.kutu(x - .17, x + .17, -w/2, w/2, z + .16, z + .52, renk, 'celik', pah=.01); y.lev([(x - .17, z + .16), (x + .17, z + .16), (x + .035, z), (x - .035, z)], -w/2, w/2, renk, 'celik', pah=.003); y.kutu(x - .22, x + .22, -w/2 - .05, -w/2, z + .05, z + .58, ANT, pah=.008); y.kutu(x - .22, x + .22, w/2, w/2 + .05, z + .05, z + .58, ANT, pah=.008)
    n = civ or int(w / .09)
    for i in range(n): q = -w/2 + .05 + (w - .1) * i / (n - 1); y.sil(x + yon * .17, q, z + .22, .011, .07, 'x' if yon > 0 else '-x' if False else 'x', 'celik', 'celik', 6); y.kablo([(x + yon * .245, q, z + .22), (x + yon * .30, q, z + .34), (x + yon * .2, q, z + .56)], .004, 'turuncu') if i % 2 == 0 else None
    y.sil(x, 0, z + .52, .085, .22, 'z', renk, 'celik', 22)
def _elek(y, x, yy, z, renk=ANT):
    y.kutu(x - .22, x + .22, yy - .26, yy + .26, z - .24, z + .24, 0xa9aeb1, 'celik', pah=.015); y.sil(x, yy - .48, z + .09, .075, .96, 'y', 'krom', 'krom', 22); y.sil(x, yy - .48, z - .09, .075, .96, 'y', 'krom', 'krom', 22); y.kutu(x - .16, x + .16, yy + .34, yy + .62, z - .18, z + .18, MAVI, pah=.012); y.manometre(x + .12, yy - .28, z + .34); y.kutu(x - .12, x + .12, yy - .1, yy + .1, 0, z - .24, renk, pah=.01)
def _dozaj(y, x, yy, z, n=4, renk=BEYAZ):  # gravimetrik dozaj istasyonu
    for i in range(n):
        a = 2 * pi * i / n + .4; cx, cy = x + math.cos(a) * .42, yy + math.sin(a) * .42; y.torna(cx, cy, z + .35, [(.05, 0), (.27, .38), (.27, .95), (.0, 1.0)], 'z', 0xc9ced0, 'krom', 24); y.sil(cx, cy, z + 1.32, .05, .22, 'z', 0xbfd8df, 'cam2', 12); y.boru([(cx, cy, z + 1.5), (cx, cy, z + 2.1), (x - 1.0, cy + .3, z + 2.3)], .035, 0xbfd8df, 'cam2', 10)
    y.sil(x, yy, z + .05, .55, .32, 'z', renk, 'boya', 30); y.torna(x, yy, z - .30, [(.08, 0), (.30, .30), (.30, .36)], 'z', 0xc9ced0, 'krom', 26)
# ---------------- BOPP HATTI ----------------
def bopp(y):
    BE = 0xe9ebec; AK = 0x17497f; OR = 0xd9dde0; y.it((-27.5, 0, 0))
    # hammadde + ekstruderler
    platform(y, -1.2, 4.4, -2.9, 2.9, 3.7, ('b', 0)); _dozaj(y, 3.3, 0, 4.1, 4); _dozaj(y, 2.1, -2.0, 4.1, 2); _dozaj(y, 2.1, 2.0, 4.1, 2)
    ekstruder(y, 3.0, 0, 1.45, 4.3, .17, 0, AK, False, 7, 1.45, ad='ANA EKSTRUDER'); y.boru([(3.3, 0, 3.8), (3.3, 0, 1.7)], .09, 0xc9ced0, 'krom', 16)
    for s in (-1, 1): ekstruder(y, 2.9, s * 2.05, 1.25, 2.7, .09, -s * .27, AK, False, 5, .85, ad='KOEKSTRUDER'); y.boru([(2.1, s * 2.0, 3.8), (2.95, s * 2.1, 2.6), (3.15, s * 2.0, 1.4)], .06, 0xc9ced0, 'krom', 14)
    _elek(y, 7.55, 0, 1.45); y.sil(7.75, 0, 1.45, .07, .9, 'x', 0xa9aeb1, 'celik', 20); [y.boru([(5.5, s * 1.35, 1.25), (6.6, s * 1.05, 1.5), (8.3, s * .5, 2.2), (8.75, s * .12, 2.55)], .05, 0xa9aeb1, 'celik', 14) for s in (-1, 1)]
    y.boru([(8.6, 0, 1.45), (8.75, 0, 1.5), (8.8, 0, 2.5)], .065, 0xa9aeb1, 'celik', 16); _kalip(y, 8.8, 2.02, 1.75, yon=-1)
    y.kutu(8.45, 8.55, -1.15, 1.15, 2.5, 2.62, ANT, pah=.008); [y.kutu(8.42, 8.62, s * 1.12 - .06, s * 1.12 + .06, 0, 2.62, ANT, pah=.01) for s in (-1, 1)]
    # döküm merdanesi + su havuzu + hava bıçağı
    R = .92; cx, cz = 9.25, 1.16; y.merdane(cx, 0, cz, R, 1.95, 'krom', UST, False, .09); y.kutu(cx - 1.35, cx + 1.45, -1.25, 1.25, .0, .10, GRI, pah=.01)
    for q in ((cx - 1.35, cx + 1.45, -1.25, -1.21), (cx - 1.35, cx + 1.45, 1.21, 1.25)): y.kutu(q[0], q[1], q[2], q[3], .1, .88, 0xc4cacd, 'celik', pah=.006)
    for q in (cx - 1.35, cx + 1.41): y.kutu(q, q + .04, -1.25, 1.25, .1, .88, 0xc4cacd, 'celik', pah=.006)
    y.ekle('sivi', [(cx - 1.3, -1.2, .80), (cx + 1.4, -1.2, .80), (cx + 1.4, 1.2, .80), (cx - 1.3, 1.2, .80)], [(0, 0, 1)] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)], C(0x5f9fb5)); [y.kutu(cx - .16, cx + .16, s * 1.12 - .06, s * 1.12 + .06, .88, cz + .16, ANT, pah=.012) for s in (-1, 1)]; y.motor(cx, 1.75, cz - .55, .46, '-y', renk=AK)
    y.lev([(8.16, 1.98), (8.38, 1.86), (8.42, 1.92), (8.24, 2.16), (8.10, 2.16)], -.92, .92, 0xb9c4cc, 'celik', pah=.003); y.boru([(8.16, -1.1, 2.1), (8.16, 1.1, 2.1), (8.16, 1.6, 2.1), (7.6, 1.9, 2.1)], .07, 'galvaniz', 'galvaniz', 14)
    # eriyik perdesi, döküm levha -> MDO
    M = [(8.80, 2.02, .002, UST), (cx, cz, R, UST), (10.55, .42, .09, ALT), (10.95, 1.9, .09, UST)]
    for a in M[2:]: y.merdane(a[0], 0, a[1], a[2], 1.75, 'krom', a[3], True, .03)
    x0 = 11.7; ro = []
    for i in range(7): ro.append((x0 + i * .34, 1.42 if i % 2 else .92, .165, UST if i % 2 else ALT))
    ro += [(x0 + 2.52, .98, .11, ALT), (x0 + 2.80, 1.16, .11, UST), (x0 + 3.10, .92, .165, ALT), (x0 + 3.44, 1.42, .165, UST), (x0 + 3.78, .92, .165, ALT), (x0 + 4.3, 1.55, .08, UST), (16.9, 1.50, .08, UST)]
    for a in ro: y.merdane(a[0], 0, a[1], a[2], 1.75, 'krom' if a[2] > .1 else 'celik', a[3], True, .04)
    y.film('bopp1', M + ro + [(17.6, 1.50, .002, UST)], [(0, 7), (9, 0)], 0, 1.55)
    for q in (x0 + 2.52, x0 + 2.80): y.merdane(q - .0, 0, (.98 - .175) if q < x0 + 2.6 else (1.16 + .175), .06, 1.7, 'epdm', UST, False, .02)
    for s in (-1, 1):
        q = s * 1.08; y.kutu(x0 - .35, x0 + 4.05, q - .06, q + .06, .0, .55, BE, pah=.012); y.kutu(x0 - .35, x0 + 4.05, q - .06, q + .06, 1.85, 2.25, BE, pah=.012); [y.kutu(a - .09, a + .09, q - .06, q + .06, .5, 1.9, BE, pah=.01) for a in (x0 - .26, x0 + 2.24, x0 + 3.96)]; y.kutu(x0 - .36, x0 + 4.06, s * 1.145 - .002, s * 1.145 + .002, 2.02, 2.14, AK, pah=0)
        [y.kutu(a - .07, a + .07, s * .97 - .04, s * .97 + .04, z - .08, z + .08, ANT, pah=.008) for a, z, r, _ in ro[:12]]
    y.yazi('MDO  BOYUNA GERME', x0 + 1.85, -1.149, 2.08, 1.5, .11, stil='mavi'); koruma(y, x0 - .15, x0 + 2.15, -1.17, .56, 1.84, n=2); koruma(y, x0 + 2.33, x0 + 3.87, -1.17, .56, 1.84, n=1)
    for i in range(6): boruh(y, [(x0 + .3 + i * .62, 1.15, 1.1), (x0 + .3 + i * .62, 1.45, 1.1), (x0 + .3 + i * .62, 1.45, .35)], .028, 0xb03428 if i < 4 else 0x2f6fb0)
    y.boru([(x0 - .2, 1.55, .3), (x0 + 4.2, 1.55, .3)], .06, 'galvaniz', 'galvaniz', 14)
    for i in range(5): y.motor(x0 + .35 + i * .8, 1.95, .05, .32, '-y', renk=AK)
    # TDO (enine germe) fırını
    X0, X1 = 18.9, 41.5; W = 3.55
    def yw(x):  # zincir yarı açıklığı
        a = [(17.6, .80), (23.6, .80), (30.2, 2.62), (34.0, 2.62), (X1 + 1.0, 2.58)]; return float(np.interp(x, [q[0] for q in a], [q[1] for q in a]))
    xs = [17.6, 18.9, 21, 23.6, 24.8, 26, 27.2, 28.4, 29.6, 30.2, 32, 34, 37, 40, X1, 42.3]; y.meta['ek'].setdefault('filmg', []).append(dict(ad='bopp', st=0, p=[round(float(v), 3) for x in xs for v in (y.dunya((x, 0, 1.5))[0], 1.5, 2 * yw(x))]))
    for s in (-1, 1):  # zincir rayları + klipsler
        for a, b in zip(xs[:-1], xs[1:]):
            p, q = np.array((a, s * (yw(a) + .09))), np.array((b, s * (yw(b) + .09))); L = np.linalg.norm(q - p); y.it((*p, 1.5), (0, 0, math.atan2(*(q - p)[::-1]))); y.kutu(0, L, -.05, .05, -.10, -.02, ANT, 'celik', pah=.003); n = max(1, int(L / .16)); [y.kutu(L * (k + .1) / n, L * (k + .85) / n, -.045, .05, -.02, .045, 0xb9bec1, 'celik', pah=0) for k in range(n)]; y.cek()
        for xx in (17.6, 42.3): y.sil(xx, s * (yw(xx) + .32), 1.36, .30, .09, 'z', GRI, 'celik', 30); y.sil(xx, s * (yw(xx) + .32), 0, .07, 1.36, 'z', ANT, 'boya', 16)
        y.motor(42.3, s * (yw(42.3) + .32), .0, .60, 'x', renk=AK)
    for i, (a, b, t, st) in enumerate(((X0, 23.4, 'ÖN ISITMA 165 °C', 'turuncu'), (23.4, 30.4, 'ENİNE GERME 158 °C', 'kirmizi'), (30.4, 36.0, 'SABİTLEME 168 °C', 'turuncu'), (36.0, X1, 'SOĞUTMA 60 °C', 'mavi'))):
        for s in (-1, 1):
            n = max(1, round((b - a) / 2.3)); w = (b - a) / n
            for k in range(n):
                u, v = a + k * w + .03, a + (k + 1) * w - .03; q = s * W; y.kutu(u, v, q - .09, q + .09, .30, .82, OR, pah=.02); y.kutu(u, v, q - .09, q + .09, 1.92, 2.75, OR, pah=.02); [y.kutu(p, p + .22, q - .09, q + .09, .82, 1.92, OR, pah=.01) for p in (u, v - .22)]; y.yuzey((u + .22, q, .82), (v - u - .44, 0, 0), (0, 0, 1.10), 0x9fb4bc, 'cam3', cift=True); y.boru([(v - .32, q + s * .09, 1.05), (v - .32, q + s * .15, 1.05), (v - .32, q + s * .15, 1.35), (v - .32, q + s * .09, 1.35)], .012, KOYU, 'plastik', 7)
            y.yazi(t, (a + b) / 2, s * (W + .094), 2.35, 2.3, .24, 0 if s < 0 else pi, st)
        # çatı: kaba kanallar; ortası açık bölge görünür
        for s in (-1, 1): y.kutu(a + .03, b - .03, min(s * W, s * 2.0), max(s * W, s * 2.0), 2.75, 2.92, OR, pah=.01)
        y.yuzey((a + .03, -2.0, 2.86), (b - a - .06, 0, 0), (0, 4.0, 0), 0x9fb4bc, 'cam', cift=True); [y.kutu(q - .05, q + .05, -2.0, 2.0, 2.78, 2.92, GRI, pah=.004) for q in np.linspace(a + .1, b - .1, 4)]
        for k in range(max(1, round((b - a) / 3.4))):
            q = a + 1.4 + k * 3.2
            for s in (-1, 1): y.k(q, s * 2.8, 2.92, 1.1, .95, .62, 0xc6cbcd, pah=.02); y.motor(q + .8, s * 2.8, 2.95, .34, '-x', renk=AK); y.boru([(q, s * 2.8, 3.5), (q, s * 2.8, 4.2)], .20, 'galvaniz', 'galvaniz', 18)
            for s in (-1, 1): y.kutu(q - .5, q + .5, -yw(q) * .95, yw(q) * .95, 1.74, 1.90, 0xaab1b5, 'celik', pah=.006) if s > 0 else y.kutu(q - .5, q + .5, -yw(q) * .95, yw(q) * .95, 1.06, 1.22, 0xaab1b5, 'celik', pah=.006)
    for s in (-1, 1): y.boru([(20.3, s * 2.8, 4.2), (39.8, s * 2.8, 4.2)], .26, 'galvaniz', 'galvaniz', 22)
    y.kutu(X0, X1, -W + .1, W - .1, 0, .28, ANT, pah=.01); y.yazi('TDO  ENİNE GERME FIRINI', 30, -W - .097, 2.62, 3.4, .22, stil='koyu'); y.kat((X0 + X1) / 2, 0, X1 - X0, 2 * W + .2, 0, 3)
    # çekme standı: kenar kesme, kalınlık ölçer, korona
    G = 5.5; Q = [(42.3, 1.5, .002, UST), (43.2, 1.45, .09, UST), (43.7, .62, .14, ALT), (44.5, 2.35, .11, UST), (46.1, 2.35, .11, UST), (46.6, 1.1, .20, ALT), (47.3, 2.2, .11, UST), (47.9, .7, .11, ALT), (48.5, 1.9, .11, UST), (49.25, 1.52, .15, ALT), (50.35, 1.28, .58, UST)]
    for i, a in enumerate(Q[1:-1], 1): y.merdane(a[0], 0, a[1], a[2], G, 'krom' if i in (2, 5) else 'epdm' if i == 9 else 'aluminyum', a[3], True, .05)
    y.film('bopp2', Q, [(0, 0)], 0, 5.12)
    for s in (-1, 1): q = s * 2.95; [y.kutu(a, b, q - .07, q + .07, c, d, BE, pah=.012) for a, b, c, d in ((43.0, 43.4, 0, 2.6), (44.35, 44.65, 0, 2.6), (45.95, 46.75, 0, 2.6), (47.15, 47.45, 0, 2.6), (48.35, 48.65, 0, 2.6), (43.0, 48.65, 2.5, 2.8), (43.0, 48.65, 0, .25))]; y.kutu(42.99, 48.66, s * 3.022 - .002, s * 3.022 + .002, 2.58, 2.70, AK, pah=0)
    y.kutu(44.9, 45.7, -2.95, 2.95, 2.62, 2.80, 0x3a4046, pah=.01); y.kutu(44.9, 45.7, -2.95, 2.95, 2.05, 2.18, 0x3a4046, pah=.01); [y.kutu(45.0, 45.6, s * 3.1 - .12, s * 3.1 + .12, 0, 2.9, 0x3a4046, pah=.015) for s in (-1, 1)]; y.grup('tarayici', (45.3, 0, 2.4), dict(tip='gidgel', eksen='y', yol=2.3)); y.kutu(45.12, 45.48, -.16, .16, 2.42, 2.64, 0xe0b010, pah=.012); y.kutu(45.12, 45.48, -.16, .16, 2.16, 2.30, 0xe0b010, pah=.012); y.ana(); y.yazi('X-RAY', 45.3, -3.225, 1.8, .4, .16, stil='sari')
    y.kutu(46.25, 46.95, -2.75, 2.75, 1.36, 1.62, 0x8d9497, 'celik', pah=.012); y.boru([(46.6, 2.4, 1.6), (46.6, 2.4, 3.4)], .12, 'galvaniz', 'galvaniz', 16); y.yazi('KORONA|YÜKSEK GERİLİM', 46.6, -3.025, 1.5, .36, .20, stil='uyari')
    # sarıcı taret
    for s in (-1, 1):
        q = s * 3.05; y.lev([(49.6, 0), (53.3, 0), (53.3, .35), (52.1, 1.0), (52.1, 1.6), (51.8, 1.9), (51.2, 1.9), (50.9, 1.6), (50.9, 1.0), (49.6, .35)], q - .09, q + .09, ANT, pah=.014); y.sil(51.5, q, 1.28, .36, .28, 'y', AK, 'boya', 34, ort=True)
        y.lev([(50.15, 1.13), (52.85, 1.13), (52.95, 1.28), (52.85, 1.43), (50.15, 1.43), (50.05, 1.28)], s * 2.88 - .07, s * 2.88 + .07, 0xc6c9c8, pah=.012); [y.sil(a, s * 2.84, 1.28, .12, .2, 'y', KOYU, 'boya', 22, ort=True) for a in (50.35, 52.65)]
        y.lev([(48.9, 1.3), (49.35, 1.38), (49.35, 1.66), (48.9, 1.58)], s * 2.84 - .05, s * 2.84 + .05, AK, pah=.008)
    y.merdane(50.35, 0, 1.28, .58, 5.16, 'bobinS', UST, False, .08); y.merdane(52.65, 0, 1.28, .10, 5.16, 'celik', UST, False, .08); y.kutu(49.6, 53.3, -3.2, 3.2, 0, .04, KOYU, pah=.004); y.motor(51.5, 3.65, .9, .55, '-y', renk=AK)
    for xx in (49.3, 53.8): y.kutu(xx - .04, xx + .04, -3.6, -3.52, 0, 1.9, SARI, pah=.006); y.kutu(xx - .04, xx + .04, 3.52, 3.6, 0, 1.9, SARI, pah=.006)
    y.it((47.0, -4.3, 0)); konsol(y, 0, 0, 0, 'profil', ACIK, 3); y.cek(); y.it((10.5, -2.9, 0)); konsol(y, 0, 0, 0, 'sicaklik', ACIK, 2); y.cek(); panosira(y, 16.0, 5.6, 12, pi, (2, 6, 9), 'BP'); ikazk(y, 48.5, -2.9, 2.8)
    y.kat(6.2, 0, 7.5, 1.0, 0, 1.8); y.kat(9.25, 0, 3.0, 2.6, 0, 2.6); y.kat(x0 + 1.85, 0, 4.8, 2.3, 0, 2.3); y.kat(45.9, 0, 5.9, 6.1, 0, 2.8); y.kat(51.5, 0, 3.9, 6.4, 0, 2); y.kat(17.7, 0, 2.3, 2.3, 0, 1.7); y.kat(42.3, 0, 1.2, 6.2, 0, 1.7)
    N = y.nkt; N('dozaj', 3.3, -.5, 4.9, d=3.4, b=(.3, -1, .15)); N('ekstruder', 5.2, -.3, 1.5, d=2.8, b=(.1, -1, .25)); N('elek', 7.55, -.5, 1.5, d=1.7, b=(-.2, -1, .3)); N('kalip', 8.75, -.8, 2.2, d=2.0, b=(-.55, -1, .25)); N('havabicagi', 8.25, -.8, 2.0, d=1.6, b=(-.7, -1, .2)); N('dokum', cx, -.95, 1.3, d=2.7, b=(.15, -1, .3)); N('mdo', x0 + 2.66, -1.0, 1.1, d=2.2, b=(.1, -1, .15)); N('tdo', 27.0, -3.0, 1.6, d=6.5, b=(-.35, -1, .55)); N('klips', 17.9, -.9, 1.55, d=1.6, b=(-.5, -1, .55)); N('fan', 31.5, -2.8, 3.3, d=4.0, b=(.2, -1, .45)); N('kalinlik', 45.3, -1.6, 2.4, d=3.2, b=(-.15, -1, .15)); N('korona', 46.6, -2.6, 1.5, d=2.2, b=(.1, -1, .2)); N('sarici', 50.9, -3.0, 1.4, d=4.6, b=(.35, -1, .3)); N('temas', 49.25, -2.7, 1.55, d=1.8, b=(-.3, -1, .25)); N('hmi', 47.0, -4.5, 1.35, d=1.8, b=(0, -1, .2)); N('pano', 11.5, 5.3, 1.3, d=3.0, b=(0, -1, .1)); N('koekstruder', 4.1, -1.9, 1.3, d=2.4, b=(-.1, -1, .3))
    y.meta['boy'] = 58; y.cek(); return y
# ---------------- CPP (DÖKÜM FİLM) ----------------
def cpp(y):
    BE = 0xe8eaeb; AK = 0x0f6e6a; G = 2.5; y.it((-6.2, 0, 0))
    for s, L, r in ((0, 3.4, .11), (-1, 2.8, .08), (1, 2.8, .08)): ekstruder(y, .2 if s == 0 else .7, s * 1.55, 1.35, L, r, -s * .0, AK, True, 5, .95, ad=['ANA', 'KOEX'][abs(s)])
    _elek(y, 4.0, 0, 1.35); y.boru([(4.2, 0, 1.35), (4.75, 0, 1.4), (5.0, 0, 1.9), (5.05, 0, 2.5)], .055, 0xa9aeb1, 'celik', 14); [y.boru([(3.5, s * 1.55, 1.35), (4.4, s * 1.3, 1.6), (4.95, s * .35, 2.35), (5.05, s * .1, 2.62)], .04, 0xa9aeb1, 'celik', 12) for s in (-1, 1)]; y.k(5.05, 0, 2.55, .34, .42, .30, 0xa9aeb1, 'celik', pah=.01); _kalip(y, 5.05, 1.95, 2.35, yon=-1)
    R1 = [(5.05, 1.95, .002, UST), (5.48, 1.32, .46, UST), (6.42, 1.18, .30, ALT), (7.0, 1.95, .07, UST), (8.35, 1.95, .07, UST), (8.75, .95, .12, ALT), (9.4, 2.0, .07, UST), (9.85, .85, .07, ALT), (10.4, 1.75, .07, UST), (10.85, 1.42, .10, ALT), (11.55, 1.18, .42, UST)]
    for i, a in enumerate(R1[1:-1], 1): y.merdane(a[0], 0, a[1], a[2], G, 'krom' if i < 3 or i == 5 else 'epdm' if i == 9 else 'aluminyum', a[3], True, .05 if a[2] > .2 else .025)
    y.film('cpp', R1, [(0, 7), (1, 0)], 0, 2.25); [y.kutu(5.48 - .12, 5.48 + .12, s * 1.38 - .06, s * 1.38 + .06, 0, 1.46, ANT, pah=.012) for s in (-1, 1)]; [y.kutu(6.42 - .1, 6.42 + .1, s * 1.38 - .06, s * 1.38 + .06, 0, 1.3, ANT, pah=.012) for s in (-1, 1)]
    y.lev([(4.72, 1.72), (4.94, 1.66), (4.96, 1.72), (4.84, 1.98), (4.72, 1.98)], -1.15, 1.15, 0xb9c4cc, 'celik', pah=.003); y.boru([(4.76, -1.3, 1.9), (4.76, 1.3, 1.9), (4.76, 1.8, 1.9), (4.3, 2.1, 1.9)], .06, 'galvaniz', 'galvaniz', 12)
    for s in (-1, 1): q = s * 1.42; [y.kutu(a, b, q - .05, q + .05, c, d, BE, pah=.01) for a, b, c, d in ((6.88, 7.12, 0, 2.3), (8.24, 8.46, 0, 2.3), (8.62, 8.88, 0, 1.3), (9.3, 9.5, 0, 2.3), (10.3, 10.5, 0, 2.3), (6.88, 10.5, 2.18, 2.38), (6.88, 10.5, 0, .2), (9.76, 9.94, .2, 1.05))]; y.kutu(6.87, 10.51, s * 1.472 - .002, s * 1.472 + .002, 2.24, 2.33, AK, pah=0)
    y.kutu(7.4, 7.95, -1.45, 1.45, 2.12, 2.28, KOYU, pah=.01); y.kutu(7.4, 7.95, -1.45, 1.45, 1.68, 1.80, KOYU, pah=.01); y.grup('tarayici', (7.67, 0, 2.0), dict(tip='gidgel', eksen='y', yol=.95)); y.kutu(7.54, 7.80, -.12, .12, 2.0, 2.14, 0xe0b010, pah=.01); y.kutu(7.54, 7.80, -.12, .12, 1.78, 1.90, 0xe0b010, pah=.01); y.ana()
    y.kutu(8.45, 9.05, -1.2, 1.2, 1.12, 1.34, 0x8d9497, 'celik', pah=.01); y.yazi('KORONA', 8.75, -1.475, 1.22, .32, .14, stil='uyari')
    for s in (-1, 1): y.sil(9.85, s * 1.08, 1.0, .07, .01, 'y', 'krom', 'krom', 26); y.boru([(9.95, s * 1.15, 1.0), (10.1, s * 1.3, 1.4), (10.0, s * 1.7, 2.6), (9.0, 1.9, 2.9)], .05, 0x3d4643, 'plastik', 12)
    for s in (-1, 1): q = s * 1.52; y.lev([(11.0, 0), (13.9, 0), (13.9, .3), (12.95, .9), (12.95, 1.4), (12.7, 1.6), (12.2, 1.6), (11.95, 1.4), (11.95, .9), (11.0, .3)], q - .07, q + .07, ANT, pah=.012); y.sil(12.45, q, 1.18, .28, .22, 'y', AK, 'boya', 30, ort=True); y.lev([(11.4, 1.06), (13.5, 1.06), (13.5, 1.30), (11.4, 1.30)], s * 1.38 - .05, s * 1.38 + .05, 0xc6c9c8, pah=.01); [y.sil(a, s * 1.35, 1.18, .09, .16, 'y', KOYU, 'boya', 20, ort=True) for a in (11.55, 13.35)]
    y.merdane(11.55, 0, 1.18, .42, 2.28, 'bobinS', UST, False, .05); y.merdane(13.35, 0, 1.18, .08, 2.28, 'karton', UST, False, .05); y.kutu(11.0, 13.9, -1.65, 1.65, 0, .04, KOYU, pah=.004); y.motor(12.45, 2.1, .85, .45, '-y', renk=AK); y.motor(5.48, 1.9, .85, .42, '-y', renk=AK); y.motor(6.42, 1.85, .8, .34, '-y', renk=AK)
    for xx, zz in ((5.48, 1.32), (6.42, 1.18)): boruh(y, [(xx, 1.45, zz), (xx, 1.62, zz), (xx, 1.62, .3)], .04, 0x2f6fb0)
    y.it((7.6, -2.8, 0)); konsol(y, 0, 0, 0, 'profil', ACIK, 2); y.cek(); panosira(y, 9.6, 3.6, 7, pi, (1, 4), 'CP'); ikazk(y, 8.35, -1.35, 2.38); y.kat(3.2, 0, 7, 1, 0, 1.7); y.kat(2.5, 1.6, 5.0, .9, 0, 1.6); y.kat(2.5, -1.6, 5.0, .9, 0, 1.6); y.kat(5.9, 0, 1.9, 3, 0, 2.5); y.kat(8.7, 0, 3.8, 3, 0, 2.4); y.kat(12.45, 0, 3, 3.3, 0, 1.7)
    N = y.nkt; N('ekstruder', 1.9, -1.9, 1.4, d=2.6, b=(.1, -1, .35)); N('elek', 4.0, -.4, 1.4, d=1.8, b=(.2, -1, .9)); N('kalip', 5.0, -1.1, 2.15, d=1.8, b=(-.5, -1, .25)); N('vakumkutu', 4.8, -1.0, 1.8, d=1.5, b=(-.7, -1, .15)); N('sogutma', 5.48, -1.1, 1.4, d=2.0, b=(.2, -1, .3)); N('kalinlik', 7.67, -1.0, 1.98, d=2.2, b=(-.1, -1, .15)); N('korona', 8.75, -1.2, 1.2, d=1.7, b=(.1, -1, .2)); N('kenarkesme', 9.85, -1.0, 1.0, d=1.5, b=(.3, -1, .3)); N('temas', 10.85, -1.1, 1.42, d=1.5, b=(-.2, -1, .25)); N('sarici', 11.9, -1.5, 1.2, d=3.0, b=(.3, -1, .3)); N('hmi', 7.6, -3.0, 1.35, d=1.6, b=(0, -1, .2)); N('pano', 6.8, 3.3, 1.3, d=2.6, b=(0, -1, .1)); N('chiller', 6.0, 1.6, .9, d=2.0, b=(.1, 1, .2))
    y.meta['boy'] = 16; y.cek(); return y
# ---------------- METALİZE (vakumda alüminyum kaplama; iç düzen görünsün diye araba dışarıda) ----------------
def metalize(y):
    BE = 0xdfe3e5; AK = 0x5b2c6f; G = 2.3; y.it((-.8, .8, 0)); cz = 1.95; yc = -2.1
    # kazan (açık ağız -y)
    y.sinif = 0; y.torna(0, .1, cz, [(1.62, 0), (1.70, .0), (1.70, .10), (1.62, .12), (1.62, 3.0), (1.50, 3.25), (1.0, 3.42), (0, 3.48)], 'y', BE, 'boya', 56); y.torna(0, .1, cz, [(0, 3.4), (1.0, 3.34), (1.44, 3.18), (1.55, 3.0), (1.55, 0), (1.62, 0)], 'y', 0xa9b0b4, 'celik', 56); y.sinif = None
    [y.torna(0, .1, cz, [(1.62, q), (1.72, q), (1.72, q + .06), (1.62, q + .06)], 'y', BE, 'boya', 56) for q in (.9, 1.8, 2.7)]; [y.kutu(a - .12, a + .12, q - .1, q + .1, 0, .62, ANT, pah=.012) for a in (-1.0, 1.0) for q in (.6, 2.8)]; y.sil(-1.5, 1.6, 2.5, .16, .25, 'x', KOYU, 'boya', 22); y.yazi('METALİZE', 0, .085, 3.72, 1.0, .18, stil='koyu')
    # ray ve araba: iki disk arasında merdaneler
    [y.kutu(s * .95 - .05, s * .95 + .05, -4.2, .3, 0, .09, 'celik', 'celik', pah=.006) for s in (-1, 1)]; y.sil(0, yc - G/2 - .32, cz, 1.60, .12, 'y', BE, 'boya', 56, ort=True); y.sil(0, yc + G/2 + .22, cz, 1.42, .06, 'y', 0xa9b0b4, 'celik', 52, ort=True); [y.sil(s * 1.05, yc - G/2 - .32, .10, .09, .10, 'y', KOYU, 'celik', 18, ort=True) for s in (-1, 1)]; y.lev([(-1.2, .12), (1.2, .12), (1.1, .5), (-1.1, .5)], yc - G/2 - .5, yc - G/2 - .2, ANT, pah=.01)
    [y.boru([(a, yc - G/2 - .3, z), (a, yc + G/2 + .2, z)], .06, GRI, 'celik', 14) for a, z in ((-1.25, 1.35), (1.25, 1.35), (0, 3.25))]; [y.civata(math.cos(t) * 1.5, yc - G/2 - .39, cz + math.sin(t) * 1.5, .022, 'y') for t in np.arange(0, 6.2, pi / 9)]
    P = [(-.82, 2.62, .44, UST), (-.22, 2.92, .05, UST), (-.02, 2.58, .05, ALT), (-.62, 1.95, .05, ALT) if False else (-.50, 2.28, .045, ALT), (0, 1.82, .40, ALT), (.50, 2.28, .045, ALT), (.20, 2.92, .05, UST) if False else (.36, 2.95, .05, UST), (.86, 2.60, .40, UST)]
    P = [(-.82, 2.62, .44, ALT), (-.52, 2.02, .05, UST), (0, 1.82, .40, ALT), (.52, 2.02, .05, UST), (.86, 2.60, .40, ALT)]
    for i, a in enumerate(P): y.merdane(a[0], yc, a[1], a[2], G, ['bobinS', 'aluminyum', 'krom', 'aluminyum', 'bobinM'][i], a[3], False, .045)
    y.film('metalize', P, [(0, 0), (3, 8)], yc, 2.2)
    # kapak: kaburga, gözetleme camları, geçiş kutuları
    q = yc - G/2 - .385; [y.kutu(-1.25, 1.25, q - .05, q, z - .035, z + .035, ANT, pah=.006) for z in (cz - .62, cz + .62)]; [y.kutu(a - .035, a + .035, q - .05, q, cz - 1.2, cz + 1.2, ANT, pah=.006) for a in (-.72, .72)]
    for a, z in ((-.35, cz + .18), (.35, cz + .18), (0, cz - .32)): y.torna(a, q, z, [(.085, 0), (.15, 0), (.15, -.035), (.085, -.035)], 'y', GRI, 'celik', 28); y.sil(a, q - .012, z, .088, .012, 'y', 0x22303a, 'cam2', 24); [y.civata(a + math.cos(t) * .125, q - .035, z + math.sin(t) * .125, .008, 'y', -1) for t in np.arange(0, 6.2, pi / 4)]
    y.kutu(-1.12, -.80, q - .16, q, cz - .45, cz + .25, ACIK, pah=.012); y.kutu(.80, 1.12, q - .16, q, cz - .45, cz + .25, ACIK, pah=.012); y.yazi('SARIM TAHRİKİ', -.96, q - .163, cz + .05, .26, .08, stil='koyu'); y.yazi('SOĞUTMA SUYU', .96, q - .163, cz + .05, .26, .08, stil='mavi'); y.yazi('KAPAĞI KAPATMADAN|CONTAYI SİL', 0, q - .003, cz + .95, .62, .20, stil='sari'); [y.boru([(a, q - .1, cz - .45), (a, q - .18, cz - .9), (a * .9, q - .1, .45)], .03, 0x2a2e31, 'plastik', 10) for a in (-.9, -1.0, .9, 1.02)]
    # buharlaştırma kaynağı
    y.kutu(-.42, .42, yc - 1.1, yc + 1.1, .78, .92, 0x6d4a2f, 'celik', pah=.01); y.kutu(-.50, -.42, yc - 1.12, yc + 1.12, .78, 1.22, 0xa9b0b4, 'celik', pah=.006); y.kutu(.42, .50, yc - 1.12, yc + 1.12, .78, 1.22, 0xa9b0b4, 'celik', pah=.006)
    for i in range(14):
        q = yc - .975 + i * .15; y.kutu(-.10, .10, q - .022, q + .022, .98, 1.02, 0xd8cdb0, 'celik', pah=.002); y.kutu(-.07, .07, q - .013, q + .013, 1.018, 1.023, 0xffb060, 'lamba', pah=0); [y.kutu(s * .15 - .05, s * .15 + .05, q - .03, q + .03, .92, 1.03, 0xb0693a, 'bakir', pah=.003) for s in (-1, 1)]; y.sil(-.30, q, .97, .035, .03, 'y', 0xc9ced0, 'celik', 14, ort=True); y.boru([(-.30, q, 1.005), (-.18, q, 1.06), (-.05, q, 1.03)], .0022, 'krom', 'krom', 5)
    y.kutu(-.42, .42, yc - 1.15, yc + 1.15, 1.30, 1.32, 0xa9b0b4, 'celik', pah=.002) if False else None; [y.kutu(s * .62 - .012, s * .62 + .012, yc - 1.12, yc + 1.12, 1.24, 1.62, 0xa9b0b4, 'celik', pah=.002) for s in (-1, 1)]
    # pompa grubu
    for i, (q, t) in enumerate(((1.0, 'DÖNER KANATLI 1'), (2.2, 'DÖNER KANATLI 2'))): y.it((3.2, q, 0)); y.kutu(-.7, .6, -.34, .34, 0, .12, KOYU); y.kutu(-.62, .12, -.26, .26, .12, .70, 0x3f6f9a, pah=.03); y.sil(-.25, .0, .70, .09, .25, 'z', 0x3f6f9a, 'boya', 18); y.motor(.45, 0, .14, .42, '-x', renk=ANT); y.sil(-.62, -.16, .32, .035, .012, 'x', 0xd8a030, 'cam2', 16); y.yazi(t, -.25, -.265, .5, .36, .08, stil='levha'); y.cek(); y.kat(3.2, q, 1.4, .8, 0, 1)
    for i, q in enumerate((1.0, 2.2)): y.it((3.0, q, 1.45)); y.kutu(-.42, .42, -.20, .20, -.18, .18, 0x6a8f3f, pah=.05); y.motor(.72, 0, -.22, .36, '-x', renk=ANT); y.cek(); y.boru([(3.0, q, 1.25), (3.0, q, .9)], .08, GRI, 'celik', 14); y.boru([(3.0, q, 1.63), (3.0, q, 2.2), (2.2, q, 2.2), (1.5, q, 2.3)], .13, GRI, 'celik', 18)
    for q in (1.1, 2.3): y.sil(-2.35, q, .35, .36, 1.05, 'z', 0xb9c0c4, 'celik', 30); [y.torna(-2.35, q, .5 + k * .11, [(.36, 0), (.385, .02), (.36, .04)], 'z', 'bakir', 'bakir', 30) for k in range(7)]; y.sil(-2.35, q, .16, .30, .20, 'z', KOYU, 'boya', 26); y.boru([(-2.35, q, 1.4), (-2.35, q, 1.95), (-1.5, q, 1.95)], .26, 0xb9c0c4, 'celik', 24); y.kat(-2.35, q, .8, .8, 0, 1.6); y.yazi('DİFÜZYON', -2.35, q - .39, 1.0, .34, .08, stil='koyu')
    kabin(y, -3.6, -2.6, 3.3, 4.1, .08, 1.9, 0xd7dce0, -1, 1); y.yazi('KRİYO SOĞUTUCU|-130 °C', -3.1, 3.28, 1.68, .6, .16, stil='mavi'); y.boru([(-2.6, 3.7, 1.6), (-1.6, 3.5, 1.9), (-1.0, 3.2, 2.1)], .05, 0xdfe3e4, 'boya', 12)
    y.it((2.4, -2.6, 0)); konsol(y, 0, 0, 0, 'vakum', ACIK, 2); y.cek(); panosira(y, 5.2, 4.4, 5, pi, (1, 3), 'MT'); y.it((2.0, .55, 0), (0, 0, 0)); y.kutu(-.30, .30, -.2, .2, .1, 1.9, ACIK, pah=.01) if False else None; y.cek(); ikazk(y, 1.1, .2, 3.55)
    y.kat(0, 1.8, 3.4, 3.5, 0, 3.6); y.kat(0, yc - .1, 3.0, 2.9, 0, 3.4)
    N = y.nkt; N('kazan', -1.2, .4, 2.9, d=4.2, b=(-.7, -1, .25)); N('araba', 0, yc - 1.5, .6, d=3.6, b=(.35, -1, .15)); N('acici', -.82, yc + .6, 2.62, d=2.2, b=(-1, -.35, .15)); N('tambur', 0, yc + .3, 1.6, d=2.0, b=(-1, -.5, .0)); N('pota', -.05, yc + .3, 1.02, d=1.5, b=(-1, -.5, .5)); N('tel', -.30, yc + .3, 1.0, d=1.1, b=(-1, -.4, .6)); N('sarici', .86, yc + .6, 2.6, d=2.2, b=(1, -.4, .15)); N('mekanik', 3.0, .7, .5, d=1.9, b=(.5, -1, .4)); N('roots', 3.0, .8, 1.5, d=1.9, b=(.5, -1, .25)); N('difuzyon', -2.35, .75, .9, d=2.0, b=(-.5, -1, .25)); N('kriyo', -3.1, 3.2, 1.2, d=2.2, b=(-.4, -1, .2)); N('conta', 1.3, .08, 2.9, d=1.5, b=(.5, -1, .1)); N('hmi', 2.4, -2.8, 1.35, d=1.7, b=(0, -1, .2)); N('pano', 3.4, 4.1, 1.3, d=2.4, b=(0, -1, .1))
    y.meta['boy'] = 9; y.cek(); return y
# ---------------- ÜFLEME FİLM (3 KATLI) ----------------
def blown(y):
    BE = 0x2f6fb5; AK = 0xf0b010; y.it((-1.5, 0, 0)); H = 10.4
    for i, a in enumerate((pi, pi - .95, pi + .95)):
        dx, dy = math.cos(a), math.sin(a); L = 2.5; y.it((0, 0, 0), (0, 0, a + pi)); ekstruder(y, -.62 - L, 0, 1.15, L, .085, 0, 0x1f5f9f, True, 5, .9, ad='EKSTRUDER ' + 'ABC'[i]); _elek(y, -.56, 0, 1.15); y.cek()
    y.sil(0, 0, .55, .34, .55, 'z', 0xa9aeb1, 'celik', 34); y.sil(0, 0, 1.10, .46, .34, 'z', 0xb0693a, 'celik', 38); [y.civata(math.cos(t) * .40, math.sin(t) * .40, 1.44, .016) for t in np.arange(0, 6.2, pi / 8)]; y.sil(0, 0, 0, .28, .55, 'z', ANT, 'boya', 26)
    # hava halkası
    y.torna(0, 0, 1.46, [(.33, 0), (.80, 0), (.84, .03), (.84, .20), (.80, .23), (.55, .23), (.40, .30), (.345, .30), (.33, .24)], 'z', 0xb9c0c4, 'celik', 46); [y.boru([(math.cos(t) * .82, math.sin(t) * .82, 1.57), (math.cos(t) * 1.15, math.sin(t) * 1.15, 1.57), (math.cos(t) * 1.3, math.sin(t) * 1.3, 1.1), (1.5 if math.cos(t) > 0 else -1.0, 1.9, .9)], .065, 0x2a2e31, 'plastik', 12) for t in np.arange(.4, 6.4, pi / 4)]
    y.it((1.6, 2.2, 0)); y.kutu(-.5, .5, -.4, .4, 0, .1, KOYU); y.sil(0, -.18, .62, .42, .36, 'y', 0x1f5f9f, 'boya', 30); y.motor(0, .42, .35, .40, '-y', renk=ANT); y.cek(); y.kat(1.6, 2.2, 1, .9, 0, 1.1)
    prof = [(1.76, .34), (1.95, .345), (2.25, .36), (2.6, .42), (2.95, .54), (3.2, .625), (3.5, .655), (4.5, .66), (6.0, .66), (7.3, .66)]
    y.meta['ek']['balon'] = dict(p=[round(float(y.dunya((0, 0, 0))[0]), 3), 0, 0], prof=[[a, b] for a, b in prof], ust=[9.35, 2.07])
    # kule
    for a in (-1.9, 1.9):
        for b in (-1.9, 1.9): y.kutu(a - .09, a + .09, b - .09, b + .09, 0, H, BE, pah=.008)
    for z in (3.05, 6.05, 9.0): [y.kutu(-1.9, 1.9, s * 1.9 - .06, s * 1.9 + .06, z - .24, z - .04, BE, pah=.006) for s in (-1, 1)]; [y.kutu(s * 1.9 - .06, s * 1.9 + .06, -1.9, 1.9, z - .24, z - .04, BE, pah=.006) for s in (-1, 1)]
    for z in (3.05, 6.05, 9.0):
        for q in ((-2.0, 2.0, -2.0, -1.05), (-2.0, 2.0, 1.05, 2.0), (-2.0, -1.05, -1.05, 1.05), (1.05, 2.0, -1.05, 1.05)): y.kutu(q[0], q[1], q[2], q[3], z - .04, z, 0x70767a, 'izgara', pah=0)
        y.korkuluk([(-2, -2), (2, -2), (2, 2), (-2, 2), (-2, -2)], 1.05, AK, z); y.korkuluk([(-1.02, -1.02), (1.02, -1.02), (1.02, 1.02), (-1.02, 1.02), (-1.02, -1.02)], 1.05, AK, z) if z < 7 else None
    for k, (z0, z1) in enumerate(((0, 3.05), (3.05, 6.05), (6.05, 9.0))):  # gemici merdiveni
        x = -2.25; y0 = -1.4 + k * 1.1; [y.boru([(x, y0 + s * .25, z0), (x, y0 + s * .25, z1 + 1.0)], .02, AK, 'boya', 8) for s in (-1, 1)]; [y.boru([(x, y0 - .25, z0 + .3 * i), (x, y0 + .25, z0 + .3 * i)], .012, AK, 'boya', 6) for i in range(1, int((z1 - z0) / .3) + 1)]; [y.boru([(x + math.cos(t) * .38 - .38 + .0, y0 + math.sin(t) * .36, z) for t in np.linspace(pi * .5, pi * 1.5, 9)], .009, AK, 'boya', 5) for z in np.arange(z0 + 2.2, z1 + .9, .55)]; [y.boru([(x + math.cos(t) * .38 - .38, y0 + math.sin(t) * .36, z0 + 2.2), (x + math.cos(t) * .38 - .38, y0 + math.sin(t) * .36, z1 + .8)], .009, AK, 'boya', 5) for t in (pi * .5, pi * .75, pi, pi * 1.25, pi * 1.5)]
    # kalibrasyon kafesi
    for z in (3.55, 4.0, 4.45): y.boru([(math.cos(t) * 1.0, math.sin(t) * 1.0, z) for t in np.linspace(0, 2 * pi, 33)], .022, GRI, 'celik', 8, don=.002, kap=False); [(y.boru([(math.cos(t) * 1.0, math.sin(t) * 1.0, z), (math.cos(t) * .74, math.sin(t) * .74, z)], .012, 'krom', 'krom', 6), y.it((math.cos(t) * .695, math.sin(t) * .695, z), (0, 0, t + pi / 2)), y.sil(0, 0, 0, .028, .18, 'x', 0xe8e8e2, 'plastik', 12, ort=True), y.cek()) for t in np.arange(0, 6.2, pi / 6)]
    [y.boru([(math.cos(t) * 1.0, math.sin(t) * 1.0, 3.4), (math.cos(t) * 1.0, math.sin(t) * 1.0, 4.6)], .018, GRI, 'celik', 8) for t in np.arange(.26, 6.4, pi / 3)]
    # yassılatma (toplama) çerçevesi + çekme nip
    for s in (-1, 1):
        for k in range(13): t = k / 12; x, z = s * (.72 - .62 * t), 7.25 + 1.95 * t; y.sil(x + s * .035, 0, z, .022, 2.0, 'y', 0xd8dcdc, 'plastik', 10, ort=True)
        [y.boru([(s * .78, q, 7.2), (s * .16, q, 9.22)], .03, GRI, 'celik', 8) for q in (-1.05, 1.05)]
    G = 2.3; y.merdane(-.11, 0, 9.42, .11, G, 'epdm', ALT, True, .035); y.merdane(.11, 0, 9.42, .11, G, 'krom', UST, True, .035); [y.kutu(-.30, .30, s * 1.26 - .05, s * 1.26 + .05, 9.2, 9.64, ANT, pah=.01) for s in (-1, 1)]; [y.kutu(-1.9, 1.9, s * 1.26 - .06, s * 1.26 + .06, 9.02, 9.2, BE, pah=.006) for s in (-1, 1)]; y.motor(.11, 1.7, 9.1, .36, '-y', renk=ANT)
    Q = [(-.02 + .0, 9.42, .002, UST), (.11, 9.42, .11, UST) if False else (.0, 9.95, .08, UST), (1.15, 9.95, .08, UST), (1.55, 9.62, .06, UST), (2.3, 9.75, .08, UST), (2.45, 1.15, .08, ALT), (3.35, 2.1, .07, UST), (4.15, 2.1, .07, UST), (4.55, 1.0, .12, ALT), (5.2, 1.95, .06, UST), (5.7, 1.35, .09, ALT), (6.45, 1.1, .42, UST)]
    for i, a in enumerate(Q[1:-1], 1): y.merdane(a[0], 0, a[1], a[2], G, 'krom' if i == 8 else 'epdm' if i == 10 else 'aluminyum', a[3], True, .03)
    y.film('blown', Q, [(0, 0)], 0, 2.07); [y.kutu(-.10, 2.45, s * 1.26 - .05, s * 1.26 + .05, 9.85, 10.02, BE, pah=.006) for s in (-1, 1)]; [y.kutu(2.36, 2.54, s * 1.26 - .05, s * 1.26 + .05, 0, 10.0, BE, pah=.008) for s in (-1, 1)]
    for s in (-1, 1): q = s * 1.3; [y.kutu(a, b, q - .05, q + .05, c, d, 0xe6e8ea, pah=.01) for a, b, c, d in ((3.24, 3.46, 0, 2.45), (4.05, 4.25, 0, 2.45), (4.44, 4.66, 0, 1.4), (5.1, 5.3, 0, 2.2), (3.24, 5.3, 2.28, 2.45), (3.24, 5.3, 0, .2), (5.6, 5.8, .1, 1.5))]
    y.kutu(4.25, 4.85, -1.15, 1.15, 1.18, 1.38, 0x8d9497, 'celik', pah=.01); y.yazi('KORONA', 4.55, -1.355, 1.3, .30, .13, stil='uyari'); y.kutu(3.55, 3.95, -1.35, 1.35, 2.25, 2.40, KOYU, pah=.01); y.grup('tarayici', (3.75, 0, 2.2), dict(tip='gidgel', eksen='y', yol=.85)); y.kutu(3.63, 3.87, -.10, .10, 2.16, 2.28, 0xe0b010, pah=.01); y.ana()
    sehpa(y, 6.45, 1.1, .42, G, 'bobinS', -1, 0xe6e8ea, 1); y.it((3.4, -2.6, 0)); konsol(y, 0, 0, 0, 'sicaklik', ACIK, 2); y.cek(); panosira(y, 6.2, 3.6, 7, pi, (1, 4), 'BF'); ikazk(y, 5.2, -1.2, 2.45)
    y.kat(0, 0, 2.0, 2.0, 0, 3); y.kat(4.3, 0, 2.3, 2.8, 0, 2.5); y.kat(2.45, 0, .3, 2.7, 0, 3); [y.kat(a, b, .3, .3, 0, 3) for a in (-1.9, 1.9) for b in (-1.9, 1.9)]; y.kat(-2.6, 0, 3.6, 1.0, 0, 1.8); [y.kat(-1.6, s * 2.2, 2.2, 2.4, 0, 1.6) for s in (-1, 1)]
    N = y.nkt; N('huni', -2.8, -.3, 2.2, d=2.6, b=(-.35, -1, .25)); N('ekstruder', -1.7, -.35, 1.25, d=2.2, b=(-.2, -1, .5)); N('elek', -.56, -.35, 1.2, d=1.3, b=(-.1, -1, .7)); N('kalip', 0, -.45, 1.3, d=1.7, b=(.35, -1, .2)); N('havahalkasi', .2, -.75, 1.65, d=1.9, b=(.4, -1, .35)); N('balon', .3, -.6, 2.7, d=3.6, b=(.5, -1, .0)); N('kafes', .3, -.9, 4.0, d=3.0, b=(.55, -1, .05)); N('toplama', .4, -.9, 8.2, d=3.6, b=(.7, -1, .0)); N('nip', .1, -1.0, 9.45, d=2.2, b=(.6, -1, .15)); N('fan', 1.6, 2.3, .65, d=1.9, b=(.8, 1, .4)); N('kalinlik', 3.75, -.8, 2.2, d=1.8, b=(.1, -1, .1)); N('korona', 4.55, -1.1, 1.25, d=1.6, b=(.1, -1, .2)); N('temas', 5.7, -1.0, 1.35, d=1.4, b=(-.2, -1, .25)); N('sarici', 6.45, -1.35, 1.1, d=2.6, b=(-.3, -1, .25)); N('hmi', 3.4, -2.8, 1.35, d=1.7, b=(0, -1, .2)); N('pano', 3.6, 3.3, 1.3, d=2.6, b=(0, -1, .1)); N('rezistans', -1.3, -.15, 1.3, d=1.2, b=(-.1, -1, .6))
    y.meta['boy'] = 12; y.cek(); return y
