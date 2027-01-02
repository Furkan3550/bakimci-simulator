# DIŞ DÜNYA: gerçek OSB sokak düzeni (1:1). Zemin + yerleşim + trafik + küçük harita verisi
from uret import *
from ortak import *
from shapely.geometry import box, Point, Polygon, MultiPolygon, LineString
from shapely.ops import unary_union
import mapbox_earcut as EC
VD = VERI + 'dunya/'; os.makedirs(VD, exist_ok=True); rng = np.random.default_rng(12)
ASF, KAL, BET, CIM, BYZ, SRI, TOP, BOR, KIR = range(9)
# sokaklar: ad, yön ('x' doğu-batı | 'n' kuzey-güney), sabit, a0, a1, yarı genişlik, refüj yarı gen., şerit
SOK = [('10002 SOKAK', 'x', 0, -514, 0, 7, 0), ('10002 SOKAK', 'x', 0, 0, 1060, 12, 3.2), ('M. KEMAL ATATÜRK BULVARI', 'n', 0, -720, 2270, 12, 3.2), ('10001 SOKAK', 'x', -222, 0, 697, 5, 0), ('10000 SOKAK', 'x', -433, 0, 914, 6, 0), ('10007 SOKAK', 'n', -279, 0, 755, 5, 0), ('10008 SOKAK', 'n', -514, 0, 650, 5, 0), ('10014 SOKAK', 'x', 650, -514, 0, 5, 0), ('10005 SOKAK', 'n', 300, -433, 0, 5, 0), ('10004 SOKAK', 'n', 697, -433, 0, 5, 0), ('10003 SOKAK', 'n', 914, -720, 0, 6, 0), ('10010 SOKAK', 'x', 150, 0, 460, 5, 0), ('10011 SOKAK', 'x', 250, 0, 460, 5, 0), ('10013 SOKAK', 'x', 440, 0, 460, 5, 0), ('10015 SOKAK', 'n', 460, 0, 755, 5, 0), ('ESKİ HAVAALANI CADDESİ', 'x', 755, -560, 1060, 7, 0), ('10035 SOKAK', 'x', 1130, -330, 0, 5, 0), ('ÇEVRE YOLU', 'x', -720, -560, 1060, 10, 1.2), ('ALİAĞA OSB YOLU', 'x', 2270, 0, 260, 6, 0)]
def kut(s, ek=0): ad, y, c, a, b, h, m = s; return box(a - (h if y == 'n' else 0) * 0 - ek, c - h - ek, b + ek, c + h + ek) if y == 'x' else box(c - h - ek, a - ek, c + h + ek, b + ek)
DON = (0, 755, 30)  # dönel kavşak
# fabrikalar: kimlik, x, n, dönüş (holle aynı: 0)
FX = dict(amb1=(-400, -75), ek=(-455, 60), amb3=(-345, 65), gravur=(-440, 423), amb2=(-90, 1580), pe=(600, -370), film=(800, -350), donusum=(140, 2325))
BOY = dict(amb1=(104, 50), ek=(90, 46), amb3=(104, 50), gravur=(90, 44), amb2=(104, 50), pe=(90, 46), film=(136, 50), donusum=(110, 50))
ON = dict(amb1='k', ek='g', amb3='g', gravur='b', amb2='d', pe='g', film='g', donusum='g')
# tır avluları (x0,n0,x1,n1), kapılar (geçit kutusu), güvenlik kulübeleri (x,n,dönüş), dorse park yerleri (x,n,dönüş: burun yönü)
AVL = dict(amb1=(-350, -120, -288, -9), ek=(-507, 90, -400, 152), amb3=(-410, 97, -286, 152), amb2=(-208, 1541, -140, 1627), amb2k=(-145, 1600, -14, 1627), gravur=(-396, 381, -322, 457), gravurk=(-507, 381, -390, 400), pe=(640, -427, 690, -338), film=(723, -330, 900, -258), donusum=(190, 2276, 262, 2359))
GEC = [(-331, -12, -305, -2), (-514, 112, -500, 134), (-290, 112, -276, 134), (-18, 1600, -6, 1626), (-514, 382, -500, 400), (685, -412, 697, -388), (895, -304, 912, -280), (212, 2270, 238, 2282)]
KLB = [(-334.5, -14, pi / 2), (-504.5, 108.5, pi), (-288.5, 137.5, 0), (-19, 1597.5, 0), (-505, 404, pi), (686, -384.5, 0), (896, -276, 0), (209, 2280, pi / 2)]
PRKD = dict(amb1=[(-338 + k * 4.6, -109, pi / 2) for k in range(3)], amb3=[(-300 - k * 4.6, 106, -pi / 2) for k in range(0)] + [(-392 - k * 4.6, 134, -pi / 2) for k in range(3)], amb2=[(-196 + k * 4.6, 1553, pi / 2) for k in range(3)], gravur=[(-336 - k * 4.6, 444, -pi / 2) for k in range(3)], pe=[(652 + k * 4.6, -414, pi / 2) for k in range(3)], film=[(742 + k * 4.6, -268, -pi / 2) for k in range(4)], donusum=[(246 - k * 4.6, 2346, -pi / 2) for k in range(3)])
PROJ = [(-292, -14), (-292, -116), (-350.5, -46), (-505, 149), (-400, 149), (-289, 149), (-204, 1545), (-204, 1623), (-144, 1623), (-325, 385), (-325, 453), (686, -342), (686, -423), (726, -262), (812, -262), (896, -262), (258, 2355), (258, 2280)]
TEP = (21., 48., 1960., 2200., 6.0)  # yol tepesi: düz yarı en, etek yarı en, başlangıç, bitiş, yükseklik
def yukn(x, n):
    if not (TEP[2] < n < TEP[3]) or abs(x) >= TEP[1]: return 0.
    b = TEP[4] * .5 * (1 - math.cos(2 * pi * (n - TEP[2]) / (TEP[3] - TEP[2]))); u = (abs(x) - TEP[0]) / (TEP[1] - TEP[0]); return b if u <= 0 else b * (1 - u * u * (3 - 2 * u))
def ucgen(P):  # shapely çokgeni -> köşe, üçgen
    P = P.simplify(.02); R = [list(P.exterior.coords)[:-1]] + [list(i.coords)[:-1] for i in P.interiors]; V = np.array([p[:2] for r in R for p in r], float); u = np.cumsum([len(r) for r in R]).astype(np.uint32); return V, EC.triangulate_float64(V, u).reshape(-1, 3)
def parcala(G): return [g for g in (G.geoms if hasattr(G, 'geoms') else [G]) if isinstance(g, Polygon) and g.area > .01]
class Z:
    def __init__(s): s.y = Y()
    def yuz(s, G, z, tip, renk=0xffffff, hc=170):
        x0, y0, x1, y1 = G.bounds
        for i in range(int(math.floor(x0 / hc)), int(math.floor(x1 / hc)) + 1):
            for j in range(int(math.floor(y0 / hc)), int(math.floor(y1 / hc)) + 1):
                hu = box(i * hc, j * hc, (i + 1) * hc, (j + 1) * hc); tb = box(-TEP[1], TEP[2], TEP[1], TEP[3]); GG = G.intersection(hu); LP = parcala(GG)
                if hu.intersects(tb) and GG.intersects(tb):
                    LP = parcala(GG.difference(tb)); ust = GG.intersection(tb); cx = [-TEP[1], -41, -34, -27, -TEP[0], 0, TEP[0], 27, 34, 41, TEP[1]]; cn = np.arange(TEP[2], TEP[3] + 1, 6.0)
                    for p0, p1 in zip(cn[:-1], cn[1:]):
                        u2 = ust.intersection(box(-100, p0, 100, p1))
                        if u2.is_empty: continue
                        for q0, q1 in zip(cx[:-1], cx[1:]): LP += parcala(u2.intersection(box(q0, p0, q1, p1)))
                for P in LP:
                    V, F = ucgen(P)
                    if not len(F): continue
                    V3 = np.concatenate([V, np.array([z + yukn(*q) for q in V])[:, None]], 1); f = np.cross(V3[F[:, 1]] - V3[F[:, 0]], V3[F[:, 2]] - V3[F[:, 0]])[:, 2]; F = np.where((f < 0)[:, None], F[:, [0, 2, 1]], F); s.y.sinif = 0; s.y.ekle('yer', V3, np.tile((0, 0, 1.), (len(V), 1)), np.tile((float(tip), 0.), (len(V), 1)), F, C(renk)); s.y.sinif = None
    def kenar(s, G, z0, z1, tip=BOR, hc=170):  # bordür yan yüzleri
        for P in parcala(G):
            for r in [P.exterior] + list(P.interiors):
                c = np.array(r.coords)[:, :2]; ccw = np.sum((c[1:, 0] - c[:-1, 0]) * (c[1:, 1] + c[:-1, 1])) < 0; dis = (r is P.exterior)
                for a, b in zip(c[:-1], c[1:]):
                    L = np.linalg.norm(b - a); m = max(1, int(L / (6 if min(abs(a[0]), abs(b[0])) < TEP[1] and max(a[1], b[1]) > TEP[2] and min(a[1], b[1]) < TEP[3] else 60)))
                    for k in range(m):
                        p, q = a + (b - a) * k / m, a + (b - a) * (k + 1) / m; d = q - p; n = np.array((d[1], -d[0])) / max(np.linalg.norm(d), 1e-9); n = n if ccw else -n
                        if L < .01: continue
                        hp, hq = yukn(*p), yukn(*q); V = [(*p, z0 + hp), (*q, z0 + hq), (*q, z1 + hq), (*p, z1 + hp)]; f = np.cross(np.array(V[1]) - V[0], np.array(V[2]) - V[0]); s.y.sinif = 0; s.y.ekle('yer', V, [(*n, 0)] * 4, [(float(tip), 0)] * 4, [(0, 1, 2), (0, 2, 3)] if f[0] * n[0] + f[1] * n[1] > 0 else [(0, 2, 1), (0, 3, 2)], C(0xffffff)); s.y.sinif = None
def yap():
    z = Z(); y = z.y; yol = unary_union([kut(s) for s in SOK] + [Point(*DON[:2]).buffer(DON[2], 32)]); yol = yol.buffer(7, 6).buffer(-7, 6); ada = Point(*DON[:2]).buffer(DON[2] - 11, 32); yol = yol.difference(ada)
    # refüjler (kavşaklarda kesik)
    REF = []
    for i, s in enumerate(SOK):
        if not s[6]: continue
        m = (s[0], s[1], s[2], s[3], s[4], s[6], 0); R = kut(m)
        for j, t in enumerate(SOK):
            if j != i and not (t[1] == s[1] and t[2] == s[2]): R = R.difference(kut(t, 9))
        R = R.difference(box(-14, 1599, 14, 1627)); R = R.difference(Point(*DON[:2]).buffer(DON[2] + 14)); R = R.difference(Point(0, 0).buffer(22)); REF.append(R.buffer(-1.5, 6).buffer(1.5, 6))
    ref = unary_union(REF); tram = unary_union([box(-1.9, 60, 1.9, 700), box(-1.9, 810, 1.9, 1900), box(40, -1.9, 1040, 1.9)])
    yol = yol.difference(ref); kal = yol.union(ref).union(ada).buffer(3.2, 6, join_style=2).difference(yol.union(ref).union(ada)); dun = box(-900, -1100, 1400, 2800)
    # bahçeler
    YRD = []; 
    for k, (fx, fn) in FX.items():
        W, D = BOY[k]; b = [fx - W / 2 - 9, fn - D / 2 - 9, fx + W / 2 + (16 if k in ('film', 'pe', 'donusum') else 9), fn + D / 2 + 9]; o = ON[k]
        if k == 'amb1': b = [fx - W / 2 - 14, -140, fx + W / 2 + 12, -9]
        elif k == 'amb3': b = [-402, 9, -286, fn + D / 2 + 14]
        elif k == 'ek': b = [-507, 9, -402, fn + D / 2 + 14]
        elif k == 'gravur': b = [-507, fn - D / 2 - 12, fx + W / 2 + 14, fn + D / 2 + 12]
        elif k == 'amb2': b = [fx - W / 2 - 12, fn - D / 2 - 14, -14, fn + D / 2 + 14]
        elif k == 'pe': b[1] = -427
        elif k == 'film': b[1] = -427
        elif k == 'donusum': b[1] = 2276; b[0] = fx - W / 2 - 20
        if k == 'pe': b[0] = 538
        YRD.append((k, b))
    for k, b in AVL.items(): YRD.append((k, list(b)))
    yrd = unary_union([box(*b) for _, b in YRD])
    # çevre tesisleri: hücre ızgarası
    XS = [[-514, -279, 0], [0, 300, 460, 697, 914, 1060]]; L = []; ev = 0; HUC = [(-514, -279, 0, 650), (-279, 0, 0, 650), (-279, 0, 650, 755), (0, 460, 0, 150), (0, 460, 150, 250), (0, 460, 250, 440), (0, 460, 440, 755), (460, 1060, 0, 380), (460, 1060, 380, 755), (0, 300, -222, 0), (300, 697, -222, 0), (697, 914, -433, 0), (914, 1060, -433, 0), (0, 300, -433, -222), (300, 697, -433, -222), (0, 460, -720, -433), (460, 914, -720, -433), (914, 1060, -720, -433), (-279, 0, 770, 1130), (-279, 0, 1130, 1500), (0, 330, 770, 1130), (0, 330, 1130, 1500), (0, 330, 1500, 1880), (-560, -514, 0, 300), (-279, 0, -222, 0), (-279, 0, -460, -222), (-279, 0, -720, -460)]
    dolu = [box(*b) for _, b in YRD]
    for hx0, hx1, hn0, hn1 in HUC:
        w, d = hx1 - hx0 - 26, hn1 - hn0 - 24
        if w < 60 or d < 48: continue
        nx = max(1, round(w / 92)); nn = max(1, round(d / 74))
        for i in range(nx):
            for j in range(nn):
                cx = hx0 + 13 + w * (i + .5) / nx; cn = hn0 + 12 + d * (j + .5) / nn; lw, ld = w / nx, d / nn
                if lw < 66 or ld < 56: continue
                R = box(cx - lw / 2 + 2, cn - ld / 2 + 2, cx + lw / 2 - 2, cn + ld / 2 - 2)
                if any(R.intersects(q) for q in dolu) or R.intersects(yol.buffer(4)): continue
                if rng.random() < .10: continue  # boş arsa
                on = 0 if (j == 0 and nn > 1) or (nn == 1 and rng.random() < .5) else pi if j == nn - 1 else (0 if rng.random() < .5 else pi); tip = int(rng.integers(0, 8)); L.append((f'tesis{tip}', cx, cn + (3 if on == 0 else -3), on)); dolu.append(R); z.yuz(R.buffer(-1), .05, BET, 0xe9e9e4); YRD2.append(R.buffer(-1))
    # zeminler
    z.yuz(dun.difference(yol.buffer(3)).difference(yrd), 0.0, CIM); z.yuz(yol, .02, ASF); z.yuz(kal.difference(yrd.buffer(-.1)), .14, KAL); z.kenar(kal.difference(yrd.buffer(-.1)), .0, .14); z.yuz(ref.difference(tram), .16, CIM, 0xf0fff0); z.yuz(ada, .16, CIM, 0xe0ffe0); z.kenar(ref.union(ada), .0, .16); z.yuz(ref.intersection(tram), .165, TOP, 0xc8c8c8); z.yuz(yrd, .06, BET)
    # tramvay rayları
    for s in (-.72, .72):
        for a, b in ((60, 700), (810, 1900)): z.yuz(box(s - .05, a, s + .05, b), .20, BOR, 0x8a8f92)
        z.yuz(box(40, s - .05, 1040, s + .05), .20, BOR, 0x8a8f92)
    # yol çizgileri
    for i, s in enumerate(SOK):
        ad, yn, c, a, b, h, m = s; kes = []
        for j, t in enumerate(SOK):
            if j == i or t[1] == yn: continue
            if t[3] - 14 <= c <= t[4] + 14 and a - 14 <= t[2] <= b + 14: kes.append((t[2] - t[5] - 9, t[2] + t[5] + 9))
        if yn == 'n' and c == 0: kes.append((755 - 46, 755 + 46))
        if yn == 'x' and c == 755: kes.append((-46, 46))
        kes.sort(); S = []; p = a + (2 if not any(q[0] <= a <= q[1] for q in kes) else 0)
        for q0, q1 in kes: (q0 > p + 3) and S.append((p, q0)); p = max(p, q1)
        (b > p + 3) and S.append((p, b)); bx = lambda u0, u1, v0, v1: box(u0, c + v0, u1, c + v1) if yn == 'x' else box(c + v0, u0, c + v1, u1); W_ = []; Y_ = []
        for u0, u1 in S:
            if m: [W_.append(bx(q, min(q + 3, u1), sg * ((h + m) / 2) - .07, sg * ((h + m) / 2) + .07)) for sg in (-1, 1) for q in np.arange(u0 + 2, u1 - 1, 8)]; [W_.append(bx(u0, u1, sg * (h - .35) - .06, sg * (h - .35) + .06)) for sg in (-1, 1)]; [W_.append(bx(u0, u1, sg * (m + .35) - .06, sg * (m + .35) + .06)) for sg in (-1, 1)]
            else: [W_.append(bx(q, min(q + 3, u1), -.07, .07)) for q in np.arange(u0 + 4, u1 - 1, 7)]; [W_.append(bx(u0, u1, sg * (h - .3) - .05, sg * (h - .3) + .05)) for sg in (-1, 1)]
            for uu, sg in ((u0, 1), (u1, -1)):  # dur çizgisi + yaya geçidi
                if uu in (a + 2, b): continue
                ya = (m + .5, h - .4) if m else (.15, h - .4); lo, hi = ya; sd = -sg if yn == 'x' else sg; W_.append(bx(min(uu + sg * 1.0, uu + sg * 1.4), max(uu + sg * 1.0, uu + sg * 1.4), *( (lo, hi) if (sg > 0) == (yn == 'n') else (-hi, -lo))))
                for q in np.arange(-h + .8, h - .5, 1.1):
                    if m and abs(q) < m + .4: continue
                    W_.append(bx(min(uu - sg * 3.2, uu - sg * .2), max(uu - sg * 3.2, uu - sg * .2), q - .25, q + .25))
        z.yuz(unary_union(W_), .032, BYZ)
    # otoparklar ve yükleme alanı çizgileri
    PRK = []; AR = []
    def park(x0, n0, n, yon, sira=1):  # yon 0: araç burnu +n
        for i in range(n):
            x = x0 + i * 2.6; PRK.append(box(x - .05, n0, x + .05, n0 + 5)); 
            if rng.random() < .72: AR.append((x + 1.3, n0 + 2.5, pi / 2 if rng.random() < .8 else -pi / 2, int(rng.integers(0, 6))))
        PRK.append(box(x0 + n * 2.6 - .05, n0, x0 + n * 2.6 + .05, n0 + 5))
    park(-446, -24, 12, 0); park(-386, -24, 12, 0); park(-496, 14, 11, 0); park(-448, 14, 11, 0); park(-392, 14, 12, 0); park(-334, 14, 13, 0); park(566, -424, 10, 0); park(612, -424, 10, 0); park(742, -424, 16, 0); park(816, -424, 16, 0); park(100, 2280, 11, 0); park(154, 2280, 11, 0); park(-60, 1534, 8, 0); park(-60, 1620, 8, 0); park(-502, 392, 4, 0); park(-502, 452, 4, 0); z.yuz(unary_union(PRK), .068, BYZ)
    import hol2
    for k, (fx, fn) in FX.items():
        pl = hol2.DUZ[k](Y()); W, D = BOY[k]; KN = {'g': ('x', -D / 2, -1), 'k': ('x', D / 2, 1), 'b': ('y', -W / 2, -1), 'd': ('y', W / 2, 1)}; 
        for a, b, w, h in pl['kapi']: kk, c, ic = KN[a]; r = (fx + b - w / 2 - .4, fn + c, fx + b + w / 2 + .4, fn + c + ic * 9) if kk == 'x' else (fx + c, fn + b - w / 2 - .4, fx + c + ic * 9, fn + b + w / 2 + .4); G = box(min(r[0], r[2]), min(r[1], r[3]), max(r[0], r[2]), max(r[1], r[3])); z.yuz(G.difference(G.buffer(-.14)), .069, SRI)
        a, b = pl['giris']; kk, c, ic = KN[a]; r = (fx + b - 1.5, fn + c + ic * 8, fx + b + 1.5, fn + c + ic * 24) if kk == 'x' else (fx + c + ic * 8, fn + b - 1.5, fx + c + ic * 22, fn + b + 1.5); z.yuz(box(min(r[0], r[2]), min(r[1], r[3]), max(r[0], r[2]), max(r[1], r[3])), .067, KAL)
    RMP = []; SL = []; BL = []
    for k, (fx, fn) in FX.items():
        W, D = BOY[k]; KN = {'g': ('x', -D / 2 - .25, -1), 'k': ('x', D / 2 + .25, 1), 'b': ('y', -W / 2 - .25, -1), 'd': ('y', W / 2 + .25, 1)}
        for i, (a, b) in enumerate(hol2.DOK[k]):
            kk, c, ic = KN[a]; yon = {('x', -1): 0, ('x', 1): pi, ('y', 1): pi / 2, ('y', -1): -pi / 2}[(kk, ic)]; o = (fx + b, fn + c) if kk == 'x' else (fx + c, fn + b); RMP.append((k, i + 1, *o, yon)); ca, sa = math.cos(yon), math.sin(yon); wb = lambda x0, y0, x1, y1: box(*(lambda P: (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)))([(o[0] + q[0] * ca - q[1] * sa, o[1] + q[0] * sa + q[1] * ca) for q in ((x0, y0), (x1, y1))]))
            [SL.append(wb(s_ * 1.75 - .07, -17.5, s_ * 1.75 + .07, -.6)) for s_ in (-1, 1)]; SL.append(wb(-1.75, -17.6, 1.75, -17.46)); [BL.append(wb(-.06, -y_ - 1.2, .06, -y_)) for y_ in np.arange(1.5, 30, 2.4)]
    for k, L_ in PRKD.items():
        for x, n, r in L_: d = 1 if r > 0 else -1; [BL.append(box(x + s_ * 2.0 - .07, n - 8.2, x + s_ * 2.0 + .07, n + 8.2)) for s_ in (-1, 1)]; BL.append(box(x - 2.0, n - d * 8.2 - .07, x + 2.0, n - d * 8.2 + .07)); [BL.append(box(x - 1.2, n + d * q - .2, x + 1.2, n + d * q + .2)) for q in (4.0,)]
    z.yuz(unary_union(SL), .069, SRI); z.yuz(unary_union(BL).difference(unary_union(SL)), .0685, BYZ)
    for g0 in GEC: z.yuz(box(*g0).intersection(yol.buffer(4.2)).difference(yol.buffer(.02)), .145, ASF)
    # ağaçlar, lambalar, levhalar
    AG = []; LB = []; LV = []; yas = yol.union(kal).buffer(.6).union(unary_union([box(*g0).buffer(3) for g0 in GEC]))
    for i, s in enumerate(SOK):
        ad, yn, c, a, b, h, m = s
        for u in np.arange(a + 20, b - 15, 13.5):
            for sg in (-1, 1):
                p = (u, c + sg * (h + 4.6)) if yn == 'x' else (c + sg * (h + 4.6), u)
                if yol.buffer(3.6).contains(Point(p)) or yrd.buffer(.5).contains(Point(p)) or any(box(*g0).buffer(4).contains(Point(p)) for g0 in GEC): continue
                if rng.random() < .78: AG.append((*p, int(rng.choice([0, 0, 1, 2, 3]))))
            if m > 2 and ref.contains(Point((u, c) if yn == 'x' else (c, u))) and not tram.buffer(1).contains(Point((u, c) if yn == 'x' else (c, u))): AG.append((*((u, c) if yn == 'x' else (c, u)), 3))
        for k, u in enumerate(np.arange(a + 12, b - 8, 34)):
            sg = 1 if k % 2 else -1; p = (u, c + sg * (h + 1.0)) if yn == 'x' else (c + sg * (h + 1.0), u)
            if not yol.buffer(.3).contains(Point(p)) and not any(box(*g0).buffer(2).contains(Point(p)) for g0 in GEC): LB.append((*p, (-pi / 2 if sg > 0 else pi / 2) if yn == 'x' else (pi if sg > 0 else 0)))
    for _ in range(2600):
        p = (rng.uniform(-640, 1120), rng.uniform(-760, 2440)); P = Point(p)
        if yas.contains(P) or yrd.buffer(3).contains(P) or any(d.buffer(1).contains(P) for d in dolu): continue
        if len(AG) < 1500 and rng.random() < .5: AG.append((*p, int(rng.choice([0, 1, 1, 2, 3]))))
    for i, s in enumerate(SOK):  # sokak levhaları: kavşak köşelerinde
        for j, t in enumerate(SOK):
            if i == j or s[1] == t[1] or s[0] == t[0]: continue
            x_, n_ = (t[2], s[2]) if s[1] == 'x' else (s[2], t[2])
            if s[3] - 1 <= (x_ if s[1] == 'x' else n_) <= s[4] + 1 and t[3] - 1 <= (n_ if t[1] == 'n' else x_) <= t[4] + 1 and s[1] == 'x': LV.append((x_ + t[5] + 5.2, n_ - s[5] - 5.2, s[0], t[0]))  # köşe 7 m yuvarlak: kaldırımın içinde kalsın
    return z, dict(tesis=L, araba=AR, agac=AG, lamba=LB, levha=LV, yol=yol, kal=kal, ref=ref, ada=ada, yrd=YRD, rmp=RMP)
YRD2 = []
if __name__ == '__main__':
    z, J = yap(); y = z.y
    for x, n, a, b in J['levha']:  # direk + iki levha
        y.sil(x, n, 0, .04, 3.0, 'z', 0x8d9497, 'boya', 10); y.yazi(a, x + .02, n, 2.85, 1.5, .30, 0, 'mavi', cift=True); y.yazi(b, x, n + .02, 2.50, 1.5, .30, pi / 2, 'mavi', cift=True); y.kat(x, n, .15, .15, 0, 3)
    YON = [(-18, 16, 'AMBALAJ 1  2  3|EK AMBALAJ', '<'), (16, -18, 'FİLM|POLİETİLEN', '>'), (-18, 700, 'GRAVÜR|10008 SOKAK', '<'), (16, 1500, 'AMBALAJ 2', '<'), (16, 1900, 'ALİAĞA|GERİ DÖNÜŞÜM', '^'), (-18, 1850, 'ÇİĞLİ OSB|MERKEZ', 'v')]
    for x, n, t, o in YON: [y.sil(x + s * 1.3, n, 0, .07, 4.6, 'z', 0x8d9497, 'boya', 10) for s in (-1, 1)]; y.yazi(('← ' if o == '<' else '→ ' if o == '>' else '↑ ' if o == '^' else '↓ ') + t, x, n, 3.9, 3.4, 1.3, 0, 'yesil', cift=True); y.kat(x, n, 2.9, .2, 0, 5)
    import disyapi as DY; ACK = [box(*g0).buffer(1.2) for g0 in GEC] + [box(-600, -30, -349, 30), box(-600, 0, -286, 30.5), box(530, -430, 640, -402), box(716, -430, 886, -402), box(60, 2270, 206, 2296), box(-36, 1536, -8, 1597), box(-512, 401, -494, 460)]
    hepyrd = unary_union([box(*b).buffer(-.55, join_style=2) for _, b in J['yrd']]).buffer(.3, join_style=2).buffer(-.3, join_style=2); yapi_ = unary_union([box(v[0] - BOY[k][0] / 2 - 1, v[1] - BOY[k][1] / 2 - 1, v[0] + BOY[k][0] / 2 + 1, v[1] + BOY[k][1] / 2 + 1) for k, v in FX.items()]); CT = 0
    for P in parcala(hepyrd):
        L_ = LineString(P.exterior.coords).difference(unary_union(ACK)).difference(yapi_)
        for g in (L_.geoms if hasattr(L_, 'geoms') else [L_]):
            c = list(g.coords)
            for a, b in zip(c[:-1], c[1:]):
                l = math.hypot(b[0] - a[0], b[1] - a[1])
                if l < 1.5: continue
                DY.citis(y, [a[:2], b[:2]], 2.2, 0x45525a); CT += l; y.kat((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, abs(b[0] - a[0]) + .1, abs(b[1] - a[1]) + .1, 0, 2.2)
    print('çit', round(CT), 'm'); y.yazi('YOKUŞ %8', 15.4, 1945, 2.6, .9, .5, 0, 'sari', cift=True); y.sil(15.4, 1945, 0, .04, 2.4, 'z', 0x8d9497, 'boya', 10)
    Gr = lambda v: [round(float(q), 2) for q in v]; dz = lambda G, t=.6: [[Gr((p[0], -p[1])) for p in P.simplify(t).exterior.coords[:-1]] for P in parcala(G)]
    M = dict(fab=[dict(ad=k, x=v[0], z=-v[1], W=BOY[k][0], D=BOY[k][1], on=ON[k]) for k, v in FX.items()], yer=[[a, *Gr((x, -n, r))] for a, x, n, r in J['tesis']], araba=[[*Gr((x, -n, r)), c] for x, n, r, c in J['araba'] if not (-507 < x < -480 and 381 < n < 400)], agac=[[*Gr((x, -n)), t] for x, n, t in J['agac']], lamba=[Gr((x, -n, r)) for x, n, r in J['lamba']], geri=Gr((-385, 117, 0)), sokak=[[s[0], s[1], s[2] if s[1] == 'n' else -s[2], *(sorted((-s[3], -s[4])) if s[1] == 'n' else (s[3], s[4])), s[5], s[6]] for s in SOK], don=[DON[0], -DON[1], DON[2]], durak=[Gr((-16.6, -220, pi / 2)), Gr((16.6, -520, -pi / 2)), Gr((-16.6, -1020, pi / 2)), Gr((420, -16.6, 0)), Gr((820, 16.6, pi))], tir=[], dok=[[k, i, *Gr((x, -n, r))] for k, i, x, n, r in J['rmp']], kulube=[Gr((x, -n, r)) for x, n, r in KLB], gecit=[Gr((a, -d, c, -b)) for a, b, c, d in GEC], proj=[Gr((x, -n)) for x, n in PROJ], dpark=[[k, *Gr((x, -n, r))] for k, L_ in PRKD.items() for x, n, r in L_], tepe=TEP, yrd=[[k, *Gr((b[0], -b[3], b[2], -b[1]))] for k, b in J['yrd']], yrd2=[Gr((b.bounds[0], -b.bounds[3], b.bounds[2], -b.bounds[1])) for b in YRD2])
    y.aktar(VD + 'zemin.glb', {}, hucre=170, ekmeta=M); print('tesis', len(M['yer']), 'ağaç', len(M['agac']), 'lamba', len(M['lamba']), 'araba', len(M['araba']), 'levha', len(J['levha']), 'rampa', len(M['dok']))
    from PIL import ImageDraw, Image; im = Image.new('RGB', (1000, 1800), (120, 150, 100)); d = ImageDraw.Draw(im); px = lambda x, n: ((x + 640) * .55, (2460 - n) * .55)
    for G, c in ((J['yrd'] and unary_union([box(*b) for _, b in J['yrd']]), (200, 200, 195)), (J['kal'], (180, 170, 160)), (J['yol'], (70, 72, 76))): [d.polygon([px(*p[:2]) for p in P.exterior.coords], fill=c) for P in parcala(G)]; [d.polygon([px(*p[:2]) for p in r.coords], fill=(120, 150, 100)) for P in parcala(G) for r in P.interiors if G is J['yol']]
    for a, x, n, r in J['tesis']: q = px(x, n); d.rectangle((q[0] - 15, q[1] - 10, q[0] + 15, q[1] + 10), fill=(160, 170, 180))
    for k, (x, n) in FX.items(): a, b = px(x - BOY[k][0] / 2, n + BOY[k][1] / 2), px(x + BOY[k][0] / 2, n - BOY[k][1] / 2); d.rectangle((*a, *b), fill=(170, 40, 50)); d.text(a, k, fill=(255, 255, 255))
    for x, n, t in J['agac']: q = px(x, n); d.point(q, fill=(20, 80, 20))
    im.save('/tmp/c/dunya.png')
