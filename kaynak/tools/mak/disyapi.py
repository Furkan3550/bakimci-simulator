# DIŞ YAPILAR: sekiz fabrikanın dış cephesi + çevredeki tipik tesisler + sokak eşyaları + araçlar
from ortak import *
import json as _j
CAMR = 0x2f4a5a
def cephe(y, k, a0, a1, c, H, ic, renk, serit=None, alt=0xa9aeac, oluk=1.2, bos=()):
    """Dış duvar: tek yüz (ic: dışa bakan yön). k 'x': y=c düzlemi."""
    def q(a, b, z0, z1, cc, d=0, mal='panel'):
        e = c + ic * d; V = [(a, e, z0), (b, e, z0), (b, e, z1), (a, e, z1)] if k == 'x' else [(e, a, z0), (e, b, z0), (e, b, z1), (e, a, z1)]; n = (0, ic, 0) if k == 'x' else (ic, 0, 0); f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle(mal, V, [n] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)] if np.dot(f, n) > 0 else [(0, 2, 1), (0, 3, 2)], C(cc))
    n = max(1, round((a1 - a0) / 14))
    for i in range(n): a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; q(a, b, 0, 1.0, alt); q(a, b, 1.0, H, renk)
    koyu = tuple(int(((renk >> s) & 255) * .84) for s in (16, 8, 0)); kk = koyu[0] << 16 | koyu[1] << 8 | koyu[2]
    if oluk: [q(p - .02, p + .02, 1.0, H, kk, .012) for p in np.arange(a0 + oluk, a1 - .1, oluk)]
    if serit: [q(a0, a1, z0, z1, cc, .02) for z0, z1, cc in serit]
def pencere(y, k, a, c, ic, z, w, h, renk=CAMR, cer=0xdfe2e2):
    yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(k, ic)]; y.it((a, c, 0) if k == 'x' else (c, a, 0), (0, 0, yon)); y.yuzey((-w / 2, -.03, z), (w, 0, 0), (0, 0, h), renk, 'krom'); y.kutu(-w / 2 - .05, w / 2 + .05, -.07, 0, z - .06, z, cer, pah=0); y.kutu(-w / 2 - .05, w / 2 + .05, -.07, 0, z + h, z + h + .06, cer, pah=0); [y.kutu(q - .03, q + .03, -.07, 0, z, z + h, cer, pah=0) for q in np.linspace(-w / 2, w / 2, max(2, round(w / 1.3) + 1))]; y.cek()
def ofis(y, x0, x1, y0, y1, kat, renk, cam=CAMR, taban=.15, kh=3.5, giris=None, isim=None, hr=0x7a1f2b, on=-1):
    """Cam cepheli ofis bloğu; ön yüz on yönünde (-1: -y)."""
    H = kat * kh + .9; y.kutu(x0, x1, y0, y1, 0, H, renk, 'panel', pah=0); yc = y0 if on < 0 else y1
    for k in range(kat):
        z = k * kh + 1.0; n = max(1, round((x1 - x0 - 1) / 2.6)); w = (x1 - x0 - 1) / n
        for i in range(n): pencere(y, 'x', x0 + .5 + (i + .5) * w, yc, on, z if k else .5, w - .25, 1.9 if k else 2.5, cam)
        for xx, ic in ((x0, -1), (x1, 1)): m = max(1, round((y1 - y0 - 1) / 3)); ww = (y1 - y0 - 1) / m; [pencere(y, 'y', y0 + .5 + (i + .5) * ww, xx, ic, z if k else .9, ww - .5, 1.9, cam) for i in range(m)]
    y.kutu(x0 - .12, x1 + .12, y0 - .12, y1 + .12, H - .35, H + .25, hr, pah=.01); y.kutu(x0 + .3, x1 - .3, y0 + .3, y1 - .3, H + .25, H + .28, 0x8d9294, 'betonp', pah=0); [y.k(x0 + (x1 - x0) * f, (y0 + y1) / 2, H + .28, 1.6, 1.2, 1.1, 0xc9cdcf, pah=.02) for f in (.25, .7)]
    if giris is not None:
        g = giris; q = yc + on * .0; y.kutu(g - 2.4, g + 2.4, min(q, q + on * 2.6), max(q, q + on * 2.6), 3.0, 3.25, hr, pah=.01); [y.kutu(g + s * 2.2 - .09, g + s * 2.2 + .09, q + on * 2.3 - .09, q + on * 2.3 + .09, 0, 3.0, GRI, pah=.01) for s in (-1, 1)]; yon = 0 if on < 0 else pi; y.it((g, q, 0), (0, 0, yon)); y.yuzey((-1.5, -.09, .05), (3.0, 0, 0), (0, 0, 2.5), 0x4f7f95, 'krom'); [y.kutu(a - .05, a + .05, -.16, 0, 0, 2.6, ANT, pah=.004) for a in (-1.5, -.5, .5, 1.5)]; y.kutu(-1.5, 1.5, -.16, 0, 2.55, 2.65, ANT, pah=.004); y.cek()
    return H
def yukleme(y, k, a, c, ic, w=3.6, h=3.8, renk=0xc9cfd2, no=None):  # yükleme rampası kapısı (dışarıdan)
    yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(k, ic)]; y.it((a, c, 0) if k == 'x' else (c, a, 0), (0, 0, yon)); n = max(5, round(h / .55)); [y.kutu(-w / 2, w / 2, -.08, -.02, h * i / n + .01, h * (i + 1) / n - .01, renk, pah=0) for i in range(n)]; [y.kutu(s * (w / 2 + .18) - .18, s * (w / 2 + .18) + .18, -.45, 0, 0, h + .3, KOYU, 'kaucuk', pah=.02) for s in (-1, 1)]; y.kutu(-w / 2 - .36, w / 2 + .36, -.45, 0, h, h + .5, KOYU, 'kaucuk', pah=.02); [y.kutu(s * (w / 2 + .1) - .14, s * (w / 2 + .1) + .14, -.62, -.45, .55, 1.05, 0x1b1d1f, 'kaucuk', pah=.02) for s in (-1, 1)]
    if no: y.yazi(str(no), 0, -.10, h + .95, .9, .8, stil='no')
    y.cek()
def cati2(y, x0, x1, y0, y1, H, Hm, renk=0xb9bfc1, hr=0x7a1f2b, isik=True, sed=False):  # iki eğimli ya da şed çatı
    if sed:
        n = max(2, round((x1 - x0) / 9)); w = (x1 - x0) / n
        for i in range(n):
            a = x0 + i * w; y.lev([(a, H), (a + w, H), (a, H + 2.6)], y0, y1, renk, 'panel', pah=0) if False else None; V = [(a, y0, H + 2.6), (a + w, y0, H), (a + w, y1, H), (a, y1, H + 2.6)]; m = np.array((2.6, 0, w)); m = m / np.linalg.norm(m); y.ekle('panel', V, [m] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)], C(renk)); V = [(a, y0, H), (a, y0, H + 2.6), (a, y1, H + 2.6), (a, y1, H)]; y.ekle('krom', V, [(-1, 0, 0)] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)], C(0x7f9fb0))
            for yy, ic in ((y0, -1), (y1, 1)): V = [(a, yy, H), (a + w, yy, H), (a, yy, H + 2.6)]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle('panel', V, [(0, ic, 0)] * 3, [(0, 0)] * 3, [(0, 1, 2)] if f[1] * ic > 0 else [(0, 2, 1)], C(0xd8dbd8))
        return
    ym = (y0 + y1) / 2; D = (y1 - y0) / 2; eg = (Hm - H) / D
    for s in (-1, 1):
        n = np.array((0, s * eg, 1.)); n /= np.linalg.norm(n); m = max(1, round((x1 - x0) / 12))
        for i in range(m):
            a, b = x0 - .3 + (x1 - x0 + .6) * i / m, x0 - .3 + (x1 - x0 + .6) * (i + 1) / m
            for qa, qb, c in ((0, .3, renk), (.3, .72, None if isik else renk), (.72, 1.02, renk)):
                for u0, u1, cc in (((a, a + (b - a) * .36, renk), (a + (b - a) * .36, a + (b - a) * .64, 0xa8c0cc), (a + (b - a) * .64, b, renk)) if c is None else ((a, b, c),)): V = [(u0, ym + s * qa * D, Hm - qa * (Hm - H)), (u1, ym + s * qa * D, Hm - qa * (Hm - H)), (u1, ym + s * qb * D, Hm - qb * (Hm - H)), (u0, ym + s * qb * D, Hm - qb * (Hm - H))]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle('panel', V, [n] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)] if f[2] > 0 else [(0, 2, 1), (0, 3, 2)], C(cc))
    for xx, ic in ((x0, -1), (x1, 1)): V = [(xx, y0, H), (xx, y1, H), (xx, ym, Hm)]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle('panel', V, [(ic, 0, 0)] * 3, [(0, 0)] * 3, [(0, 1, 2)] if f[0] * ic > 0 else [(0, 2, 1)], C(0xdfe2e0))
    for s, yy in ((-1, y0), (1, y1)): y.kutu(x0 - .3, x1 + .3, min(yy, yy + s * .3), max(yy, yy + s * .3), H - .25, H + .1, hr, pah=0)
    y.kutu(x0 - .3, x1 + .3, ym - .3, ym + .3, Hm - .02, Hm + .12, 0x9aa1a5, pah=0)
def catiekip(y, x0, x1, y0, y1, H, Hm, n=5, tohum=1, baca=0):  # çatı üstü klima santralleri, fanlar, bacalar
    g = np.random.default_rng(tohum); ym = (y0 + y1) / 2
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; s = (-1, 1)[i % 2]; q = .35; yy = ym + s * (y1 - y0) / 2 * q; z = Hm - q * (Hm - H); y.kutu(x - 1.8, x + 1.8, yy - 1.1, yy + 1.1, z - .2, z + 1.7, 0xc4c9cb, pah=.02); [y.sil(x + a, yy, z + 1.7, .42, .12, 'z', KOYU, 'boya', 20) for a in (-.9, .9)]; y.boru([(x + 1.8, yy, z + .9), (x + 3.0, yy, z + .9), (x + 3.0, yy, z - .2)], .32, 'galvaniz', 'galvaniz', 14)
    for i in range(baca): x = x0 + (x1 - x0) * (i + 1) / (baca + 1); yy = y1 - 2.0; y.sil(x, yy, H - .5, .42, 6.5, 'z', 'galvaniz', 'galvaniz', 24); y.sil(x, yy, H + 5.9, .48, .12, 'z', GRI, 'galvaniz', 24)
def citis(y, P, h=2.0, renk=0x3f4a50, adim=2.6):  # çit: direk + panel (tel)
    for (a, b), (c, d) in zip(P[:-1], P[1:]):
        L = math.hypot(c - a, d - b); n = max(1, round(L / adim)); [y.kutu(a + (c - a) * i / n - .03, a + (c - a) * i / n + .03, b + (d - b) * i / n - .03, b + (d - b) * i / n + .03, 0, h + .05, renk, pah=0) for i in range(n + 1)]; y.yuzey((a, b, .12), (c - a, d - b, 0), (0, 0, h - .15), renk, 'tel', cift=True); t = .02; [y.kutu(min(a, c) - t, max(a, c) + t, min(b, d) - t, max(b, d) + t, z, z + .04, renk, pah=0) for z in (.10, h - .04)]
FAB = dict(amb1=dict(W=104, D=50, H=9.4, Hm=11.6, on='k'), amb2=dict(W=104, D=50, H=9.4, Hm=11.6, on='d'), amb3=dict(W=104, D=50, H=9.4, Hm=11.6, on='g'), ek=dict(W=90, D=46, H=8.6, Hm=10.6, on='g'), film=dict(W=136, D=50, H=13.0, Hm=15.6, on='g'), pe=dict(W=90, D=46, H=12.6, Hm=15.0, on='g'), gravur=dict(W=90, D=44, H=8.2, Hm=10.0, on='b'), donusum=dict(W=110, D=50, H=10.6, Hm=12.8, on='g'))
def fab(y, ad):
    import hol2; pl = hol2.DUZ[ad](Y()); hr, isim = hol2.RENKH[ad]; q = FAB[ad]; W, D, H, Hm = q['W'], q['D'], q['H'], q['Hm']; x0, x1, y0, y1 = -W / 2 - .25, W / 2 + .25, -D / 2 - .25, D / 2 + .25; GV = {'film': 0xe3e6e8, 'pe': 0xdfe6e5, 'donusum': 0xe2e6df}.get(ad, 0xe8e9e6); ser = [(H - 1.9, H - .9, hr), (1.0, 1.25, hr)]
    for k, a0, a1, c, ic in (('x', x0, x1, y0, -1), ('x', x0, x1, y1, 1), ('y', y0, y1, x0, -1), ('y', y0, y1, x1, 1)): cephe(y, k, a0, a1, c, H, ic, GV, ser)
    cati2(y, x0, x1, y0, y1, H, Hm, hr=hr); catiekip(y, x0 + 4, x1 - 4, y0, y1, H, Hm, 7 if W > 100 else 5, 2, {'amb1': 3, 'amb2': 3, 'film': 4, 'pe': 2, 'gravur': 3, 'donusum': 2}.get(ad, 0)); KN = {'g': ('x', y0, -1), 'k': ('x', y1, 1), 'b': ('y', x0, -1), 'd': ('y', x1, 1)}
    for i, (a, b, w, h) in enumerate(pl['kapi']): k, c, ic = KN[a]; yukleme(y, k, b, c, ic, w, h, no=i + 1)
    y.kat(0, 0, W + .5, D + .5, 0, Hm)
    for i, (a, b) in enumerate(hol2.DOK[ad]):  # rampa: kapı oyuna ayrı model olarak konur; burada duvar üstü armatür ve saçak
        k, c, ic = KN[a]; yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(k, ic)]; y.it((b, c, 0) if k == 'x' else (c, b, 0), (0, 0, yon)); y.kutu(-2.9, 2.9, -2.4, 0, 5.15, 5.35, hr, pah=.01); [y.boru([(s_ * 2.6, 0, 6.4), (s_ * 2.6, -2.2, 5.35)], .04, GRI, 'celik', 8) for s_ in (-1, 1)]; y.cek()
    a, b = hol2.PKP[ad]; k, c, ic = KN[a]; yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(k, ic)]; y.it((b, c, 0) if k == 'x' else (c, b, 0), (0, 0, yon))
    y.kutu(-.62, .62, -1.25, 0, 0, 1.2, 0xa4a7a5, 'betonp', pah=.01); YN = -1 if (a in 'gb' and hol2.DOK[ad][-1][1] > b) or (a in 'kd' and hol2.DOK[ad][-1][1] < b) else 1
    YN = YN if a in 'gk' else YN
    for m in range(6): z_ = 1.2 - .2 * (m + 1); y.kutu(*sorted((YN * (.62 + .3 * m), YN * (.62 + .3 * (m + 1)))), -1.25, 0, 0, max(z_, .02), 0xa4a7a5, 'betonp', pah=.006) if z_ > .01 else None
    [y.boru(P, .022, SARI, 'boya', 8) for P in ([(-YN * .58, -1.2, 1.2), (-YN * .58, -1.2, 2.25), (YN * .62, -1.2, 2.25), (YN * 2.1, -1.2, 1.1), (YN * 2.1, -1.2, .1)], [(-YN * .58, -.05, 2.25), (-YN * .58, -1.2, 2.25)], [(YN * .62, -1.2, 1.2), (YN * .62, -1.2, 2.25)])]
    y.kutu(-.52, .52, -.05, .0, 1.2, 3.34, 0x0f7a45, pah=.01); y.kutu(-.22, .22, -.06, -.05, 2.55, 3.05, 0xa8c8d8, 'krom', pah=0); y.kutu(.30, .44, -.09, -.05, 2.18, 2.22, 'krom', 'krom', pah=0); y.yazi('PERSONEL', 0, -.03, 3.62, 1.1, .24, stil='yesil'); y.kutu(-.25, .25, -.16, 0, 3.86, 3.98, 0x2b2f33, pah=.01); y.grup('isik_kapi', (0, 0, 0), dict(tip='isik')); y.kutu(-.2, .2, -.13, -.03, 3.845, 3.86, 0xfff2d8, 'isikli', pah=0); y.ana(); y.kat(0, -.62, 1.3, 1.25, 0, 1.2); y.nokta('rampakapi', 0, -.7, 1.2, 0); y.meta['merdiven'] = [[round(float(v), 3) for v in y.dunya((YN * .62, -1.25, 1.2))], [round(float(v), 3) for v in y.dunya((YN * 2.42, 0, 0))]]; y.cek()
    # yüksek pencere şeritleri
    for k, c, ic, L in (('x', y0, -1, W), ('x', y1, 1, W)): [pencere(y, k, a, c, ic, H - 3.4, 4.6, 1.1) for a in np.arange(-L / 2 + 8, L / 2 - 5, 8)]
    # ofis bloğu: giriş kapısını ortalar, ön yüzde
    k, c, ic = KN[pl['giris'][0]]; gk = pl['giris'][1]; yon = {'g': 0, 'k': pi, 'b': -pi / 2, 'd': pi / 2}[pl['giris'][0]]; o = (gk, c, 0) if k == 'x' else (c, gk, 0); y.it(o, (0, 0, yon))  # yerel: ön -y
    OW = 26; katn = 3 if ad in ('amb1', 'film', 'amb2') else 2; HO = ofis(y, -OW / 2, OW / 2, -8.0, .0, katn, 0xf0f1ef, giris=0, hr=hr); y.yazi(isim, 0, -8.14, HO - 1.0 if False else HO + 1.35, 12 if len(isim) < 12 else 17, 1.5, stil='dev'); [y.kutu(s * 5 - .08, s * 5 + .08, -8.1, -7.9, HO + .2, HO + .7, GRI, pah=0) for s in (-1, 1)]; y.kat(0, -4.0, OW, 8.0, 0, HO); y.nokta('kapi', 0, -9.6, 0, 0)
    # bayraklar + saksı + giriş yolu
    for i, c2 in enumerate((hr, 0xf4f4f2, hr)): y.sil(-9 + i * 1.6, -14, 0, .05, 8.5, 'z', 0xe8eaea, 'krom', 12); y.it((-9 + i * 1.6, -14, 0)); y.kutu(.05, 1.65, -.01, .01, 6.9, 8.0, c2, 'bez', pah=0); i == 0 and (y.sil(.72, -.012, 7.45, .27, .024, 'y', 0xffffff, 'bez', 22, ort=True) if False else None); y.cek()
    for s in (-1, 1): y.kutu(s * 4.5 - 1.2, s * 4.5 + 1.2, -11.2, -10.4, 0, .55, 0x8d9294, 'betonp', pah=.03); y.kutu(s * 4.5 - 1.1, s * 4.5 + 1.1, -11.1, -10.5, .55, .95, 0x3f6a35, 'bez', pah=.12); y.kat(s * 4.5, -10.8, 2.4, .8, 0, 1)
    y.cek()
    # fabrikaya özel dış ekipman
    SX = lambda x, yy, r, h, renk, ad_=None: (y.sil(x, yy, 1.6, r, h, 'z', renk, 'galvaniz', 34), y.torna(x, yy, 1.6 + h, [(r, 0), (r * .4, r * .45), (0, r * .5)], 'z', renk, 'galvaniz', 34), y.torna(x, yy, .2, [(.2, 0), (r, 1.4)], 'z', renk, 'galvaniz', 30), [y.boru([(x + math.cos(a) * r * .9, yy + math.sin(a) * r * .9, 0), (x + math.cos(a) * r * .9, yy + math.sin(a) * r * .9, 1.8)], .09, GRI, 'celik', 8) for a in (.78, 2.35, 3.93, 5.5)], ad_ and y.yazi(ad_, x, yy - r - .04, 1.6 + h * .62, 1.7, .6, stil='mavi'), y.kat(x, yy, 2 * r, 2 * r, 0, h + 2))
    if ad == 'film': [SX(x1 + 4.5, -16 + i * 4.6, 1.9, 13, 0xd9dddf, f'PP {i+1}') for i in range(7)]
    if ad == 'pe': [SX(x0 - 4.0, -4 + i * 4.2, 1.7, 11, 0xd9dddf, f'PE {i+1}') for i in range(6)]
    if ad == 'donusum':
        import hol_yardim as HY
        for i in range(14):
            for j in range(2): [HY.balya(y, x0 - 14 + j * 1.3, -18 + i * 1.3, k * 1.0, 1.2, 1.1, 1.0) for k in range(1 + (i * 7 + j) % 3)]
        y.kat(x0 - 13.3, -9.5, 2.8, 18.5, 0, 3); SX(x1 + 4.0, 8, 1.8, 9, 0xd9dddf, 'R-PE 1'); SX(x1 + 4.0, 13, 1.8, 9, 0xd9dddf, 'R-PE 2')
    if ad in ('gravur',): [SX(x1 + 3.5, 6 + i * 3.4, 1.2, 5, 0xdfe6e8, t) for i, t in enumerate(('ASİT', 'KOSTİK'))]
    if ad in ('amb2',): [SX(-W / 2 + 12 + i * 4, y0 - 3.4, 1.4, 6, 0xe2e8ea, 'SOLVENT') for i in range(3)]
    return y
def _tip(f):
    f.tip = 1; return f
def tesis(y, no):
    """Çevredeki kurgusal tesisler. Ön yüz -y. Ayak izi ~60x38."""
    T = [dict(W=62, D=36, H=8, Hm=10.2, g=0xd9dcdb, h=0x2a5a8a, o=(2, 18), sed=0), dict(W=54, D=40, H=7, Hm=7, g=0xcfc8ba, h=0x8a4a2a, o=(2, 14), sed=1), dict(W=66, D=38, H=9.5, Hm=10.4, g=0x50585e, h=0xe0801a, o=(2, 22), sed=0), dict(W=58, D=34, H=6.6, Hm=8.4, g=0xe6e4dc, h=0x2f7a4a, o=(1, 16), sed=0), dict(W=50, D=42, H=11, Hm=12.6, g=0xc4ced4, h=0xb02a2a, o=(3, 16), sed=0), dict(W=60, D=38, H=7.5, Hm=7.5, g=0xdcd6c8, h=0x3a4a5a, o=(2, 12), sed=1), dict(W=70, D=34, H=8.5, Hm=10, g=0xe9eaea, h=0x6a2a6a, o=(2, 26), sed=0), dict(W=48, D=36, H=7.2, Hm=9, g=0xb9c2b9, h=0x2a6a6a, o=(1, 20), sed=0)][no]
    W, D, H, Hm = T['W'], T['D'], T['H'], T['Hm']; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    for k, a0, a1, c, ic in (('x', x0, x1, y0, -1), ('x', x0, x1, y1, 1), ('y', y0, y1, x0, -1), ('y', y0, y1, x1, 1)): cephe(y, k, a0, a1, c, H, ic, T['g'], [(H - 1.1, H - .4, T['h'])], oluk=2.4)
    cati2(y, x0, x1, y0, y1, H, Hm, hr=T['h'], sed=bool(T['sed'])); (not T['sed']) and catiekip(y, x0 + 4, x1 - 4, y0, y1, H, Hm, 3, no, no % 3)
    if T['sed']: [y.sil(x0 + 8 + i * 20, y1 - 3, H, .5, 7, 'z', 0x9a4a3a, 'panel', 20) for i in range(1 + no % 2)]
    ow = T['o'][1]; s = -1 if no % 2 else 1; xo = s * (W / 2 - ow / 2 - 1.5); HO = ofis(y, xo - ow / 2, xo + ow / 2, y0 - 6, y0, T['o'][0], 0xe9e9e6 if no != 2 else 0x3a4248, giris=xo, hr=T['h']); [yukleme(y, 'x', -s * (W / 2 - 6 - i * 6.5), y0, -1, 3.6, 3.9, no=i + 1) for i in range(3)]; [pencere(y, 'x', a, y1, 1, H - 3, 4, 1) for a in np.arange(x0 + 6, x1 - 4, 9)]; [pencere(y, 'y', a, xx, ic, H - 3, 4, 1) for xx, ic in ((x0, -1), (x1, 1)) for a in np.arange(y0 + 6, y1 - 4, 9)]
    y.kat(0, 0, W, D, 0, Hm); y.kat(xo, y0 - 3, ow, 6, 0, HO); return y
for _i in range(8): globals()[f'tesis{_i}'] = (lambda n: lambda y: tesis(y, n))(_i)
# uret.bul() metinde 'def ad(y' arar:
def fab_amb1(y): return fab(y, 'amb1')
def fab_amb2(y): return fab(y, 'amb2')
def fab_amb3(y): return fab(y, 'amb3')
def fab_ek(y): return fab(y, 'ek')
def fab_film(y): return fab(y, 'film')
def fab_pe(y): return fab(y, 'pe')
def fab_gravur(y): return fab(y, 'gravur')
def fab_donusum(y): return fab(y, 'donusum')
def tesis0(y): return tesis(y, 0)
def tesis1(y): return tesis(y, 1)
def tesis2(y): return tesis(y, 2)
def tesis3(y): return tesis(y, 3)
def tesis4(y): return tesis(y, 4)
def tesis5(y): return tesis(y, 5)
def tesis6(y): return tesis(y, 6)
def tesis7(y): return tesis(y, 7)
def tir(y):  # çekici + dorse
    AK = 0x1d55a5; y.kutu(2.2, 4.1, -1.2, 1.2, .95, 3.3, AK, pah=.10); y.lev([(4.05, 1.0), (4.45, 1.0), (4.45, 1.9), (4.10, 3.1), (4.05, 3.1)], -1.18, 1.18, AK, pah=.05); y.yuzey((4.47, -1.05, 1.95), (0, 2.1, 0), (-.34, 0, 1.05), 0x22323c, 'krom'); [y.yuzey((2.9, s * 1.215, 1.9), (1.0 if s < 0 else -1.0, 0, 0), (0, 0, .9), 0x22323c, 'krom') if s < 0 else y.yuzey((3.9, 1.215, 1.9), (-1.0, 0, 0), (0, 0, .9), 0x22323c, 'krom') for s in (-1, 1)]; y.kutu(.2, 4.5, -1.1, 1.1, .55, .95, 0x2b2f33, pah=.03); [y.sil(4.46, s * .85, .85, .13, .03, 'x', 0xfff4dc, 'isikli3', 18) for s in (-1, 1)]
    y.kutu(-9.4, 2.0, -1.27, 1.27, 1.15, 3.95, 0xe9eaea, pah=.03); y.kutu(-9.4, 2.0, -1.29, 1.29, 1.15, 1.30, 0x50565c, pah=.01); y.kutu(-9.2, 1.8, -.5, .5, .85, 1.15, 0x2b2f33, pah=.02); y.yazi('LOJİSTİK', -3.7, -1.285, 2.6, 5.5, 1.2, stil='mavi'); y.yazi('LOJİSTİK', -3.7, 1.285, 2.6, 5.5, 1.2, pi, 'mavi'); [y.kutu(-9.43, -9.40, s * 1.05 - .14, s * 1.05 + .14, 1.16, 1.28, 0xc01818, 'isikli3', pah=0) for s in (-1, 1)]
    for x in (3.55, .95, -6.2, -7.5, -8.8): [(y.sil(x, s * 1.0, .5, .5, .30, 'y', 0x1b1c1e, 'kaucuk', 30, pah=.03, ort=True), y.sil(x, s * 1.14, .5, .26, .04, 'y', 0xc9cdcf, 'krom', 20, ort=True)) for s in (-1, 1)]
    y.kat(-2.5, 0, 14, 2.6, 0, 4); return y
def tramvay(y):
    AK = 0x0f5a8a; L = 30
    for i in range(3):
        a = -L / 2 + i * L / 3 + .25; b = a + L / 3 - .5; y.kutu(a, b, -1.3, 1.3, .55, 3.25, 0xe9ecee, pah=.12); y.kutu(a, b, -1.315, 1.315, .55, 1.15, AK, pah=.02); [y.yuzey((a + .35, -1.32, 1.35), (b - a - .7, 0, 0), (0, 0, 1.25), 0x1f2d36, 'krom') if s < 0 else y.yuzey((b - .35, 1.32, 1.35), (-(b - a - .7), 0, 0), (0, 0, 1.25), 0x1f2d36, 'krom') for s in (-1, 1)]; [y.kutu(q - .03, q + .03, s * 1.33 - .01, s * 1.33 + .01, .6, 2.7, 0x8d9497, pah=0) for s in (-1, 1) for q in np.linspace(a + 1.5, b - 1.5, 5)]; y.kutu(a + 1.5, b - 1.5, -.9, .9, 3.25, 3.55, 0xb9c0c4, pah=.03); i < 2 and y.kutu(b - .05, b + .55, -1.15, 1.15, .6, 3.15, 0x3a4045, 'kaucuk', pah=.02); y.kutu(a + 1, b - 1, -1.0, 1.0, .15, .55, 0x2b2f33, pah=.02)
    for s in (-1, 1): x = s * L / 2; y.lev([(x - s * .3, .6), (x + s * .55, .75), (x + s * .5, 1.5), (x - s * .1, 3.2), (x - s * .3, 3.2)][::s], -1.28, 1.28, 0xe9ecee, pah=.04); V = [(x + s * .53, -1.1, 1.5), (x + s * .53, 1.1, 1.5), (x + s * .02, 1.0, 2.9), (x + s * .02, -1.0, 2.9)]; n = np.array((s * .94, 0, .34)); f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle('krom', V, [n] * 4, [(0, 0)] * 4, [(0, 1, 2), (0, 2, 3)] if np.dot(f, n) > 0 else [(0, 2, 1), (0, 3, 2)], C(0x1f2d36)); y.yazi('ÇİĞLİ', x + s * .30, 0, 2.98, .9, .2, s * pi / 2, 'koyu')
    y.boru([(-.6, 0, 3.55), (.2, 0, 4.2), (-.3, 0, 5.3)], .03, KOYU, 'celik', 6); y.boru([(-.3, -.7, 5.3), (-.3, .7, 5.3)], .03, KOYU, 'celik', 6); return y
def durak(y):
    y.kutu(-2.2, 2.2, .6, .72, 0, 2.5, 0x3a4248, pah=.01); y.yuzey((-2.1, .58, .4), (4.2, 0, 0), (0, 0, 1.9), 0x9fc4d4, 'cam', cift=True); y.kutu(-2.4, 2.4, -.9, .85, 2.5, 2.62, 0x3a4248, pah=.02); [y.sil(s * 2.1, -.75, 0, .05, 2.5, 'z', 0x3a4248, 'boya', 12) for s in (-1, 1)]; y.kutu(-1.5, 1.5, .1, .5, .42, .48, 0xa07a4a, 'ahsap', pah=.01); [y.kutu(a - .03, a + .03, .15, .45, 0, .42, GRI, pah=0) for a in (-1.3, 1.3)]; y.yazi('DURAK', 0, -.92, 2.56, 1.2, .2, stil='mavi'); y.kat(0, .65, 4.4, .2, 0, 2.5); return y
def sokaklambasi(y):
    y.sil(0, 0, 0, .09, 8.2, 'z', 0x8d9497, 'boya', 12, r2=.055); y.sil(0, 0, 0, .18, .35, 'z', 0x6d757a, 'boya', 14); y.boru([(0, 0, 8.1), (.5, 0, 8.6), (1.9, 0, 8.75)], .045, 0x8d9497, 'boya', 8); y.kutu(1.5, 2.3, -.16, .16, 8.66, 8.80, 0x6d757a, pah=.02); y.kutu(1.55, 2.25, -.12, .12, 8.645, 8.66, 0xfff0d0, 'isikli3', pah=0); return y
def aydinlatma(y): return sokaklambasi(y)
def refuj(y): return y
