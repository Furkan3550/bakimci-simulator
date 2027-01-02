# Fabrika holleri: kabuk + odalar + yerleşim + ışık pişirme. python3 hol2.py <hol> [on|pisir|hizli]
from uret import *
import esya2 as E2
from ortak import *
VH = VERI + 'hol/'
RENKH = dict(amb1=(0x7a1f2b, 'AMBALAJ 1'), amb2=(0x1c4f8a, 'AMBALAJ 2'), amb3=(0x2a6a3c, 'AMBALAJ 3'), ek=(0xb5651d, 'EK AMBALAJ'), film=(0x17497f, 'FİLM FABRİKASI'), pe=(0x0f6e6a, 'POLİETİLEN FABRİKASI'), gravur=(0x5b2c6f, 'GRAVÜR FABRİKASI'), donusum=(0x2f7a3a, 'GERİ DÖNÜŞÜM FABRİKASI'))
def cizgi(y, x0, y0, x1, y1, renk=SARI, z=.004):
    st, y.st = y.st, [y.st[0]]
    a, b = min(x0, x1), max(x0, x1); c, d = min(y0, y1), max(y0, y1); y.ekle('cizgi', [(a, c, z), (b, c, z), (b, d, z), (a, d, z)], [(0, 0, 1)] * 4, [(a, c), (b, c), (b, d), (a, d)], [(0, 1, 2), (0, 2, 3)], C(renk)); y.st = st
def sorted_x(y, x0, y0, x1, y1):  # cizgi() dünya ekseninde çalışır: yerel kutuyu dünyaya çevir
    a, b = y.dunya((x0, y0, 0)), y.dunya((x1, y1, 0)); y_ = [float(a[0]), float(a[1]), float(b[0]), float(b[1])]; return y_
def duvarh(y, k, a0, a1, c, H, bos, renk, t=.02, ic=1, serit=None, oluk=1.2, alt=0xb9bdbc, yuk0=0):
    """Tek yüzlü iç duvar; k: 'x' (y=c düzlemi, x boyunca) ya da 'y'. ic: yüzün baktığı yön (+1/-1). bos: [(a,b,z0,z1)] açıklıklar."""
    X = [(a0, a1, yuk0, H)]
    for p, q, z0, z1 in bos:
        N = []
        for r in X:
            if q <= r[0] or p >= r[1] or z1 <= r[2] or z0 >= r[3]: N.append(r); continue
            if p > r[0]: N.append((r[0], p, r[2], r[3]))
            if q < r[1]: N.append((q, r[1], r[2], r[3]))
            if z0 > r[2]: N.append((max(p, r[0]), min(q, r[1]), r[2], z0))
            if z1 < r[3]: N.append((max(p, r[0]), min(q, r[1]), z1, r[3]))
        X = N
    def lev(a, b, z0, z1, c_, cc):
        V = [(a, c_, z0), (b, c_, z0), (b, c_, z1), (a, c_, z1)] if k == 'x' else [(c_, a, z0), (c_, b, z0), (c_, b, z1), (c_, a, z1)]; n = (0, ic, 0) if k == 'x' else (ic, 0, 0); f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); F = [(0, 1, 2), (0, 2, 3)] if np.dot(f, n) > 0 else [(0, 2, 1), (0, 3, 2)]; y.ekle('panel', V, [n] * 4, [(0, 0)] * 4, F, C(cc))
    for a, b, z0, z1 in X:
        for zz0, zz1, cc in ((z0, min(z1, 1.1), alt), (max(z0, 1.1), z1, renk)):
            if zz1 - zz0 < .01: continue
            n = max(1, round((b - a) / 6)); [lev(a + (b - a) * i / n, a + (b - a) * (i + 1) / n, zz0, zz1, c, cc) for i in range(n)]
        if oluk and z1 > 1.2: [lev(q - .012, q + .012, max(z0, 1.1), z1, c + ic * .003, int(renk) - 0x202020 if renk > 0x808080 else renk) for q in np.arange(math.ceil(a / oluk) * oluk, b - .05, oluk)]
        if serit and z0 < serit[0] and z1 > serit[1]: lev(a, b, serit[0], serit[1], c + ic * .005, serit[2])
def dortgenkapi(y, k, a, c, ic, w, h, renk, tip='seksiyonel', ad=None):
    """Kapı görünüşü: tip seksiyonel / personel / cam."""
    yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(k, ic)]; o = (a, c, 0) if k == 'x' else (c, a, 0); y.it(o, (0, 0, yon))  # yerel: yüz -y
    if tip == 'seksiyonel':
        n = max(4, round(h / .55)); [y.kutu(-w / 2, w / 2, -.05, -.01, h * i / n + .006, h * (i + 1) / n - .006, renk, pah=.006) for i in range(n)]; [y.kutu(-w / 2 + (j + .5) * w / 4 - .32, -w / 2 + (j + .5) * w / 4 + .32, -.055, -.05, h * 3 / n + .12, h * 4 / n - .12, 0xa8c8d8, 'isikli3', pah=0) for j in range(4)]; [y.kutu(s * (w / 2 + .09) - .09, s * (w / 2 + .09) + .09, -.10, 0, 0, h + .2, ANT, pah=.006) for s in (-1, 1)]; y.kutu(-w / 2 - .18, w / 2 + .18, -.10, 0, h, h + .22, ANT, pah=.006); [y.kutu(s * (w / 2 + .45) - .09, s * (w / 2 + .45) + .09, -.55, -.37, 0, 1.0, SARI, pah=.01) for s in (-1, 1)]; y.kat(0, 0, w, .15, 0, h)
    elif tip == 'personel': y.kutu(-w / 2, w / 2, -.045, -.01, .0, h, renk, pah=.004); [y.kutu(s * (w / 2 + .035) - .035, s * (w / 2 + .035) + .035, -.06, 0, 0, h + .07, ANT, pah=.004) for s in (-1, 1)]; y.kutu(-w / 2, w / 2, -.06, 0, h, h + .07, ANT, pah=.004); y.kutu(w / 2 - .18, w / 2 - .05, -.085, -.07, .98, 1.01, 'krom', 'krom', pah=.002); y.kutu(-.22, .22, -.05, -.045, h - .75, h - .25, 0xa8c8d8, 'isikli3', pah=0); y.kat(0, 0, w, .1, 0, h)
    elif tip == 'cam':
        [y.kutu(q - .035, q + .035, -.09, 0, 0, h, ANT, pah=.005) for q in (-w / 2, 0, w / 2)]; y.kutu(-w / 2, w / 2, -.09, 0, h - .07, h, ANT, pah=.005); y.kutu(-w / 2, w / 2, -.09, 0, 0, .10, ANT, pah=.005); [y.kutu(a + .04, b - .04, -.05, -.04, .1, h - .07, 0xa9cbdc, 'isikli3', pah=0) for a, b in ((-w / 2, 0), (0, w / 2))]; [y.boru([(s * .09, -.09, .8), (s * .09, -.14, .8), (s * .09, -.14, 1.4), (s * .09, -.09, 1.4)], .014, 'krom', 'krom', 8) for s in (-1, 1)]; y.kutu(-.42, .42, -.12, -.08, h + .12, h + .34, 0x0f8a4a, 'isikli', pah=.004); y.yazi('ÇIKIŞ', 0, -.122, h + .23, .76, .18, stil='yesil'); y.kat(0, 0, w, .15, 0, h)
    if ad: y.yazi(ad, 0, -.02, h + .5, min(2.2, w), .34, stil='koyu')
    y.cek()
def kafes(y, W, D, H, Hm, aks):  # çatı makasları (kafes kiriş) + aşıklar + çatı sacı
    n = max(2, round(W / aks)); eg = (Hm - H) / (D / 2); CK = 0x8f979c; top = lambda q: Hm - .28 - abs(q) * eg; ana = lambda a, b, h, w, r=CK: y.ikiris(*a, *b, h, w, r, 'boya2')
    for i in range(n + 1):
        x = -W / 2 + .12 + (W - .24) * i / n; zb = H - .55
        y.kutu(x - .07, x + .07, -D / 2, D / 2, zb - .09, zb + .03, CK, 'boya2', pah=0); [y.lev([(0, 0)] * 3, 0, 0) if False else None for _ in ()]
        for s in (-1, 1): L = math.hypot(D / 2, D / 2 * eg); y.it((x, 0, top(0)), (-s * math.atan(eg), 0, 0)); y.kutu(-.07, .07, 0 if s > 0 else -L, L if s > 0 else 0, -.10, .02, CK, 'boya2', pah=0); y.cek()
        m = max(6, round(D / 3.2)); m += m % 2
        for j in range(m):
            a = -D / 2 + D * j / m; b = a + D / m; p, q = ((x, a, zb), (x, (a + b) / 2, top((a + b) / 2) - .05)), ((x, (a + b) / 2, top((a + b) / 2) - .05), (x, b, zb))
            for u, v in (p, q): y.boru([u, v], .032, CK, 'boya2', 6, kap=False)
    for s in (-1, 1):
        for q in np.arange(1.0, D / 2, 2.05): z = Hm - q * eg - .16; y.kutu(-W / 2, W / 2, s * q - .035, s * q + .035, z - .10, z + .10, 0xa9b0b4, 'boya2', pah=0)
        # sac: iç yüz; ışıklıklar
        k0 = 0
        for xa, xb, isk in [(u, v, t) for i in range(n) for (u, v, t) in ((-W / 2 + W * i / n, -W / 2 + W * (i + .32) / n, 0), (-W / 2 + W * (i + .32) / n, -W / 2 + W * (i + .68) / n, 1), (-W / 2 + W * (i + .68) / n, -W / 2 + W * (i + 1) / n, 0))]:
            for qa, qb, isk2 in ((0, D * .12, 0), (D * .12, D * .38, isk), (D * .38, D / 2, 0)):
                V = [(xa, s * qa, Hm - qa * eg), (xb, s * qa, Hm - qa * eg), (xb, s * qb, Hm - qb * eg), (xa, s * qb, Hm - qb * eg)]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); F = [(0, 1, 2), (0, 2, 3)] if f[2] < 0 else [(0, 2, 1), (0, 3, 2)]; y.ekle('isikli2' if isk2 else 'tavan', V, [(0, 0, -1)] * 4, [(0, 0)] * 4, F, C(0xd4e6f4 if isk2 else 0xd9dddd))
                if isk2: y.isiklar.append(((xa + xb) / 2, s * (qa + qb) / 2, Hm - (qa + qb) / 2 * eg - .35, xb - xa, qb - qa, 900 * (xb - xa) * (qb - qa) / 26, (.80, .90, 1.0)))
def oda(y, x0, x1, y0, y1, H, ad, renk, kapi, cam=False, sol=True, sag=True, hk=None, ky=1, oz=None):
    """Kuzey duvarına dayalı oda: ön duvar y=y0'da. kapi=(merkez,genişlik,yükseklik)."""
    t = .10; kx, kw, kh = kapi; bw = [(kx - kw / 2, kx + kw / 2, 0, kh)]; cw = []
    if cam: cw = [(a + .08, b - .08, 1.0, 2.5) for a, b in ((x0, kx - kw / 2), (kx + kw / 2, x1)) if b - a > 1]
    for ic, c in ((-1, y0), (1, y0 + t)): duvarh(y, 'x', x0, x1, c, H, bw + cw, 0xe4e7e6, ic=ic, oluk=0)
    y.kutu(x0, x1, y0, y0 + t, H, H + .06, ANT, pah=0)
    for a, b, z0, z1 in cw: y.yuzey((a, y0 + t / 2, z0), (b - a, 0, 0), (0, 0, z1 - z0), 0xcfe3ea, 'cam', cift=True); [y.kutu(q - .03, q + .03, y0 - .01, y0 + t + .01, z0, z1, ANT, pah=0) for q in np.linspace(a, b, max(2, round((b - a) / 1.5) + 1))]; [y.kutu(a, b, y0 - .01, y0 + t + .01, q - .03, q + .03, ANT, pah=0) for q in (z0, z1)]
    for s in (-1, 1): y.kutu(kx + s * kw / 2 - .04, kx + s * kw / 2 + .04, y0 - .02, y0 + t + .02, 0, kh + .04, renk, pah=0)
    y.kutu(kx - kw / 2, kx + kw / 2, y0 - .02, y0 + t + .02, kh, kh + .08, renk, pah=0); y.yazi(ad, kx, y0 - .03, kh + .42, min(3.0, max(kw + .6, 2.0)), .48, stil='tabela')
    for v, xx in ((sol, x0), (sag, x1)):
        if v: [duvarh(y, 'y', y0, y1, xx + d * t / 2, H, [], 0xe4e7e6, ic=d, oluk=0) for d in (-1, 1)]; y.kutu(xx - t / 2, xx + t / 2, y0, y1, H, H + .06, ANT, pah=0); y.kat(xx, (y0 + y1) / 2, t, y1 - y0, 0, H)
    if kx - kw / 2 - x0 > .05: y.kat((x0 + kx - kw / 2) / 2, y0 + t / 2, kx - kw / 2 - x0, t, 0, H)
    if x1 - kx - kw / 2 > .05: y.kat((x1 + kx + kw / 2) / 2, y0 + t / 2, x1 - kx - kw / 2, t, 0, H)
    cizgi(y, x0 + .1, y0 + .2, x1 - .1, y1 - .1, oz or 0x8d979c, .002); y.meta.setdefault('odalar', []).append([ad.split('|')[0], round(x0, 2), round(-y1, 2), round(x1, 2), round(-y0, 2)])
def odalar(y, W, D, H, liste, hr):
    """Kuzey duvarı oda sırası; liste: [(tür, genişlik)], soldan sağa. Tür None = boşluk."""
    x = -W / 2; yk = D / 2; y0 = yk - 8.0; hr_ = min(H - .9, 6.4); Y_ = []; AD = dict(scada=('KUMANDA ODASI|SCADA', 2.6), atolye=('BAKIM ATÖLYESİ|Takım, LOTO, yedek parça', 3.0), pano=('ELEKTRİK ODASI|400 V ana pano', 2.0), kompresor=('KOMPRESÖR DAİRESİ|Basınçlı hava 7 bar', 2.6), chiller=('SOĞUTMA|Soğutma grubu ve pompalar', 2.6), kazan=('KAZAN DAİRESİ|Kızgın yağ 240 °C', 3.0), boya=('MÜREKKEP HAZIRLAMA|Karıştırma ve viskozite', 3.0))
    yer = dict(scada=(0, 3.0, .0), atolye=(1.9, 2.1, 0), pano=(-1.35, .82, 0), kompresor=(-1.45, 1.6, 0), chiller=(-1.35, 1.55, 0), kazan=(-1.8, 5.0, 0)); onc = False
    for i, (t, w) in enumerate(liste):
        if t is None: x += w; onc = False; continue
        a, b = x, x + w; c = (a + b) / 2; alt = t in ('scada', 'atolye'); oda(y, a, b, y0, yk, 3.3 if alt else hr_, AD[t][0], hr, (c, AD[t][1], 2.3 if alt else 2.9), cam=alt, sol=not onc and a > -W / 2 + .1, sag=b < W / 2 - .1, oz={'kazan': 0xa8645a, 'pano': 0xb59a4a, 'kompresor': 0x6a8fb0, 'chiller': 0x5f9a80, 'scada': 0x5a6a78, 'atolye': 0x6f7f8a, 'boya': 0x9a8fa8}[t]); onc = True
        if t in yer: dx, dy, yon = yer[t]; Y_.append((t, c + dx, yk - dy, 0))
        if t == 'boya':
            for k in range(int((w - 1.5) / 1.15)): E2.boyakazan(y, a + 1.0 + k * 1.15, yk - 1.0, MUREKKEP[k % 10])
            E2.ibc(y, a + 1.0, yk - 3.2, 0, sivi=0xd8e2e6); E2.masa(y, b - 1.2, yk - 3.0, pi, 1.5)
        x = b
    return Y_
DUZ = {}
# yükleme rampaları: hol -> [(duvar, konum)] ; PKP: rampa yanındaki personel kapısı
DOK = dict(amb1=[('d', -11)], amb2=[('b', -17)], amb3=[('k', -16), ('k', -8)], ek=[('k', -8.18)], film=[('k', -8), ('k', 0)], pe=[('d', -9.5)], gravur=[('d', -9.5)], donusum=[('d', -9.5)])
PKP = dict(amb1=('d', -5.0), amb2=('b', -12.2), amb3=('k', -1.6), ek=('k', -1.9), film=('k', 6.0), pe=('d', -5.0), gravur=('d', -5.0), donusum=('d', -5.0))
def duz(ad): 
    def f(g): DUZ[ad] = g; return g
    return f
# her plan: dict(W,D,H,Hm,oda=[...],yer=[(makine,x,y,yon)],giris=(kenar,konum), kapi=[(kenar,konum,w,h)], ek=fonksiyon)
def rafdizi(y, x0, x1, ys, kat=4, **k): [E2.raf2(y, x0, x1, q, kat, cift=True, tohum=i + 3, **k) for i, q in enumerate(ys)]
@duz('amb1')
def _(y):
    for k in range(5): E2.silindirrafi(y, -42.5 + k * 2.4, -19.5, 0, (6, 4), f'gravur{1 + k % 5}')
    E2.raf2(y, -28, -14, -24.2, 4, tohum=1); E2.raf2(y, -12, 12, -24.2, 4, tohum=2); rafdizi(y, 24.5, 48, (-23.0, -18.6), 4)
    for k in range(6): E2.bobinpalet(y, 25.5 + k * 1.7, -12.6, (1, 1), .44, .95, 1, ('bobinB', 'bobinS')[k % 2]) if False else bobinpalet(y, 25.5 + k * 1.7, -12.8, (1, 1), .40, .95, 1, ('bobinB', 'bobinS')[k % 2])
    for k in range(4): E2.ibc(y, -49.5, -20.5 + k * 1.5, pi / 2, sivi=(0xe0e6e8, 0xd8dcc8)[k % 2])
    return dict(W=104, D=50, H=9.4, Hm=11.6, oda=[('scada', 9.5), ('atolye', 15), ('boya', 14), (None, 10.5), (None, 6.5), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5), ('kazan', 11.5)], giris=('k', 0), kapi=[('b', -12, 4.5, 4.6), ('g', 18, 4.5, 4.6)],
        yer=[('tifdruk', -31, 6.6, 0), ('tifdruk', 22, 6.6, 0), ('tifdruk', -31, -6.6, pi), ('laminasyons', 3, -6.4, pi), ('laminasyons', 3, -16.4, pi), ('aktarma', 18.5, -5.6, pi), ('aktarma', 18.5, -14.6, pi), ('laminasyon', 33, -6.4, pi)])
@duz('amb2')
def _(y):
    for k in range(7): E2.silindirrafi(y, -38 + k * 2.4, -19.6, 0, (6, 4), f'gravur{1 + k % 5}')
    E2.raf2(y, -28, 12, -24.2, 4, tohum=1); rafdizi(y, 24.5, 48, (-23.0, -18.4, -13.8), 4); [E2.ibc(y, -47 + k * 1.6, 12.6, 0, sivi=MUREKKEP[k % 10]) for k in range(9)]; [E2.silindirrafi(y, -28 + k * 2.4, 12.8, 0, (6, 3), 'celik') for k in range(5)]; [E2.masa(y, -12 + k * 2.4, 12.8, 0, 1.9, k == 1) for k in range(3)]
    return dict(W=104, D=50, H=9.4, Hm=11.6, oda=[('scada', 9.5), ('atolye', 15), ('boya', 16), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5), ('kazan', 11.5)], giris=('d', 0), kapi=[('d', -12, 4.5, 4.6), ('g', 17, 4.5, 4.6)],
        yer=[('flekso', -41, 5.6, 0), ('flekso', -18, 5.6, 0), ('flekso', 5, 5.6, 0), ('flekso', 28, 5.6, 0), ('tifdruk6', -36, -6.6, pi), ('laminasyon', -9.5, -6.2, pi), ('laminasyon', -9.5, -15.8, pi), ('laminasyon', 7.5, -6.2, pi), ('aktarma', 20.5, -5.6, pi), ('aktarma', 6, -15.0, pi)])
@duz('amb3')
def _(y):
    rafdizi(y, 6.5, 48, (-22.6, -18.0, -13.4, -8.8), 4, dolu=.86); [bobinpalet(y, -48 + k * 1.75, -16.0, (4, 3), .13, .25, 3, ('bobinB', 'bobinS', 'bobinM')[k % 3]) for k in range(12)]; [bobinpalet(y, -48 + k * 1.75, -13.6, (3, 2), .18, .32, 2, ('bobinB', 'bobinS', 'bobinM')[(k + 1) % 3], strec=k % 3 == 0) for k in range(12)]; E2.raf2(y, -50, -8, -24.2, 4, tohum=8)
    [E2.masa(y, -45 + k * 6, 13.6, 0, 1.9, k % 2 == 0) for k in range(7)]; [E2.dolap(y, -42 + k * 6, 13.9, 0, (0x2f5f8f, 0x6a7a86)[k % 2], ad=('BIÇAK', 'MASURA', 'TAKIM', 'ETİKET')[k % 4]) for k in range(7)]
    return dict(W=104, D=50, H=9.4, Hm=11.6, oda=[('scada', 9.5), ('atolye', 15), (None, 40), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5)], giris=('g', 0.5), kapi=[('g', -20, 4.5, 4.6), ('d', -3.2, 4.5, 4.6), ('b', -11, 4.5, 4.6)],
        yer=[('dilme', -44.5, 5.0, 0), ('dilme', -33.5, 5.0, 0), ('dilme', -22.5, 5.0, 0), ('dilme', -11.5, 5.0, 0), ('dilme', -.5, 5.0, 0), ('dilme', 10.5, 5.0, 0), ('lazer', 22, 5.4, 0), ('lazer', 32.5, 5.4, 0), ('aktarma', -45, -5.2, pi), ('aktarma', -36, -5.2, pi), ('strec', -22, -6, pi), ('strec', -15, -6, pi), ('agv', 42, 4.6, 0), ('agv', 47, 4.6, 0)])
@duz('ek')
def _(y):
    rafdizi(y, 8, 42, (-20.6, -16.0), 4); E2.raf2(y, -43, -5, -22.2, 4, tohum=4); [bobinpalet(y, 9 + k * 2.1, -10.8, (1, 1), .42, .95, 1, 'bobinB') for k in range(8)]
    for k in range(6): E2.masa(y, -41 + k * 4.0, -12.4, pi, 2.2, k % 3 == 0); E2.paletk(y) if False else None
    for k in range(8): y.it((-41.5 + k * 3.6, -16.6, 0)); E2.paletk(y); y.kutu(-.55, .55, -.37, .37, .145, .145 + .3 * (1 + k % 3), 0xc09868, 'bez', pah=.01); y.kat(0, 0, 1.2, .8, 0, 1); y.cek()
    return dict(W=90, D=46, H=8.6, Hm=10.6, oda=[('scada', 9.5), ('atolye', 15), (None, 28.5), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5)], giris=('g', 1.5), kapi=[('g', -24, 4.5, 4.4), ('d', -8, 4.5, 4.4), ('b', -9, 4.5, 4.4)],
        yer=[('wicket', -39, 4.4, 0), ('wicket', -27, 4.4, 0), ('wicket', -15, 4.4, 0), ('wicket', -39, 10.6, 0), ('wicket', -27, 10.6, 0), ('wicket', -15, 10.6, 0), ('pouch', .5, 5.0, 0), ('pouch', .5, 11.0, 0), ('katlama', 15, 4.9, 0), ('katlama', 15, 11.0, 0), ('mikroperf', 25, 5.4, 0), ('mikroperf', 35, 5.4, 0), ('mikroperf', 25, 11.6, 0), ('aktarma', -39, -5.4, pi), ('strec', -30, -6, pi)])
@duz('film')
def _(y):
    rafdizi(y, 20, 64, (-22.0, -17.4), 5, dolu=.9); [bobinpalet(y, -60 + k * 2.3, -20.5, (1, 1), .46, 1.0, 1, ('bobinS', 'bobinM')[k % 4 == 3]) for k in range(24)]; [bobinpalet(y, -60 + k * 2.3, -18.4, (1, 1), .46, 1.0, 1, 'bobinS') for k in range(24)]; [E2.octabin(y, -64.5, -22 + k * 1.7, ad='PP') for k in range(4)]
    return dict(W=136, D=50, H=13.0, Hm=15.6, oda=[('scada', 9.5), ('atolye', 15), (None, 62), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5), ('kazan', 12.5)], giris=('g', 2), kapi=[('g', 14, 5.0, 5.0), ('d', -9, 5.0, 5.0), ('b', -19, 4.5, 4.6)],
        yer=[('bopp', -33, 7.6, 0), ('bopp', -35, -7.6, pi), ('cpp', 12, 6.0, 0), ('metalize', 28.5, 6.4, 0), ('metalize', 39.5, 6.4, 0), ('metalize', 50.5, 6.4, 0), ('dilme', 22, -5.8, pi), ('dilme', 34, -5.8, pi), ('dilme', 46, -5.8, pi), ('aktarma', 57, -5.4, pi)])
@duz('pe')
def _(y):
    rafdizi(y, 12, 42, (-20.6, -16.0), 5); [E2.octabin(y, -43 + (k % 9) * 1.5, -21.5 + (k // 9) * 1.6, ad=('LDPE', 'LLDPE', 'MASTERBATCH')[k % 3]) for k in range(27)]; [bobinpalet(y, -26 + k * 2.1, -20.6, (1, 1), .45, 1.0, 1, 'bobinS') for k in range(12)]; [bobinpalet(y, -26 + k * 2.1, -18.4, (1, 1), .45, 1.0, 1, 'bobinS') for k in range(12)]
    return dict(W=90, D=46, H=12.6, Hm=15.0, oda=[('scada', 9.5), ('atolye', 15), (None, 28.5), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5)], giris=('g', 6), kapi=[('g', -14, 4.5, 4.6), ('b', -10, 4.5, 4.6)],
        yer=[('blown', -36, 7.6, 0), ('blown', -20.5, 7.6, 0), ('blown', -5, 7.6, 0), ('blown', 10.5, 7.6, 0), ('blown', 26, 7.6, 0), ('dilme', -38, -5.8, pi), ('dilme', -26, -5.8, pi), ('aktarma', -14, -5.4, pi), ('strec', -5, -6, pi)])
@duz('gravur')
def _(y):
    [E2.silindirrafi(y, -40 + (k % 16) * 2.55, -19.0 + (k // 16) * 2.3, 0, (7, 5), ('celik', 'bakir', 'krom', 'gravur0')[k % 4]) for k in range(32)]; [E2.silindirrafi(y, 5 + k * 2.5, 11.6, 0, (7, 4), ('celik', 'bakir')[k % 2]) for k in range(6)]; [E2.ibc(y, -38 + k * 1.5, 12.4, 0, sivi=(0x3f7fc0, 0xb0603a, 0xe0e6e8)[k % 3]) for k in range(7)]; [E2.masa(y, 22 + k * 3, -5.0, pi, 2.0, True) for k in range(5)]
    return dict(W=90, D=44, H=8.2, Hm=10.0, oda=[('scada', 9.5), ('atolye', 15), (None, 28.5), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5)], giris=('b', 0), kapi=[('g', 16, 4.5, 4.4), ('b', -9, 4.5, 4.4)],
        yer=[('galvanik', -32, 5.6, 0), ('galvanik', -13.5, 5.6, 0), ('silindir', 3.5, 5.0, 0), ('silindir', 23, 5.0, 0), ('gravurm', -39, -5.0, pi), ('gravurm', -32, -5.0, pi), ('gravurm', -25, -5.0, pi), ('gravurm', -18, -5.0, pi), ('gravurm', -11, -5.0, pi), ('klise', 6.5, -5.0, pi)])
@duz('donusum')
def _(y):
    import hol_yardim as HY
    g = np.random.default_rng(3)
    for i in range(22):
        for j in range(3): [HY.balya(y, -52 + i * 1.35, -22.6 + j * 1.15, k * 1.0, 1.2, 1.0, 1.0) for k in range(1 + int(g.integers(0, 3)))]
    y.kat(-37.8, -21.4, 30, 3.6, 0, 3)
    for k in range(16): y.it((8 + (k % 8) * 1.6, -22.4 + (k // 8) * 1.8, 0)); E2.paletk(y); y.kutu(-.5, .5, -.42, .42, .15, 1.05, 0xf0f1ee, 'bez', pah=.08); y.yazi('R-PE', 0, -.424, .7, .36, .18, stil='yesil'); y.kat(0, 0, 1.1, .9, 0, 1.1); y.cek()
    for k, t in enumerate(('DENGELEME', 'FLOTASYON', 'BİYOLOJİK', 'TEMİZ SU')): x = 28 + k * 5.6; y.sil(x, -18.5, .15, 2.2, 3.6 + .3 * (k % 2), 'z', (0x8fa4ae, 0xc9ced0, 0x7f9a86, 0x9fc4d8)[k], 'boya', 48); y.sil(x, -18.5, 0, 2.3, .15, 'z', 0xa4a7a5, 'betonp', 44); y.yazi(t, x, -16.28, 2.6, 1.9, .34, pi, 'mavi'); y.kat(x, -18.5, 4.2, 4.2, 0, 4); k and y.boru([(x - 3.4, -18.5, 3.4), (x - 2.2, -18.5, 3.4)], .09, 0x2f8fc0, 'boya', 14)
    y.yazi('SU ARITMA 60 m³/saat', 36, -24.9, 5.4, 6, .7, pi, 'mavi')
    return dict(W=110, D=50, H=10.6, Hm=12.8, oda=[('scada', 9.5), ('atolye', 15), (None, 48.5), ('pano', 13), ('kompresor', 10.5), ('chiller', 13.5)], giris=('g', -2), kapi=[('g', -14, 5.0, 5.0), ('b', -12, 5.0, 5.0)],
        yer=[('ayirma', -41.5, 6.6, 0), ('yikama', -15, 6.0, 0), ('granul', 13, 5.6, 0), ('granul', 39.5, 5.6, 0), ('strec', -7, -6, pi)])
def holkur(ad):
    y = Y(); pl = DUZ[ad](y); W, D, H, Hm = pl['W'], pl['D'], pl['H'], pl['Hm']; hr, isim = RENKH[ad]; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2; AKS = W / max(2, round(W / 8.0))
    bos = {'g': [], 'k': [], 'b': [], 'd': []}; KN = {'g': ('x', y0, 1), 'k': ('x', y1, -1), 'b': ('y', x0, 1), 'd': ('y', x1, -1)}; ser = (4.9, 5.5, hr)
    for a, b in DOK[ad]: bos[a].append((b - 1.58, b + 1.58, 0, 2.86))
    for k in 'gkbd': kk, c, ic = KN[k]; duvarh(y, kk, *( (x0, x1) if kk == 'x' else (y0, y1)), c, H, bos[k], 0xe9ebe9, ic=ic, serit=ser)
    for xx, ic in ((x0, 1), (x1, -1)): V = [(xx, y0, H), (xx, y1, H), (xx, 0, Hm)]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); y.ekle('panel', V, [(ic, 0, 0)] * 3, [(0, 0)] * 3, [(0, 1, 2)] if f[0] * ic > 0 else [(0, 2, 1)], C(0xe9ebe9))
    for k in 'gkbd':
        kk, c, ic = KN[k]; A, B = (x0, x1) if kk == 'x' else (y0, y1); pr = sorted([(q[0], q[1]) for q in bos[k]]); u = A
        for q0, q1 in pr + [(B, B)]:
            if q0 - u > .01: (y.kat((u + q0) / 2, c - ic * .1, q0 - u, .2, 0, H) if kk == 'x' else y.kat(c - ic * .1, (u + q0) / 2, .2, q0 - u, 0, H))
            u = q1
    kafes(y, W, D, H, Hm, AKS); M = odalar(y, W, D, H, pl['oda'], hr); n = round(W / AKS)
    # kolonlar
    for i in range(n + 1):
        x = min(max(x0 + AKS * i, x0 + .2), x1 - .2)
        for yy in (y0 + .2, y1 - .2): y.ikiris(x, yy, 0, x, yy, H - .5, .30, .22, 0x8f979c, 'boya2'); y.kat(x, yy, .3, .4, 0, H)
        if 0 < i < n and i % 2 == 0: y.ikiris(x, 2.55, 0, x, 2.55, H - .6, .30, .24, 0x8f979c, 'boya2'); y.kutu(x - .22, x + .22, 2.34, 2.76, 0, 1.0, SARI, 'ikaz', pah=.01); y.kat(x, 2.55, .44, .44, 0, H); y.yazi('ABCDEFGHJKLMN'[i // 2] if i // 2 < 13 else str(i), x, 2.335, 2.6, .34, .34, stil='no'); y.yazi('ABCDEFGHJKLMN'[i // 2] if i // 2 < 13 else str(i), x, 2.765, 2.6, .34, .34, pi, stil='no')
    # lambalar
    for yy in np.arange(-math.floor(D / 2 / 6.2) * 6.2, D / 2, 6.2):
        for i in range(n):
            lx = x0 + AKS * (i + .5); z = H - .75; y.kutu(lx - .85, lx + .85, yy - .17, yy + .17, z, z + .07, GRI, pah=0); y.yuzey((lx - .82, yy - .145, z - .002), (0, .29, 0), (1.64, 0, 0), 0xffffff, 'lamba'); y.isiklar.append((lx, yy, z - .03, 1.64, .30, 150 * (H / 9) ** 1.2, (1, .965, .90))); [y.boru([(lx + q, yy, z + .07), (lx + q, yy, H + .1)], .005, GRI, 'celik', 4, kap=False) for q in (-.7, .7)]
    # havalandırma kanalı, kablo tavası, boru hatları
    for s in (-1,):
        yy = s * (D / 2 - 3.2); z = H - 1.35; y.boru([(x0 + 2, yy, z), (x1 - 2, yy, z)], .34, 'galvaniz', 'galvaniz', 22); [y.sil(q, yy, z, .36, .05, 'x', GRI, 'galvaniz', 22, ort=True) for q in np.arange(x0 + 4, x1 - 2, 4)]; [y.sil(q, yy, z - .62, .17, .3, 'z', 'galvaniz', 'galvaniz', 16, r2=.24) for q in np.arange(x0 + 5, x1 - 4, 8)]
    y.kablotava([(x0 + 1, -2.9), (x1 - 1, -2.9)], .45, H - 1.7); [y.boru([(x0 + 1, 2.95 + k * .22, H - 1.4), (x1 - 1, 2.95 + k * .22, H - 1.4)], r, c, 'boya', 10) for k, (r, c) in enumerate(((.05, 0x2f74c0), (.06, 0x23805a), (.06, 0x74b394)))]
    # kapılar
    kn, kp = pl['giris']; kk, c, ic = KN[kn]; dortgenkapi(y, kk, kp, c + ic * .01, ic, 2.6, 2.5, ANT, 'cam'); dx, dy = (kp, c + ic * 2.2) if kk == 'x' else (c + ic * 2.2, kp); y.nokta('giris', dx, dy, 0, {'g': 0, 'k': pi, 'b': -pi / 2, 'd': pi / 2}[kn]); y.it((kp, c, 0) if kk == 'x' else (c, kp, 0), (0, 0, {'g': pi, 'k': 0, 'b': pi / 2, 'd': -pi / 2}[kn])); y.yazi(isim, 0, -.06, 3.75, 4.6, .78, stil='bordo'); y.cek()
    for a, b, w, h in pl['kapi']: kk, c, ic = KN[a]; dortgenkapi(y, kk, b, c + ic * .01, ic, w, h, 0xc9cfd2, 'seksiyonel')
    for a, b in (('b', 3.4), ('d', -5.0 if kn != 'd' else 4.4)): kk, c, ic = KN[a]; dortgenkapi(y, kk, b, c + ic * .01, ic, 1.0, 2.1, 0x0f7a45, 'personel'); y.it((c, b, 0), (0, 0, pi / 2 if a == 'b' else -pi / 2)); y.yazi('ACİL ÇIKIŞ', 0, -.05, 2.42, .8, .20, stil='yesil'); y.cek()
    DK = []
    for i, (a, b) in enumerate(DOK[ad]):
        kk, c, ic = KN[a]; yon = {'g': 0, 'k': pi, 'b': -pi / 2, 'd': pi / 2}[a]; o = (b, c - ic * .35, 0) if kk == 'x' else (c - ic * .35, b, 0); DK.append([i + 1, *[round(float(v), 3) for v in (o[0], -o[1])], round(yon, 4)])
        y.it((b, c, 0) if kk == 'x' else (c, b, 0), (0, 0, yon))  # yerel: +y hol içine
        for s_ in (-1, 1): y.kutu(s_ * 1.66 - .08, s_ * 1.66 + .08, -.30, .03, 0, 2.95, ANT, pah=.006); y.kutu(s_ * 1.98 - .07, s_ * 1.98 + .07, .45, .60, 0, 1.05, SARI, 'ikaz', pah=.02); y.kat(s_ * 1.98, .5, .16, .2, 0, 1.1)
        y.kutu(-1.74, 1.74, -.30, .03, 2.86, 3.0, ANT, pah=.006); y.yazi(f'RAMPA {i + 1}', 0, .05, 3.42, 2.2, .46, pi, stil='koyu')
        for s_ in (-1, 1): cizgi(y, *sorted_x(y, s_ * 1.35, .4, s_ * 1.27, 3.2))
        if i == 0:
            for j in range(4):
                for l in range(2): px0, py0 = -2.4 + j * 1.28, 4.0 + l * 1.62; [cizgi(y, *sorted_x(y, *r)) for r in ((px0 - .52, py0 - .72, px0 + .52, py0 - .66), (px0 - .52, py0 + .66, px0 + .52, py0 + .72), (px0 - .52, py0 - .72, px0 - .46, py0 + .72), (px0 + .46, py0 - .72, px0 + .52, py0 + .72))]; y.nokta(f'palet{j + 4 * l}', px0, py0, 0, pi / 2)
            y.nokta('transpalet', 3.1, 4.6, 0, -pi / 2)
        y.cek()
    a, b = PKP[ad]; kk, c, ic = KN[a]
    if not (a == 'd' and b == -5.0): dortgenkapi(y, kk, b, c + ic * .01, ic, 1.0, 2.1, 0x0f7a45, 'personel')
    y.nokta('rampagiris', *((b, c + ic * 1.0) if kk == 'x' else (c + ic * 1.0, b)), 0, {'g': 0, 'k': pi, 'b': -pi / 2, 'd': pi / 2}[a]); y.meta['dok'] = DK
    for x in np.arange(x0 + 6, x1 - 2, 26): E2.yangin(y, x, y0 + .12, pi)
    E2.panolevha(y, x0 + .08, -6.2 if kn != 'b' else 5.6, pi / 2, 'GÜNLÜK KONTROL', ['1  Yağ seviyesi ve kaçak', '2  Anormal ses, koku, sıcaklık', '3  Koruma kapakları yerinde', '4  Sensörler temiz']); E2.panolevha(y, x1 - .08, 7.0, -pi / 2, 'KİLİTLE ETİKETLE DENE', ['1  Haber ver, durdur', '2  Enerjiyi kes, kilitle', '3  Etiketini as', '4  Çalışmadığını dene'])
    # yer çizgileri: ana yol + yaya yolu
    cizgi(y, x0 + .5, -2.20, x1 - .5, -2.08); cizgi(y, x0 + .5, 2.08, x1 - .5, 2.20); cizgi(y, x0 + .5, 1.0, x1 - .5, 2.08, 0x2f8a5a, .003); [cizgi(y, q, -.06, q + 1.6, .06, 0xf0f0ec) for q in np.arange(x0 + 2, x1 - 3, 4)]
    if kk == 'x' and kn in 'gk': s = -1 if kn == 'g' else 1; cizgi(y, kp - 1.0, min(s * 2.2, s * (D / 2 - .3)), kp + 1.0, max(s * 2.2, s * (D / 2 - .3)), 0x2f8a5a, .003)
    # makineler
    bo = json.load(open(KOK + 'tools/boyut.json')); L = [(a, x, yy, yon) for a, x, yy, yon in pl['yer']] + M; say = {}; mk = []
    for a, x, yy, yon in L:
        say[a] = say.get(a, 0) + 1; mk.append(dict(ad=a, no=say[a], x=round(x, 3), z=round(-yy, 3), a=round(yon, 4))); b = bo[a]; q = [(b[0] - .55, b[1] - .45), (b[3] + .55, b[4] + .45)]; X = sorted((x + (u[0] * math.cos(yon)), yy + u[1] * math.cos(yon)) for u in q)
        if a not in ('scada', 'atolye', 'pano', 'kompresor', 'chiller', 'kazan', 'agv'):
            X0, X1 = sorted((x + q[0][0] * math.cos(yon), x + q[1][0] * math.cos(yon))); Y0, Y1 = sorted((yy + q[0][1] * math.cos(yon), yy + q[1][1] * math.cos(yon)))
            for r in ((X0, Y0, X1, Y0 + .08), (X0, Y1 - .08, X1, Y1), (X0, Y0, X0 + .08, Y1), (X1 - .08, Y0, X1, Y1)): cizgi(y, *r, SARI, .0035)
            ys = Y1 + .1 if math.cos(yon) < 0 else Y0 - .1; T = ADLAR.get(a, (a.upper(), '')); xt = (X0 + X1) / 2; ht = min(H - 2.0, 4.6); levha_ad(y, f'{T[0]} {say[a]}', T[1], xt, max(-2.6, min(2.9, ys)) if False else ys, ht, 0, 2.6)
    return y, dict(W=W, D=D, H=H, Hm=Hm, isim=isim, renk=hr, makineler=mk, dok=y.meta['dok'])
ADLAR = dict(tifdruk=('TİFDRUK', 'Gravür baskı, 8 renk'), tifdruk6=('TİFDRUK', 'Gravür baskı, 6 renk'), flekso=('FLEKSO', 'Merkezi tambur, 8 renk'), laminasyon=('LAMİNASYON', 'Solventsiz'), laminasyons=('LAMİNASYON', 'Solventli, kurutma tünelli'), aktarma=('AKTARMA', 'Kalite kontrol, inkjet'), dilme=('DİLME', 'Bobin dilimleme'), wicket=('TORBA', 'Wicket torba'), pouch=('DOYPACK', 'Kilitli, ayakta duran torba'), katlama=('KATLAMA', 'Film katlama'), mikroperf=('MİKROPERFORASYON', 'Sıcak iğneli delme'), bopp=('BOPP HATTI', 'Çift yönlü germe'), cpp=('CPP HATTI', 'Döküm film'), metalize=('METALİZE', 'Vakumda alüminyum kaplama'), blown=('ÜFLEME FİLM', '3 katlı PE'), silindir=('SİLİNDİR', 'CNC torna ve taşlama'), galvanik=('GALVANİK', 'Bakır ve krom kaplama'), gravurm=('GRAVÜR', 'Elmas uçlu kazıma'), klise=('KLİŞE', 'Flekso klişe hazırlama'), ayirma=('OPTİK AYIRMA', 'NIR ile ayırma'), yikama=('SICAK YIKAMA', 'Film yıkama ve kurutma'), granul=('GRANÜL', 'Lazer filtreli ekstruder'), lazer=('LAZER', 'Lazer kesim ve çizme'), strec=('STREÇ SARMA', 'Döner tablalı'))
# ---------------- Cycles sahnesi ----------------
import bpy, mathutils as mu
from PIL import Image
def blkur(y, kmax=2, kol=None, ek=''):
    """y'yi sahneye kurar; ayrıntı sınıfı kmax'tan büyük parçaları atlar."""
    OZL = {k: v for k, v in RME.items()}; O = {}; kol = kol or bpy.context.scene.collection
    for ad, g in y.g.items():
        for m, q in g.m.items():
            V, N, U, K, F = [np.concatenate(q[i]) for i in range(5)]; f0 = 0; S = []
            if kmax < 2:
                for (n0, nv, nf, k) in y.par[(ad, m)]: (k <= kmax) and S.append(np.arange(f0, f0 + nf)); f0 += nf
                if not S: continue
                F = F[np.concatenate(S)]
            me = bpy.data.meshes.new(f'{ek}{ad}|{m}'); V2 = V + (y.pivot[ad] if ad in y.pivot else 0) * 0 if False else V; pv = y.pivot.get(ad); V2 = V + (np.array(pv) if pv is not None and PIVOTLU else 0); me.from_pydata(V2.tolist(), [], F.tolist()); ca = me.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([np.clip(K, 0, 1), np.ones((len(K), 1))], 1).ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(N.tolist()); o = bpy.data.objects.new(me.name, me); kol.objects.link(o); O[(ad, m)] = o; me.materials.append(mlz(m))
    return O
PIVOTLU = True
def mlz(m):
    mt = bpy.data.materials.get('M_' + m)
    if mt: return mt
    r, q, e = RME.get(m, (.5, 0, 0)); mt = bpy.data.materials.new('M_' + m); mt.use_nodes = True; b = mt.node_tree.nodes['Principled BSDF']; at = mt.node_tree.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'renk'; mt.node_tree.links.new(at.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = q
    if m in CAM: b.inputs['Alpha'].default_value = {'cam': .16, 'cam3': .45, 'fume': .6}[m]
    if m in KES: b.inputs['Alpha'].default_value = {'tel': .25, 'izgara': .6, 'ikaz': 1}[m]
    if m.startswith('isikli') or m == 'lamba': mt.node_tree.links.new(at.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0 if m == 'lamba' else e * 1.2
    return mt
RENKM = dict(krom=(.75, .76, .77), kaucuk=(.02, .02, .022), epdm=(.03, .05, .045), bakir=(.6, .3, .14), celik=(.5, .5, .52), aluminyum=(.62, .64, .66), bobinS=(.68, .74, .77), bobinB=(.75, .42, .05), bobinM=(.70, .71, .73), karton=(.45, .3, .17), gravur0=(.8, .8, .76), gravur1=(.8, .42, .02), gravur2=(.7, .15, .01), gravur3=(.38, .01, .01), gravur4=(.13, .04, .01), gravur5=(.01, .01, .01))
def merdanekur(y, kol, rmin=0):
    def mt(t):
        n = 'mm_' + t; m = bpy.data.materials.get(n)
        if not m: m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*RENKM.get(t, (.6, .6, .6)), 1); d = t in ('kaucuk', 'epdm') or t[:3] in ('bob', 'kar'); b.inputs['Metallic'].default_value = 0 if d else 1; b.inputs['Roughness'].default_value = .35 if d else .18
        return m
    bm = {}
    for x, yy, z, r, L, t, d, *dik in y.meta['merdane']:
        if r < rmin: continue
        k = 'sil_' + t
        if k not in bpy.data.meshes:
            n = 28; V = [(math.cos(a) * 1, math.sin(a) * 1, s) for s in (-.5, .5) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]; me = bpy.data.meshes.new(k); me.from_pydata(V, [], F); me.materials.append(mt(t))
        o = bpy.data.objects.new('m', bpy.data.meshes[k]); D = dik[0] if dik else 0; o.rotation_euler = (0, 0, 0) if D == 1 else (0, pi / 2, 0) if D == 2 else (pi / 2, 0, 0); o.scale = (r, r, L); o.location = (x, yy, z); kol.objects.link(o)
def filmkur(y, kol):
    for f in y.meta['film']:
        for st, q in f['seg']:
            V = []; [V.extend([(q[i], f['y'] - f['w'] / 2, q[i + 1]), (q[i], f['y'] + f['w'] / 2, q[i + 1])]) for i in range(0, len(q), 2)]; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(V) // 2 - 1)]; me = bpy.data.meshes.new('film'); me.from_pydata(V, [], F); n = f'fm{st}'; m = bpy.data.materials.get(n)
            if not m: m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = [(.7, .78, .8, 1), (.85, .85, .82, 1), (.85, .5, .03, 1), (.8, .3, .03, 1), (.6, .1, .04, 1), (.4, .12, .05, 1), (.45, .2, .06, 1), (.9, .85, .7, 1), (.8, .8, .82, 1)][st]; b.inputs['Roughness'].default_value = .15; b.inputs['Alpha'].default_value = .35 if st == 0 else 1
            me.materials.append(m); kol.objects.link(bpy.data.objects.new('film', me))
def sahne2(ad, kmax=1, onz=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; y, J = holkur(ad); O = blkur(y, 2); merdanekur(y, sc.collection)
    K = {}
    for q in J['makineler']:
        a = q['ad']
        if a not in K:
            c = bpy.data.collections.new('K_' + a); my = kur_(a); blkur(my, kmax, c, a + ':'); merdanekur(my, c, .03); filmkur(my, c); K[a] = c
        o = bpy.data.objects.new(f"{a}#{q['no']}", None); o.instance_type = 'COLLECTION'; o.instance_collection = K[a]; o.location = (q['x'], -q['z'], 0); o.rotation_euler = (0, 0, q['a']); sc.collection.objects.link(o)
    W, D = J['W'], J['D']; bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); ze = bpy.context.active_object; ze.name = 'ZEMIN'; ze.scale = (W + .4, D + .4, 1); m = bpy.data.materials.new('zeminB'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.33, .40, .43, 1); b.inputs['Roughness'].default_value = .45; ze.data.materials.append(m)
    for lx, ly, lz, a, b_, en, cl in y.isiklar: l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = a; l.size_y = b_; l.energy = en; l.color = cl; o = bpy.data.objects.new('l', l); o.location = (lx, ly, lz); sc.collection.objects.link(o)
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0; sc.render.engine = 'CYCLES'; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 4; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.view_settings.view_transform = 'Standard'
    return y, J, O, ze
def onizle2(ad, K, out, W=960, H=540, spp=24, poz=0):
    t = time.time(); y, J, O, ze = sahne2(ad); sc = bpy.context.scene; print(f'sahne {time.time()-t:.0f} sn ışık {len(y.isiklar)}', flush=True); sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = poz; sc.cycles.samples = spp; sc.render.resolution_x = W; sc.render.resolution_y = H; I = []
    for l in ('lamba',): m = bpy.data.materials.get('M_' + l); m and setattr(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', 20)
    for i, (l, tt, f) in enumerate(K):
        c = bpy.data.objects.new('k', bpy.data.cameras.new('k')); sc.collection.objects.link(c); c.data.clip_end = 500; c.location = l; sc.camera = c
        if f < 0: c.data.type = 'ORTHO'; c.data.ortho_scale = -f; c.rotation_euler = (0, 0, 0)
        else: c.data.lens = f; c.rotation_euler = (mu.Vector(tt) - mu.Vector(l)).to_track_quat('-Z', 'Y').to_euler()
        p = f'/tmp/h_{i}.png'; sc.render.filepath = p; bpy.ops.render.render(write_still=True); I.append(Image.open(p).convert('RGB'))
    n = min(2, len(I)); S = Image.new('RGB', (W * n, H * (-(-len(I) // n)))); [S.paste(x, ((i % n) * W, (i // n) * H)) for i, x in enumerate(I)]; S.save(out, quality=86); print(f'{ad} {time.time()-t:.0f} sn', flush=True)
def pisir2(ad, px=10, spp=44, guc=1.0):
    """Zemin ışık haritası (_z.webp), yansıma panoraması (_p.webp), 6 yönlü ışık ızgarası (_g.bin), ölçekler (_i.json)."""
    os.makedirs(VH, exist_ok=True); t0 = time.time(); y, J, O, ze = sahne2(ad); sc = bpy.context.scene; W, D, H, Hm = J['W'], J['D'], J['H'], J['Hm']; say = lambda t: print(f'[{ad}] {t} {time.time()-t0:.0f}s', flush=True); say('sahne')
    hep = [o for o in sc.objects if o.type == 'MESH']; eb = [o for o in sc.objects if o.type == 'EMPTY']; ciz = [o for o in hep if o.name.endswith('|cizgi')]; beyaz = bpy.data.materials.new('beyaz'); beyaz.use_nodes = True; b = beyaz.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.8, .8, .8, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0
    def exr(p): im = bpy.data.images.load(p); a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], -1)[::-1, :, :3].copy(); bpy.data.images.remove(im); return a
    for o in ciz: o.hide_render = True
    c = bpy.data.objects.new('k', bpy.data.cameras.new('k')); sc.collection.objects.link(c); sc.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = max(W, D); c.data.clip_start = .005; c.data.clip_end = .1; c.location = (0, 0, .022); c.rotation_euler = (0, 0, 0)
    esk = ze.data.materials[0]; ze.data.materials[0] = beyaz; sc.render.resolution_x = int(W * px); sc.render.resolution_y = int(D * px); sc.cycles.samples = spp; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '32'; sc.render.filepath = '/tmp/zl.exr'; bpy.ops.render.render(write_still=True); ze.data.materials[0] = esk
    Z = exr('/tmp/zl.exr') / .8; bos = Z.mean(2) < 1e-4; ort = float(np.percentile(Z.mean(2)[~bos], 60)); k = 1.0 / max(ort, 1e-6); Z *= k; sk = float(np.percentile(Z, 99.7)); Z[bos] = .15; Image.fromarray((np.clip(np.sqrt(np.clip(Z / sk, 0, 1)), 0, 1) * 255).astype(np.uint8)).save(VH + ad + '_z.webp', quality=88, method=6); say(f'zemin k {k:.2f} s {sk:.2f}')
    for o in ciz: o.hide_render = False
    c.data.type = 'PANO'; c.data.clip_end = 500; c.data.clip_start = .05; m = bpy.data.materials.get('M_lamba'); n = m.node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value = (1, .965, .9, 1); n.inputs['Emission Strength'].default_value = 26 * guc; mi = bpy.data.materials.get('M_isikli2'); ni = mi.node_tree.nodes['Principled BSDF']; ni.inputs['Emission Strength'].default_value = 1.4
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.hide_render = True
    try: c.data.panorama_type = 'EQUIRECTANGULAR'
    except Exception: c.data.cycles.panorama_type = 'EQUIRECTANGULAR'
    yp = y.meta['nokta'].get('giris'); c.location = (0, 0, 3.0); c.rotation_euler = (pi / 2, 0, -pi / 2); sc.render.resolution_x = 768; sc.render.resolution_y = 384; sc.cycles.samples = 40; sc.render.filepath = '/tmp/pn.exr'; bpy.ops.render.render(write_still=True); P = exr('/tmp/pn.exr') * k; ps = 60.; Image.fromarray((np.clip(P / ps, 0, 1) ** .25 * 255).astype(np.uint8)).save(VH + ad + '_p.webp', quality=88, method=6); say('pano')
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.hide_render = False
    n.inputs['Emission Strength'].default_value = 0; ni.inputs['Emission Strength'].default_value = .38
    nx, ny, nz = round(W / 2.2), 7, round(D / 2.2); h0 = -.05; tav = Hm; V = []; F = []; s = .012; W_, D_ = W + .1, D + .1; X = [-W_ / 2 + (i + .5) * W_ / nx for i in range(nx)]; Yk = [h0 + (j + .5) * (tav - h0) / ny for j in range(ny)]; Zk = [D_ / 2 - (l + .5) * D_ / nz for l in range(nz)]
    for l in range(nz):
        for j in range(ny):
            for i in range(nx):
                cc = np.array([X[i], Zk[l], Yk[j]])
                for a in range(3):
                    for sg in (1, -1):
                        u, v = [(1, 2), (0, 2), (0, 1)][a]; q = []
                        for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)): e = np.zeros(3); e[a] = sg * s; e[u] = su * s; e[v] = sv * s; q.append(cc + e)
                        nn = np.cross(q[1] - q[0], q[2] - q[0]); q = q if nn[a] * sg > 0 else q[::-1]; k0 = len(V); V += q; F.append((k0, k0 + 1, k0 + 2, k0 + 3))
    me = bpy.data.meshes.new('prob'); me.from_pydata([tuple(q) for q in V], [], F); ca = me.color_attributes.new('b', 'FLOAT_COLOR', 'POINT'); me.attributes.active_color = ca; po = bpy.data.objects.new('prob', me); sc.collection.objects.link(po); me.materials.append(beyaz)
    for q in ('visible_diffuse', 'visible_glossy', 'visible_shadow', 'visible_transmission'): setattr(po, q, False)
    bpy.ops.object.select_all(action='DESELECT'); po.select_set(True); bpy.context.view_layer.objects.active = po; sc.cycles.samples = 56; sc.render.bake.target = 'VERTEX_COLORS'; sc.render.bake.use_pass_color = False; sc.render.bake.use_pass_direct = True; sc.render.bake.use_pass_indirect = True; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS')
    B = np.empty(len(V) * 4, np.float32); me.color_attributes['b'].data.foreach_get('color', B); B = B.reshape(nz, ny, nx, 6, 4, 4)[..., :3].mean(4) * k; G = np.stack([B[..., 0, :], B[..., 1, :], B[..., 4, :], B[..., 5, :], B[..., 3, :], B[..., 2, :]], 3); top = G.sum((3, 4)); med = np.median(top); kotu = top < med * .10; kn = int(kotu.sum())
    for _ in range(10):
        if not kotu.any(): break
        pad = np.pad(G, ((1, 1), (1, 1), (1, 1), (0, 0), (0, 0))); pk = np.pad(~kotu, 1).astype(float); say_ = np.zeros_like(top); ad_ = np.zeros_like(G)
        for dz, dy, dx in ((0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)): w_ = pk[1 + dz:1 + dz + nz, 1 + dy:1 + dy + ny, 1 + dx:1 + dx + nx]; say_ += w_; ad_ += pad[1 + dz:1 + dz + nz, 1 + dy:1 + dy + ny, 1 + dx:1 + dx + nx] * w_[..., None, None]
        d = kotu & (say_ > 0); G[d] = ad_[d] / say_[d][:, None, None]; kotu = kotu & ~d
    ps2 = float(np.percentile(G, 99.6)); Q = (np.sqrt(np.clip(G / ps2, 0, 1)) * 255).round().astype(np.uint8); out = np.full((nz * 6, ny, nx, 4), 255, np.uint8)
    for f in range(6): out[f * nz:(f + 1) * nz, ..., :3] = Q[:, :, :, f, :]
    open(VH + ad + '_g.bin', 'wb').write(out.tobytes()); json.dump(dict(z=round(sk, 4), p=ps, g=round(ps2, 4), n=[nx, ny, nz], a=[round(-W_ / 2, 3), h0, round(-D_ / 2, 3)], b=[round(W_ / 2, 3), tav, round(D_ / 2, 3)], pk=[0, 3.0, 0]), open(VH + ad + '_i.json', 'w')); say(f'izgara {nx}x{ny}x{nz} dolu {kn} s {ps2:.2f}')
if __name__ == '__main__':
    ad, m = sys.argv[1], sys.argv[2]
    if m == 'on':
        P = DUZ[ad](Y()); W, D, H = P['W'], P['D'], P['H']; onizle2(ad, [((-W / 2 + 2, -1.5, 3.2), (0, 2, 1.6), 20), ((W / 2 - 4, -D / 2 + 3, 5.5), (-W * .1, 2, 1.0), 20), ((-6, -1.0, 1.7), (-20, 8, 1.8), 22), ((0, D / 2 - 9, 6.8), (-25, -8, 0), 20)], f'/tmp/c/h_{ad}.jpg', spp=int(os.environ.get('SPP', 20)), poz=float(os.environ.get('POZ', 0)))
    elif m == 'isik': pisir2(ad)
    elif m in ('hizli', 'ao'):
        y, J = holkur(ad); os.makedirs(VH, exist_ok=True); I = VH + ad + '_i.json'; J['isik'] = json.load(open(I)) if os.path.exists(I) else None; A = aobak(y, .9, 20) if m == 'ao' else {}; y.aktar(VH + f'{ad}.glb', A, hucre=12.0, ekmeta=J)
    elif m == 'plan':
        y, J = holkur(ad); import collections; bo = json.load(open('boyut.json')); im = Image.new('RGB', (int(J['W'] * 14), int(J['D'] * 14)), (240, 240, 236)); from PIL import ImageDraw; d = ImageDraw.Draw(im); px = lambda x, yy: ((x + J['W'] / 2) * 14, (J['D'] / 2 - yy) * 14)
        for k in y.meta['kati']: a = px(k[0], k[3]); b = px(k[2], k[1]); d.rectangle((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=(150, 156, 160))
        for q in J['makineler']: b = bo[q['ad']]; c = math.cos(q['a']); u = [(q['x'] + b[0] * c, -q['z'] + b[1] * c), (q['x'] + b[3] * c, -q['z'] + b[4] * c)]; A, B_ = px(*u[0]), px(*u[1]); d.rectangle((min(A[0], B_[0]), min(A[1], B_[1]), max(A[0], B_[0]), max(A[1], B_[1])), outline=(180, 20, 30), width=2); d.text((min(A[0], B_[0]) + 4, min(A[1], B_[1]) + 4), f"{q['ad']} {q['no']}", fill=(120, 10, 20))
        im.save(f'/tmp/c/p_{ad}.png'); print(ad, len(y.meta['kati']), len(y.meta['merdane']))
