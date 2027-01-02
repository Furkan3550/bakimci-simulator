# Hol eşyaları: forklift, raf, palet, bidon, dolap, masa...
from ortak import *
def forklift(y):
    AK = 0xe0701c; y.lev([(-1.05, .18), (.55, .18), (.62, .34), (.62, .95), (-.35, .95), (-.55, 1.05), (-1.05, 1.02), (-1.12, .9), (-1.12, .34)], -.52, .52, AK, pah=.03); y.kutu(-1.14, -.78, -.50, .50, .30, 1.06, KOYU, pah=.06)
    for x, r, b in ((.40, .31, .22), (-.78, .24, .18)):
        for s in (-1, 1): y.sil(x, s * .46, r, r, b, 'y', 0x1c1d1f, 'kaucuk', 36, pah=.02, ort=True); y.sil(x, s * (.46 + b * .38), r, r * .55, .05, 'y', 0xd8dadb, 'boya', 24, ort=True)
    for a, b in ((.48, .46), (-.62, .44)): [y.boru([(a, s * b, .95), (a - (.10 if a > 0 else -.04), s * b, 2.05)], .028, KOYU, 'boya', 10) for s in (-1, 1)]
    y.kutu(-.66, .44, -.50, .50, 2.04, 2.10, KOYU, pah=.02); [y.kutu(q - .02, q + .02, -.44, .44, 2.0, 2.05, KOYU, pah=.004) for q in np.linspace(-.5, .3, 5)]; y.kutu(-.42, .06, -.25, .25, 1.0, 1.10, 0x1e2022, 'bez', pah=.04); y.it((-.42, 0, 1.08), (0, -.18, 0)); y.kutu(-.06, .04, -.24, .24, 0, .52, 0x1e2022, 'bez', pah=.04); y.cek()
    y.boru([(.38, 0, .95), (.22, 0, 1.28)], .025, KOYU, 'boya', 10); y.it((.20, 0, 1.31), (0, -.55, 0)); y.boru([(math.cos(a) * .17, math.sin(a) * .17, 0) for a in np.linspace(0, 6.283, 25)], .014, KOYU, 'plastik', 8, don=.002, kap=False); y.kutu(-.16, .16, -.015, .015, -.01, .01, KOYU, 'plastik', pah=.003); y.cek(); y.kutu(.40, .52, -.30, .30, .95, 1.15, KOYU, 'plastik', pah=.02)
    for s in (-1, 1): y.kutu(.70, .78, s * .30 - .035, s * .30 + .035, .10, 2.12, 0x3a3f44, 'celik', pah=.006); y.kutu(.80, .86, s * .24 - .03, s * .24 + .03, .12, 2.10, 0x50565c, 'celik', pah=.006)
    y.kutu(.70, .78, -.34, .34, 2.06, 2.14, 0x3a3f44, 'celik', pah=.006); y.sil(.74, 0, .2, .035, 1.5, 'z', 'krom', 'krom', 16); y.grup('catal', (.9, 0, .1), dict(tip='git', eksen='z', yol=.5)); y.kutu(.86, .91, -.46, .46, .16, .60, KOYU, 'celik', pah=.008); [y.kutu(a, .92, -.46, .46, b, b + .03, KOYU, 'celik', pah=.003) for a, b in ((.88, .90), (.88, .75))]; [y.kutu(.90, .93, q - .012, q + .012, .6, 1.05, KOYU, 'celik', pah=.003) for q in (-.44, -.15, .15, .44)]; [(y.kutu(.91, .95, s * .24 - .06, s * .24 + .06, .05, .58, 0x2a2d30, 'celik', pah=.004), y.kutu(.91, 1.98, s * .24 - .06, s * .24 + .06, .05, .085, 0x2a2d30, 'celik', pah=.006)) for s in (-1, 1)]; y.ana()
    [y.sil(.50, s * .40, 1.98, .05, .05, 'x', 0xfff6e0, 'isikli', 18) for s in (-1, 1)]; y.sil(-.55, 0, 2.10, .05, .09, 'z', 0xffa010, 'isikli', 18); [y.kutu(-1.125, -1.115, s * .36 - .05, s * .36 + .05, .80, .90, 0xd01818, 'isikli3', pah=0) for s in (-1, 1)]; y.yazi('3 T', -1.143, 0, .55, .22, .12, -pi/2, 'koyu'); y.meta['boy'] = 3.2; y.nkt('genel', 0, 0, 1, d=4); return y
def raf2(y, x0, x1, yy, kat=3, h=1.7, derin=1.05, bay=2.7, dolu=.8, cift=False, tur=('bobinB', 'bobinS', 'bobinM', 'kutu'), tohum=1):
    """Sırt sırta palet rafı; bobinler örneklenen merdane olarak."""
    g = np.random.default_rng(tohum); n = max(1, round((x1 - x0) / bay)); w = (x1 - x0) / n
    for s in ((-1, 1) if cift else (0,)):
        yc = yy + s * (derin / 2 + .10)
        for i in range(n + 1):
            x = x0 + i * w; [y.kutu(x - .05, x + .05, yc + t * (derin / 2 - .05) - .045, yc + t * (derin / 2 - .05) + .045, 0, kat * h + .1, 0x1d4f9a, pah=0) for t in (-1, 1)]; [y.boru([(x, yc - derin / 2 + .05, .3 + k * 1.1), (x, yc + derin / 2 - .05, .8 + k * 1.1)], .018, 0x1d4f9a, 'boya', 5) for k in range(int(kat * h / 1.15))]
        for k in range(1, kat): [y.kutu(x0, x1, yc + t * (derin / 2 - .05) - .025, yc + t * (derin / 2 - .05) + .025, k * h - .13, k * h, 0xe0661a, pah=0) for t in (-1, 1)]
        for k in range(kat):
            for i in range(n):
                for j in range(2):
                    if g.random() > dolu: continue
                    x = x0 + (i + .27 + .46 * j) * w; z = k * h + .005; t = tur[int(g.integers(0, len(tur)))]; y.it((x, yc, z), (0, 0, pi / 2)); paletk(y); y.cek()
                    if t == 'kutu': c = (0xc09868, 0xb88a58, 0xc8a274)[int(g.integers(0, 3))]; hh = g.uniform(.7, 1.15); y.kutu(x - .46, x + .46, yc - .5, yc + .5, z + .145, z + .145 + hh, c, 'bez', pah=.012); y.kutu(x - .462, x + .462, yc - .03, yc + .03, z + .15, z + .146 + hh, 0xe0d0a8, 'plastik', pah=0)
                    else: r = g.uniform(.30, .44); L = .92; y.meta['merdane'].append([*[round(float(v), 3) for v in y.dunya((x, yc, z + .145 + L / 2))], round(float(r), 3), L, t, 0, 1])
    if cift: y.kat((x0 + x1) / 2, yy, x1 - x0 + .1, 2 * derin + .25, 0, kat * h)
    else: y.kat((x0 + x1) / 2, yy, x1 - x0 + .1, derin, 0, kat * h)
    [y.kutu(x - .12, x + .12, yy + s * ((derin + .12) if cift else derin / 2) - .03, yy + s * ((derin + .12) if cift else derin / 2) + .03, 0, .42, SARI, pah=.01) for x in (x0, x1) for s in (-1, 1)]
def paletk(y):  # sade palet (uzak)
    c = 0xb58d5a; [y.kutu(-.6, .6, q - .05, q + .05, .122, .144, c, 'ahsap', pah=0) for q in (-.34, -.11, .11, .34)]; [y.kutu(a - .05, a + .05, -.4, .4, .02, .122, 0xa07a4a, 'ahsap', pah=0) for a in (-.55, 0, .55)]
def ibc(y, x, yy, yon=0, renk=0xe8ecec, sivi=None):
    y.it((x, yy, 0), (0, 0, yon)); y.kutu(-.6, .6, -.5, .5, 0, .14, 0x2f6fb0, 'plastik', pah=.01); y.kutu(-.56, .56, -.46, .46, .16, 1.14, sivi or renk, 'plastik', pah=.06); [y.kutu(-.59, .59, s * .485 - .008, s * .485 + .008, z, z + .016, 'galvaniz', 'galvaniz', pah=0) for s in (-1, 1) for z in (.3, .55, .8, 1.05)]; [y.kutu(s * .585 - .008, s * .585 + .008, -.49, .49, z, z + .016, 'galvaniz', 'galvaniz', pah=0) for s in (-1, 1) for z in (.3, .55, .8, 1.05)]; [y.kutu(a - .008, a + .008, s * .49 - .008, s * .49 + .008, .15, 1.16, 'galvaniz', 'galvaniz', pah=0) for a in np.linspace(-.5, .5, 5) for s in (-1, 1)]; y.sil(0, 0, 1.14, .10, .05, 'z', KIRMIZI, 'plastik', 18); y.kat(0, 0, 1.2, 1.0, 0, 1.2); y.cek()
def varil(y, x, yy, renk=0x1f5fa0, z=0): y.sil(x, yy, z + .01, .29, .88, 'z', renk, 'boya', 26, pah=.01); [y.torna(x, yy, z + q, [(.29, 0), (.302, .012), (.29, .024)], 'z', renk, 'boya', 26) for q in (.29, .58)]; y.sil(x + .18, yy, z + .885, .035, .015, 'z', GRI, 'celik', 12)
def boyakazan(y, x, yy, renk, yon=0):  # mürekkep kazanı + karıştırıcı
    y.it((x, yy, 0), (0, 0, yon)); y.torna(0, 0, .25, [(0, 0), (.34, 0), (.36, .03), (.36, .78), (.38, .80), (.35, .80), (.34, .72), (0, .70)], 'z', 0xc9ced0, 'krom', 34); y.sil(0, 0, .93, .335, .02, 'z', renk, 'murekkep', 30, pah=0); [(y.sil(math.cos(a) * .28, math.sin(a) * .28, .06, .05, .04, 'x', KOYU, 'kaucuk', 12, ort=True), y.boru([(math.cos(a) * .28, math.sin(a) * .28, .06), (math.cos(a) * .28, math.sin(a) * .28, .26)], .015, GRI, 'celik', 7)) for a in (.78, 2.35, 3.93, 5.5)]; y.sil(0, 0, .8, .018, .7, 'z', 'krom', 'krom', 10); y.sil(0, 0, 1.45, .09, .30, 'z', 0x1f5fa0, 'boya', 20); y.kutu(-.05, .05, .0, .42, 1.42, 1.48, GRI, pah=.006); y.kutu(-.05, .05, .36, .44, 0, 1.48, GRI, pah=.006); y.kat(0, .05, .75, .85, 0, 1.6); y.cek()
def dolap(y, x, yy, yon=0, renk=0x2f5f8f, w=.95, h=1.95, ad=None):
    y.it((x, yy, 0), (0, 0, yon)); y.kutu(-w / 2, w / 2, -.22, .22, .04, h, renk, pah=.01); [(y.kutu(s * w / 4 - w / 4 + .01, s * w / 4 + w / 4 - .01, -.232, -.22, .07, h - .03, renk, pah=.005), y.kutu(s * .05 - .01, s * .05 + .01, -.25, -.232, .95, 1.12, GRI, 'celik', pah=.002)) for s in (-1, 1)]
    if ad: y.yazi(ad, 0, -.234, h - .25, w * .6, .12, stil='koyu')
    y.kat(0, 0, w, .46, 0, h); y.cek()
def masa(y, x, yy, yon=0, w=1.6, pc=True):
    y.it((x, yy, 0), (0, 0, yon)); y.kutu(-w / 2, w / 2, -.38, .38, .74, .78, 0xd9cdb6, 'ahsap2', pah=.008); [y.kutu(a - .025, a + .025, b - .025, b + .025, 0, .74, 0x4a545c, pah=.004) for a in (-w / 2 + .06, w / 2 - .06) for b in (-.32, .32)]
    if pc: y.kutu(-.28, .28, .10, .14, .95, 1.30, KOYU, 'plastik', pah=.006); y.ekranl('hat', 0, .098, 1.125, .52, .32); y.sil(0, .13, .78, .02, .18, 'z', KOYU, 'plastik', 10); y.kutu(-.22, .22, -.20, -.06, .78, .80, KOYU, 'plastik', pah=.004)
    y.kat(0, 0, w, .78, 0, .85); y.cek()
def panolevha(y, x, yy, yon, baslik, satir, z=1.55, w=1.8, h=1.1):  # bilgi panosu
    y.it((x, yy, 0), (0, 0, yon)); y.kutu(-w / 2, w / 2, .0, .04, z - h / 2, z + h / 2, 0xc9cdd0, 'celik', pah=.006); y.yuzey((-w / 2 + .03, -.002, z - h / 2 + .03), (w - .06, 0, 0), (0, 0, h - .06), 0xf4f5f3, 'plastik'); y.yazi(baslik, 0, -.006, z + h / 2 - .13, w - .2, .16, stil='bordo')
    for i, t in enumerate(satir): y.yazi(t, 0, -.006, z + h / 2 - .36 - i * .18, w - .3, .13, stil='levha')
    y.cek()
def yangin(y, x, yy, yon):  # yangın dolabı + tüp
    y.it((x, yy, 0), (0, 0, yon)); y.kutu(-.38, .38, -.22, 0, .85, 1.60, KIRMIZI, pah=.01); y.kutu(-.36, .36, -.23, -.22, .87, 1.58, 0xc42020, pah=.004); y.yazi('YANGIN', 0, -.232, 1.40, .5, .12, stil='levha'); y.sil(.62, -.14, .25, .075, .42, 'z', KIRMIZI, 'boya', 20, pah=.02); y.sil(.62, -.14, .67, .03, .07, 'z', KOYU, 'celik', 12); y.boru([(.62, -.14, .72), (.70, -.16, .66), (.70, -.18, .40)], .010, KOYU, 'kaucuk', 7); y.yazi('YANGIN TÜPÜ', .62, -.004, 1.25, .26, .16, stil='kirmizi'); y.cek()
def silindirrafi(y, x, yy, yon=0, n=(5, 4), tur='gravur2', L=1.25):  # baskı silindiri stok arabası
    y.it((x, yy, 0), (0, 0, yon)); w = n[0] * .30
    for s in (-1, 1): [y.kutu(a - .03, a + .03, s * (L / 2 + .10) - .03, s * (L / 2 + .10) + .03, .1, n[1] * .34 + .25, 0x3a5f8a, pah=.004) for a in (-w / 2, 0, w / 2)]; [y.kutu(-w / 2, w / 2, s * (L / 2 + .10) - .03, s * (L / 2 + .10) + .03, .22 + k * .34, .27 + k * .34, 0x3a5f8a, pah=.004) for k in range(n[1])]
    [y.kutu(a - .03, a + .03, -L / 2 - .1, L / 2 + .1, .1, .16, 0x3a5f8a, pah=.004) for a in (-w / 2, w / 2)]; [y.sil(a, s * (L / 2), .05, .05, .04, 'x', KOYU, 'kaucuk', 12, ort=True) for a in (-w / 2, w / 2) for s in (-1, 1)]
    for i in range(n[0]):
        for k in range(n[1]): y.meta['merdane'].append([*[round(float(v), 3) for v in y.dunya((-w / 2 + .15 + i * .30, 0, .40 + k * .34))], .105, L, tur if (i * 3 + k) % 4 else 'krom', 0] if abs(math.sin(yon)) < .5 else [*[round(float(v), 3) for v in y.dunya((-w / 2 + .15 + i * .30, 0, .40 + k * .34))], .105, L, tur, 0, 2])
    y.kat(0, 0, w + .1, L + .3, 0, n[1] * .34 + .3); y.cek()
def octabin(y, x, yy, renk=0xf0f0ea, ad='LDPE'):
    y.it((x, yy, 0)); y.palet(0, 0) if False else paletk(y); R = .56; P = [(math.cos(a) * R, math.sin(a) * R) for a in np.arange(pi / 8, 6.4, pi / 4)[:8]]; y.sil(0, 0, .145, R, 1.15, 'z', 0xc8a878, 'bez', 8, pah=0); y.sil(0, 0, 1.24, R - .04, .04, 'z', renk, 'bez', 8, pah=0); y.yazi(ad, 0, -R * .925 - .004, .8, .4, .2, stil='levha'); y.kat(0, 0, 1.1, 1.1, 0, 1.3); y.cek()
