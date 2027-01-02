# TIR: markasız Avrupa tipi çekici + 13,6 m tenteli dorse. Eksen: +x ileri, +y sol, z yukarı. Başlangıç = 5. teker (kral pimi) izdüşümü.
# Çekici: ön aks x=3.10, arka aks x=-0.60, burun 4.50, arka -1.45 (5,95 m). Dorse: ön 1.60, arka -12.00 (13,6 m). Toplam 16,5 m.
from ortak import *
BOYA = 0x7a1f2b; SIY = 0x1c1f22; GRK = 0x3a4046; PLS = 0x24282c
ICK, ICA, ICB = 0x3c4045, 0xa39f97, 0x6c6e70  # iç: koyu, açık, orta
def _loft_yol(xf, hw, xb, rc, bow, n=10, nf=9, xs=()):
    """Kabin yatay kesiti (sol arkadan öne, sağ arkaya). Dönen: [(x,y,etiket)]"""
    L = []; xc = xf - rc
    for x in sorted({xb, xc, *[q for q in xs if xb < q < xc]}): L.append((x, hw, 'yan'))
    for i in range(1, n): a = pi / 2 * i / n; L.append((xc + math.sin(a) * rc, hw - rc + math.cos(a) * rc, 'kose'))
    yf = hw - rc
    for i in range(nf + 1): q = yf * (1 - 2 * i / nf); L.append((xf + bow * (1 - (q / yf) ** 2), q, 'on'))
    R = [(x, -q, e) for x, q, e in L[:len(L) - nf - 1]][::-1]; return L + R
def kabin_(y):
    Z = [(.34, 4.44, 1.235, .30), (.42, 4.50, 1.25, .32), (.70, 4.52, 1.25, .32), (.98, 4.52, 1.25, .32), (1.02, 4.50, 1.25, .32), (1.10, 4.49, 1.25, .30), (1.45, 4.48, 1.25, .30), (1.80, 4.46, 1.25, .30), (1.90, 4.45, 1.25, .30), (1.96, 4.43, 1.25, .30), (2.02, 4.41, 1.25, .30), (2.45, 4.27, 1.245, .30), (2.85, 4.14, 1.22, .30), (2.93, 4.11, 1.21, .30), (3.00, 4.09, 1.20, .30), (3.12, 4.06, 1.185, .32), (3.28, 3.96, 1.16, .34), (3.45, 3.80, 1.13, .36), (3.62, 3.58, 1.09, .38), (3.74, 3.34, 1.04, .40), (3.82, 3.05, .97, .40)]
    xs = [2.30, 2.34, 2.42, 2.55, 2.70, 2.80, 2.86, 2.90, 2.93, 3.02, 3.10, 3.2, 3.3, 3.45, 3.60, 3.70, 3.76, 3.80, 3.90]; xb = 2.30; P = []
    for z, xf, hw, rc in Z: P.append([(a, b, z, e) for a, b, e in _loft_yol(xf, hw, xb, rc, .07 if z < 2 else .09, 8, 10, [q for q in xs if q < 3.95])])
    m = min(len(p) for p in P)
    # eşit sayıda nokta: yan noktaları x'e göre yeniden örnekle
    def yen(z, xf, hw, rc): xc = xf - rc; X = [xb + (xc - xb) * (q - xb) / (3.95 - xb) if xc < 3.95 else q for q in xs]; L = _loft_yol(xf, hw, xb, rc, .07 if z < 2 else .09, 8, 10, X[1:]); return [(a, b, z) for a, b, e in L]
    P = [yen(*q) for q in Z]; n = len(P[0]); assert all(len(p) == n for p in P); A = np.array(P); N = np.zeros_like(A)
    du = np.zeros_like(A); dv = np.zeros_like(A); du[:, 1:-1] = A[:, 2:] - A[:, :-2]; du[:, 0] = A[:, 1] - A[:, 0]; du[:, -1] = A[:, -1] - A[:, -2]; dv[1:-1] = A[2:] - A[:-2]; dv[0] = A[1] - A[0]; dv[-1] = A[-1] - A[-2]; N = np.cross(dv, du); N /= np.linalg.norm(N, axis=2, keepdims=True); o = np.array((3.2, 0, 1.8)); s = np.sign(np.sum(N * (A - o), 2, keepdims=True)); s[s == 0] = 1; N *= s
    G = {}; yn = len([0 for a in P[0] if a[1] > 0 and abs(a[1] - 1.235) < 1e-6]) if False else None
    nx = len([1 for q in xs])  # yan noktalar: 0..nx (son xc)
    def sinif(c, k, i):  # c: hücre merkezi
        x, q, z = c; yan = abs(q) > 1.05 and x < Z[k][1] - Z[k][3] - .01; ay = abs(q)
        if yan:
            if (x - 3.10) ** 2 + (z - .505) ** 2 < .64 ** 2: return None
            if z < .98 and x > 3.62 and x < 4.16: return None  # basamak boşluğu
            kap = 2.88 < x < 3.92 or 2.88 < x; 
            if 2.86 < x < 2.935 and z > 1.0 and z < 2.98: return 'bosluk'
            if x > 2.93 and 1.0 < z < 2.98: 
                if z > 2.0 and z < 2.90 and x < 3.96: return 'kcam' if x > 3.0 else 'kcer'
                if 1.90 < z <= 2.0 or z >= 2.90: return 'kcer' if z < 2.0 else 'kboya'
                return 'kboya'
            if z < .98: return 'plas'
            return 'boya'
        on = x > Z[k][1] - Z[k][3] * 1.1
        if z < .42: return 'plas'
        if z < 1.0: return 'boya' if z > .44 else 'plas'
        if 1.0 <= z < 1.03: return 'plas'
        if z < 1.93 and ay < .86: return 'izg'
        if 1.93 <= z < 2.02: return 'plas'
        if 2.02 <= z < 2.93: return 'cam' if ay < 1.12 else 'plas'
        if 2.93 <= z < 3.02 and ay < 1.1: return 'plas'
        return 'boya'
    for k in range(len(Z) - 1):
        for i in range(n - 1):
            c = (A[k, i] + A[k, i + 1] + A[k + 1, i] + A[k + 1, i + 1]) / 4; t = sinif(c, k, i)
            if t: G.setdefault((t, 1 if c[1] > 0 else -1), []).append((k, i))
    REN = dict(boya=(BOYA, 'boyap'), kboya=(BOYA, 'boyap'), plas=(PLS, 'plastik'), izg=(0x15181a, 'plastik'), cam=(0x9fb8c2, 'cam'), kcam=(0x9fb8c2, 'cam'), kcer=(SIY, 'plastik'), bosluk=(0x0a0b0c, 'plastik'))
    def yaz(t, L, ic=False):
        V, NN, F = [], [], []; h = {}
        for k, i in L:
            q = []
            for a, b in ((k, i), (k, i + 1), (k + 1, i + 1), (k + 1, i)):
                if (a, b) not in h: h[(a, b)] = len(V); nn = N[a, b]; V.append(A[a, b] - nn * (.045 if ic else 0)); NN.append(-nn if ic else nn)
                q.append(h[(a, b)])
            f = np.cross(V[q[1]] - V[q[0]], V[q[2]] - V[q[0]]); F += [(q[0], q[1], q[2]), (q[0], q[2], q[3])] if np.dot(f, NN[q[0]]) > 0 else [(q[0], q[2], q[1]), (q[0], q[3], q[2])]
        r, mal = REN[t] if not ic else (ICB if t in ('kboya', 'boya') else ICK, 'plastik'); y.sinif = 0; y.ekle(mal, V, NN, [(0, 0)] * len(V), F, C(r)); y.sinif = None
    for (t, s), L in sorted(G.items()):
        if t in ('kboya', 'kcam', 'kcer'): y.grup('kapi_' + ('sol' if s > 0 else 'sag'), (3.93, s * 1.22, 1.9), dict(tip='mentese', eksen='z', yon=-s))
        yaz(t, L)
        if t not in ('cam', 'kcam'): yaz(t, [q for q in L if A[q[0], q[1]][2] > 1.0 or t != 'plas'], True) if t not in ('izg',) else None
        y.ana()
    # çatı kapağı
    T = A[-1]; c = np.array((T[:, 0].mean(), 0, 3.87)); V = [c] + list(T); nn = [(0, 0, 1)] + [(0, 0, 1)] * len(T); F = []
    for i in range(len(T) - 1): f = np.cross(V[i + 1] - V[0], V[i + 2] - V[0]); F.append((0, i + 1, i + 2) if f[2] > 0 else (0, i + 2, i + 1))
    F += [(0, len(T), 1), (0, 1, len(T))]; y.ekle('boyap', V, nn, [(0, 0)] * len(V), F, C(BOYA))
    # arka duvar (dış + iç)
    bk = [(p[-1][1] * -1, p[0][2]) for p in P]; 
    for s, mal, r in ((-1, 'boyap', BOYA), (1, 'plastik', ICB)):
        x = xb + (.0 if s < 0 else .05); V = []; F = []
        for k in range(len(P)): V += [(x, A[k, 0][1], A[k, 0][2]), (x, A[k, -1][1], A[k, -1][2])]
        for k in range(len(P) - 1): a = 2 * k; f = np.cross(np.array(V[a + 1]) - V[a], np.array(V[a + 3]) - V[a]); F += [(a, a + 1, a + 3), (a, a + 3, a + 2)] if f[0] * s > 0 else [(a, a + 3, a + 1), (a, a + 2, a + 3)]
        y.sinif = 0; y.ekle(mal, V, [(s, 0, 0)] * len(V), [(0, 0)] * len(V), F, C(r)); y.sinif = None
def teker(y, tip=0):
    """tip 0: ön tekli 315/70, 1: arka çiftli, 2: dorse 385/65. Merkez (0,0,0), eksen y, dış yüz +y."""
    R = .505 if tip < 2 else .535; B = .315 if tip < 2 else .385
    for k, yy in enumerate((0,) if tip != 1 else (0, -.345)):
        P = [(R * .575, -B * .46), (R * .62, -B * .5), (R * .86, -B * .5), (R * .955, -B * .46), (R * .985, -B * .40), (R, -B * .34), (R, B * .34), (R * .985, B * .40), (R * .955, B * .46), (R * .86, B * .5), (R * .62, B * .5), (R * .575, B * .46)]; y.torna(0, yy, 0, P, 'y', 0x17181a, 'kaucuk', 52, keskin=.75)
        [y.torna(0, yy, 0, [(R + .0005, q - .006), (R * .972, q), (R + .0005, q + .006)], 'y', 0x0c0d0e, 'kaucuk', 48) for q in (-B * .22, -B * .075, B * .075, B * .22)]; [(y.it((0, yy, 0), (0, a, 0)), y.kutu(R - .012, R + .0022, -B * .345, -B * .30, -.006, .006, 0x0c0d0e, 'kaucuk', pah=0), y.kutu(R - .012, R + .0022, B * .30, B * .345, -.006, .006, 0x0c0d0e, 'kaucuk', pah=0), y.cek()) for a in np.arange(0, 6.28, pi / 26)]
        rj = R * .58; of = (.05 if tip == 0 else -.13 if tip == 1 and k == 0 else .13 if tip == 1 else -.02)
        y.torna(0, yy, 0, [(rj, -B * .46), (rj * .97, -B * .42), (rj * .90, -B * .30), (rj * .90, B * .30), (rj * .97, B * .42), (rj, B * .46)], 'y', 0xc9cdcf, 'krom', 48)
        q = yy + (B * .36 if tip == 0 else -.02 if tip == 1 else .03); y.torna(0, q, 0, [(rj * .91, -.10 if tip == 0 else .0), (rj * .80, -.03), (rj * .66, .0), (rj * .50, .005), (rj * .46, -.02), (.0, -.02)] if tip == 0 else [(rj * .91, .10), (rj * .82, .02), (rj * .62, -.03), (rj * .50, -.03), (rj * .46, .0), (0, .0)], 'y', 0xc2c6c8, 'krom', 44)
        for j in range(10): a = 2 * pi * j / 10 + .3; z0 = q + (.0 if tip == 0 else -.03); [y.sil(math.cos(a) * rj * .58, z0 - .002, math.sin(a) * rj * .58, .016, .03 if tip == 0 else .036, 'y', 0x8d9294, 'krom', 6)]; y.sil(math.cos(a + .31) * rj * .74, q - (.028 if tip == 0 else -.0), math.sin(a + .31) * rj * .74, rj * .085, .004, 'y', 0x0e0f10, 'plastik', 16, pah=0)
    y.torna(0, (B * .36 if tip == 0 else -.02 if tip == 1 else .03), 0, [(.0, .09 if tip == 0 else .16), (.10, .085 if tip == 0 else .155), (.125, .05 if tip == 0 else .10), (.13, -.03)], 'y', 0x8d9294 if tip == 0 else 0x3a3f44, 'celik', 30); [y.sil(math.cos(a) * .07, (B * .36 if tip == 0 else -.02 if tip == 1 else .03) + (.085 if tip == 0 else .155), math.sin(a) * .07, .008, .008, 'y', 0x6d7274, 'celik', 6) for a in np.arange(0, 6.2, pi / 4)]
    y.meta['boy'] = 1.1; y.nkt('genel', 0, .2, 0, d=1.6, b=(.5, 1, .2)); return y
def teker_on(y): return teker(y, 0)
def teker_arka(y): return teker(y, 1)
def teker_dorse(y): return teker(y, 2)
def cekici(y):
    kabin_(y); AY = lambda *a, **k: None
    # şasi
    for s in (-1, 1): y.kutu(-1.42, 4.1, s * .38 - .04, s * .38 + .04, .72, 1.0, GRK, pah=.008); y.kutu(-1.42, 4.1, s * .38 - (.09 if s > 0 else 0), s * .38 + (0 if s > 0 else .09), .99, 1.0, GRK, pah=0)
    [y.kutu(x - .05, x + .05, -.38, .38, .74, .96, GRK, pah=.006) for x in (-1.35, -.1, .9, 1.9)]; y.kutu(-1.46, -1.40, -.50, .50, .74, 1.0, GRK, pah=.01)
    y.sil(-.60, 0, .505, .085, 1.7, 'y', GRK, 'boya', 22, ort=True); y.torna(-.60, 0, .505, [(.0, -.20), (.14, -.17), (.20, -.06), (.20, .06), (.14, .17), (0, .20)], 'x', GRK, 'boya', 30); y.sil(3.10, 0, .44, .07, 1.7, 'y', GRK, 'boya', 18, ort=True); y.boru([(2.4, 0, .80), (-.45, 0, .56)], .055, 0x6d7274, 'celik', 16)  # kardan mili
    for s in (-1, 1): [y.sil(-.60 + q, s * .62, .62, .13, .24, 'z', 0x17181a, 'kaucuk', 24) for q in (-.45, .42)]; y.kutu(-1.15, -.05, s * .62 - .05, s * .62 + .05, .55, .62, GRK, pah=.01); y.kutu(2.5, 3.7, s * .55 - .05, s * .55 + .05, .55, .60, 0x50565c, 'celik', pah=.01)
    # motor + şanzıman alt görünüş
    y.kutu(2.35, 3.95, -.42, .42, .60, 1.25, 0x50575c, 'celik', pah=.04); y.kutu(1.55, 2.35, -.28, .28, .55, 1.05, 0x6d7478, 'celik', pah=.06)
    # depolar, akü, hava tankları, egzoz
    y.kutu(.55, 2.15, .62, 1.20, .42, 1.02, 0xc9cdd0, 'krom', pah=.07); [y.kutu(x - .03, x + .03, .60, 1.215, .40, 1.035, GRK, 'kaucuk', pah=.01) for x in (.85, 1.85)]; y.sil(1.9, 1.02, 1.02, .05, .03, 'z', PLS, 'plastik', 18); y.kutu(.55, 1.15, -1.20, -.62, .42, 1.02, 0xc9cdd0, 'krom', pah=.07); y.kutu(1.25, 2.15, -1.18, -.62, .42, 1.0, PLS, 'plastik', pah=.03); y.yazi('AdBlue', .85, -1.205, .9, .28, .09, stil='mavi')
    [y.sil(.05 + k * .0, s * .58, .62 + k * .0, .125, .62, 'x', GRK, 'boya', 22) for k in (0,) for s in (-1, 1)] if False else [y.sil(-.02, s * .24, .60, .115, .55, 'x', GRK, 'boya', 22) for s in (-1, 1)]
    for s in (-1, 1): y.kutu(.50, 2.25, s * 1.235 - .012, s * 1.235 + .012, .36, 1.06, BOYA, 'boyap', pah=.01)  # yan etek
    # çamurluklar
    for s in (-1, 1):
        for cx, r, a0, a1 in ((-.60, .60, .12, pi - .12),):
            V = []; nn = []; F = []; m = 14
            for j in range(m + 1): a = a0 + (a1 - a0) * j / m; V += [(cx + math.cos(a) * r, s * .72, .505 + math.sin(a) * r), (cx + math.cos(a) * r, s * 1.25, .505 + math.sin(a) * r)]; nn += [(math.cos(a), 0, math.sin(a))] * 2
            for j in range(m): a = 2 * j; f = np.cross(np.array(V[a + 1]) - V[a], np.array(V[a + 3]) - V[a]); F += [(a, a + 1, a + 3), (a, a + 3, a + 2)] if np.dot(f, nn[a]) > 0 else [(a, a + 3, a + 1), (a, a + 2, a + 3)]
            y.sinif = 0; y.ekle('plastik', V, nn, [(0, 0)] * len(V), F, C(PLS)); y.ekle('plastik', [np.array(v) - np.array(q) * .012 for v, q in zip(V, nn)], [(-a, -b, -c) for a, b, c in nn], [(0, 0)] * len(V), [(a, c, b) for a, b, c in F], C(PLS)); y.sinif = None
        y.boru([(3.10 + math.cos(a) * .635, s * 1.245, .505 + math.sin(a) * .635) for a in np.linspace(.12, pi - .05, 19)], .032, PLS, 'plastik', 8, don=.001); y.kutu(-1.24, -1.22, s * .98 - .25, s * .98 + .25, .15, .62, SIY, 'kaucuk', pah=0)
        # davlumbaz iç yüzü
        V = []; nn = []; F = []; m = 12
        for j in range(m + 1): a = .1 + (pi - .2) * j / m; V += [(3.10 + math.cos(a) * .62, s * .80, .505 + math.sin(a) * .62), (3.10 + math.cos(a) * .62, s * 1.24, .505 + math.sin(a) * .62)]; nn += [(-math.cos(a), 0, -math.sin(a))] * 2
        for j in range(m): a = 2 * j; f = np.cross(np.array(V[a + 1]) - V[a], np.array(V[a + 3]) - V[a]); F += [(a, a + 1, a + 3), (a, a + 3, a + 2)] if np.dot(f, nn[a]) > 0 else [(a, a + 3, a + 1), (a, a + 2, a + 3)]
        y.sinif = 0; y.ekle('plastik', V, nn, [(0, 0)] * len(V), F, C(0x101214)); y.sinif = None
        # basamaklar
        [(y.kutu(3.66, 4.14, s * 1.06 - .17, s * 1.06 + .17, z - .03, z, PLS, 'plastik', pah=.01), y.kutu(3.69, 4.11, s * 1.10 - .12, s * 1.10 + .12, z, z + .004, 0x8d9294, 'izgara', pah=0)) for z in (.46, .78, 1.08)]; y.kutu(3.60, 4.20, s * .88 - .02, s * .88 + .02, .36, 1.2, PLS, 'plastik', pah=0); y.kutu(4.16, 4.20, s * 1.05 - .19, s * 1.05 + .19, .36, 1.0, PLS, 'plastik', pah=.006); y.kutu(3.60, 3.64, s * 1.05 - .19, s * 1.05 + .19, .36, 1.0, PLS, 'plastik', pah=.006)
        # tutamaklar (basamağın iki yanı)
        y.boru([(4.02, s * 1.27, 1.25), (4.03, s * 1.315, 1.30), (3.98, s * 1.315, 1.95), (3.97, s * 1.26, 2.0)], .014, SIY, 'plastik', 8); y.boru([(2.84, s * 1.25, 1.35), (2.84, s * 1.31, 1.40), (2.84, s * 1.31, 2.55), (2.84, s * 1.24, 2.60)], .014, SIY, 'plastik', 8)
        # kapı kolu (kapı grubunda)
        y.grup('kapi_' + ('sol' if s > 0 else 'sag'), (3.93, s * 1.22, 1.9), dict(tip='mentese', eksen='z', yon=-s)); y.kutu(2.98, 3.20, min(s * 1.25, s * 1.285), max(s * 1.25, s * 1.285), 1.30, 1.36, SIY, 'plastik', pah=.008); y.kutu(3.02, 3.9, min(s * 1.12, s * 1.20), max(s * 1.12, s * 1.20), 1.10, 1.92, ICB, 'plastik', pah=.02); y.kutu(3.15, 3.75, min(s * 1.05, s * 1.13), max(s * 1.05, s * 1.13), 1.62, 1.70, ICK, 'plastik', pah=.015); y.kutu(3.10, 3.80, min(s * 1.04, s * 1.13), max(s * 1.04, s * 1.13), 1.14, 1.36, ICK, 'plastik', pah=.02); [y.buton(3.55 + k * .045, s * 1.04, 1.69, 0x3a3f43) if False else y.kutu(3.50 + k * .05, 3.535 + k * .05, min(s * 1.06, s * 1.10), max(s * 1.06, s * 1.10), 1.70, 1.708, 0x50565c, 'plastik', pah=0) for k in range(4)]; y.boru([(3.05, s * 1.11, 1.55), (3.05, s * 1.06, 1.55), (3.05, s * 1.06, 1.80), (3.05, s * 1.11, 1.80)], .012, ICK, 'plastik', 7); y.ana()
        # aynalar: ana + geniş açı + kaldırım
        y.boru([(4.02, s * 1.22, 2.80), (4.12, s * 1.40, 2.82), (4.14, s * 1.48, 2.70)], .022, SIY, 'plastik', 9); y.boru([(4.05, s * 1.22, 1.98), (4.14, s * 1.40, 1.96), (4.15, s * 1.48, 2.02)], .022, SIY, 'plastik', 9); y.kutu(4.06, 4.19, s * 1.50 - .125, s * 1.50 + .125, 1.98, 2.72, SIY, 'plastik', pah=.035)
        y.yuzey((4.056, s * 1.50 - .105, 2.27) if s > 0 else (4.056, s * 1.50 - .105, 2.27), (0, .21, 0), (0, 0, .42), 0xffffff, 'ayna_' + ('sol' if s > 0 else 'sag')) if False else None
    # aynalar: cam yüzleri (arkaya bakar) — oyun bunları canlı görüntüyle değiştirir
    y.meta['ek']['ayna'] = [dict(ad='sol', p=[4.052, 2.48, -1.50], w=.215, h=.43), dict(ad='solg', p=[4.052, 2.115, -1.50], w=.215, h=.22), dict(ad='sag', p=[4.052, 2.48, 1.50], w=.215, h=.43), dict(ad='sagg', p=[4.052, 2.115, 1.50], w=.215, h=.22)]
    # ön: ızgara lamelleri, far grubu, sis, plaka, silecek
    for k in range(9): z = 1.12 + k * .085; w = .84; [y.kutu(4.535 - .0 * k + .0, 4.56, a, b, z, z + .030, 0x2c3034, 'plastik', pah=.006) for a, b in ((-w, w),)]
    y.kutu(4.53, 4.565, -.86, .86, 1.86, 1.90, 0xc9cdd0, 'krom', pah=.006)
    for s in (-1, 1):
        y.it((4.49, s * .90, .80), (0, 0, s * .20)); y.kutu(-.08, .055, -.27, .25, -.15, .14, 0x0d0f10, 'plastik', pah=.03); [(y.torna(.050, q, 0, [(.030, -.02), (.085, .004), (.095, .008), (.10, .0)], 'x', 0xdfe6ea, 'krom', 30), y.sil(.046, q, 0, .036, .006, 'x', 0x9fb4c0, 'krom', 22)) for q in (-.13, .10)]; y.cek()
    # aydınlatma parçaları (oyun gruplarını yakar)
    def lam(ad, L, renk): y.grup('isik_' + ad, (0, 0, 0), dict(tip='isik')); [y.kutu(*q, renk, 'isikli', pah=0) if not isinstance(q[5], str) else y.sil(*q[:3], q[3], q[4], q[5], renk, 'isikli', 20, pah=0) for q in L]; y.ana()
    fx = lambda s, q, dz: y.dunya((4.43, s * .98, .84 + dz))
    def farp(s, q): a = s * .20; return (4.49 + math.cos(a) * .056 - math.sin(a) * q, s * .90 + math.sin(a) * .056 + math.cos(a) * q, .80)
    lam('kisa', [(*farp(s, -.13), .038, .006, 'x') for s in (-1, 1)], 0xfff6e4); lam('uzun', [(*farp(s, .10), .038, .006, 'x') for s in (-1, 1)], 0xfff8ec); lam('park', [(4.55, 4.562, s * .84 - .20, s * .84 + .20, .935, .952) for s in (-1, 1)] + [(3.70, 3.72, s * .55 - .05, s * .55 + .05, 3.66, 3.69) for s in (-1, 1)], 0xfdf3dc); lam('sol_on', [(4.28, 4.33, 1.235, 1.262, .80, .90), (4.20, 4.24, 1.615, 1.63, 2.05, 2.65)], 0xff8a10); lam('sag_on', [(4.28, 4.33, -1.262, -1.235, .80, .90), (4.20, 4.24, -1.63, -1.615, 2.05, 2.65)], 0xff8a10); lam('sis', [(4.52, 4.535, s * .62 - .06, s * .62 + .06, .52, .58) for s in (-1, 1)], 0xfff0d0)
    lam('arka', [(-1.475, -1.46, s * .88 - .06, s * .88 + .06, .84, .92) for s in (-1, 1)], 0xc01010); lam('fren', [(-1.476, -1.46, s * .74 - .06, s * .74 + .06, .84, .92) for s in (-1, 1)], 0xff1408); lam('geri', [(-1.475, -1.46, s * 1.02 - .05, s * 1.02 + .05, .84, .92) for s in (-1, 1)], 0xffffff); lam('sol_arka', [(-1.475, -1.46, 1.09, 1.18, .84, .92)], 0xff8a10); lam('sag_arka', [(-1.475, -1.46, -1.18, -1.09, .84, .92)], 0xff8a10); [y.kutu(-1.46, -1.40, s * .94 - .28, s * .94 + .28, .80, .96, 0x1a1c1e, 'plastik', pah=.01) for s in (-1, 1)]
    lam('tepe', [(4.00, 4.02, q - .05, q + .05, 3.20, 3.225) for q in (-.9, -.45, 0, .45, .9)], 0xffb040); y.yazi('35 BKM 35', 4.535, 0, .62, .52, .11, pi / 2, stil='levha'); y.yazi('35 BKM 35', -1.47, 0, .66, .52, .11, -pi / 2, stil='levha')
    for k, q in enumerate((-.62, .18)): y.grup(f'silecek{k}', (4.475, q, 1.985), dict(tip='silecek')); y.boru([(4.475, q, 1.985), (4.33, q + .44, 2.38)], .009, SIY, 'plastik', 6); y.boru([(4.45, q + .14, 2.05), (4.235, q + .62, 2.62)], .008, SIY, 'kaucuk', 6); y.ana()
    y.kutu(4.05, 4.40, -1.14, 1.14, 2.93, 2.96, SIY, 'fume', pah=.01)  # güneşlik
    # 5. teker tablası + kilit kolu, köprü sacı, hortumlar
    y.lev([(-.48, 1.06), (.44, 1.06), (.50, 1.10), (.50, 1.15), (-.40, 1.15), (-.62, 1.08)], -.46, .46, 0x3a3f43, 'celik', pah=.01); y.kutu(-.66, -.05, -.09, .09, 1.05, 1.152, 0x15171a, 'murekkep', pah=0); y.torna(0, 0, 1.10, [(.055, 0), (.10, 0), (.10, .053), (.055, .053)], 'z', 0x6d7274, 'celik', 30); [y.kutu(-.15, .15, s * .40 - .06, s * .40 + .06, .98, 1.07, 0x3a3f43, 'celik', pah=.01) for s in (-1, 1)]; y.grup('kilitkolu', (.05, .46, 1.06), dict(tip='git', eksen='y', yol=.16)); y.boru([(.05, .40, 1.06), (.05, .78, 1.05), (.05, .84, 1.02)], .012, 0xe0b010, 'boya', 8); y.boru([(.02, .84, 1.02), (.08, .84, 1.02)], .012, 0xe0b010, 'boya', 8); y.ana()
    y.kutu(.60, 2.2, -.55, .55, 1.005, 1.03, 0x8d9294, 'izgara', pah=0); y.sil(2.05, .0, 1.03, .03, 1.5, 'z', GRK, 'boya', 12); y.kutu(1.99, 2.11, -.30, .30, 1.72, 1.80, GRK, pah=.01)
    for k, (c, q, ad) in enumerate(((0xc01a14, .20, 'hortum_kirmizi'), (0xf0b010, 0, 'hortum_sari'), (0x1a1c1e, -.20, 'kablo'))):
        y.sil(1.985, q, 1.76, .020, .05, '-x' if False else 'x', c, 'plastik', 14); y.grup(ad, (1.97, q, 1.74), dict(tip='hortum')); P = [(1.97 + math.sin(t * 2 * pi * 9) * .045 - .0, q + math.cos(t * 2 * pi * 9) * .045, 1.72 - t * .55) for t in np.linspace(0, 1, 110)]; y.boru([(1.97, q, 1.76)] + P + [(1.97, q, 1.12)], .008, c, 'plastik', 6, don=.001); y.ana()
    # ---- kabin içi ----
    y.kutu(2.36, 4.34, -1.16, 1.16, 1.40, 1.45, ICK, 'kaucuk', pah=0); y.kutu(2.8, 4.1, -.34, .34, 1.45, 1.58, ICK, 'kaucuk', pah=.05)  # motor tüneli
    y.kutu(2.36, 3.02, -1.14, 1.14, 1.45, 1.95, ICB, 'plastik', pah=.03); y.kutu(2.36, 3.02, -1.12, 1.12, 1.95, 2.08, 0x5a6470, 'bez', pah=.05); y.kutu(2.42, 2.80, .55, 1.05, 2.08, 2.18, 0xd8d8d2, 'bez', pah=.05)  # yatak
    y.kutu(2.36, 2.95, -1.10, 1.10, 3.05, 3.40, ICA, 'plastik', pah=.05); y.kutu(3.55, 4.0, -1.05, 1.05, 2.96, 3.16, ICA, 'plastik', pah=.04)  # üst dolaplar
    for s in (-1, 1): y.kutu(2.37, 2.40, min(s * .2, s * 1.1), max(s * .2, s * 1.1), 2.15, 3.0, 0x6a6c70, 'bez', pah=0)
    # koltuklar
    for s, ad in ((1, 'surucu'), (-1, 'yolcu')):
        q = s * .62; y.grup('koltuk_' + ad, (3.12, q, 1.45), dict(tip='koltuk')); y.torna(3.12, q, 1.45, [(.20, 0), (.23, .03), (.20, .06), (.23, .09), (.20, .12), (.23, .15), (.20, .18)], 'z', SIY, 'kaucuk', 26); y.kutu(2.86, 3.40, q - .25, q + .25, 1.63, 1.68, ICK, 'plastik', pah=.02); y.kutu(2.86, 3.42, q - .26, q + .26, 1.68, 1.80, 0x34383c, 'bez', pah=.045); [y.kutu(2.92, 3.40, q + t * .23 - .04, q + t * .23 + .04, 1.72, 1.84, 0x7a1f2b, 'bez', pah=.035) for t in (-1, 1)]
        y.it((2.90, q, 1.78), (0, -.16, 0)); y.kutu(-.10, .04, -.25, .25, 0, .66, 0x34383c, 'bez', pah=.05); [y.kutu(-.06, .07, t * .22 - .045, t * .22 + .045, .08, .58, 0x7a1f2b, 'bez', pah=.035) for t in (-1, 1)]; y.kutu(-.08, .03, -.14, .14, .68, .90, 0x34383c, 'bez', pah=.045); y.cek(); [y.kutu(2.88, 3.22, q + t * .31 - .03, q + t * .31 + .03, 2.02, 2.08, ICK, 'plastik', pah=.015) for t in ((-1, 1) if s > 0 else (-1, 1))]; y.boru([(2.85, q + s * .27, 2.55), (2.98, q + s * .18, 2.35), (3.05, q - s * .15, 1.86)], .018, 0x1a1c1e, 'bez', 6); y.ana()
    # gösterge tablosu (torpido): sürücüyü saran iki parça
    D = [(4.38, 1.45), (4.38, 2.0), (4.22, 2.03), (3.98, 1.99), (3.90, 1.90), (3.96, 1.72), (4.06, 1.52), (4.08, 1.45)]; y.lev([(a, b) for a, b in D], -1.16, 1.16, ICK, 'plastik', pah=.02); y.lev([(4.30, 1.99), (4.10, 2.12), (3.92, 2.09), (3.86, 2.02), (3.90, 1.90), (4.3, 1.90)], .28, 1.0, ICK, 'plastik', pah=.02); y.it((3.875, .64, 1.955), (0, 0, pi / 2)); y.it((0, 0, 0), (.38, 0, 0)); y.cek(); y.cek()
    y.meta['ek']['gosterge'] = dict(p=[3.868, 1.965, -.64], w=.56, h=.20, egim=.38); y.meta['ek']['orta'] = dict(p=[3.895, 1.86, -.02], w=.30, h=.19, egim=.35)
    y.lev([(4.1, 1.45), (4.05, 1.98), (3.86, 1.95), (3.80, 1.70), (3.82, 1.45)], -.22, .24, ICB, 'plastik', pah=.02)
    for r in range(2):
        for k in range(6): y.it((3.825 + r * .008, -.155 + k * .062, 1.70 - r * .065), (0, -.25, 0)); y.kutu(-.012, .01, -.024, .024, -.022, .022, 0x24282c, 'plastik', pah=.004); y.kutu(-.0135, -.012, -.008, .008, -.003, .007, 0xcfd8dc, 'isikli3', pah=0); y.cek()
    # hava frenleri: park (kırmızı uç) + dorse freni, vites kolu
    for ad, q, c in (('parkfren', .34, 0xc01a14), ('dorsefren', .30, 0xf0b010)):
        pass
    y.kutu(3.76, 3.90, .26, .36, 1.60, 1.66, ICB, 'plastik', pah=.01); y.grup('parkfren', (3.80, .31, 1.66), dict(tip='mentese', eksen='y', yon=1)); y.kutu(3.79, 3.81, .30, .32, 1.66, 1.72, GRI, 'celik', pah=0); y.sil(3.80, .31, 1.72, .018, .04, 'z', 0xc01a14, 'plastik', 16); y.ana(); y.kutu(3.80, 3.90, -.02, .08, 1.50, 1.56, ICB, 'plastik', pah=.01); y.grup('dorsefren', (3.79, .15, 1.60), dict(tip='git', eksen='x', yol=.03)); y.sil(3.76, .15, 1.575, .012, .05, 'x', GRI, 'celik', 12); y.sil(3.735, .15, 1.575, .030, .028, 'x', 0xf0b010, 'plastik', 8); y.ana()
    # direksiyon + kolon + kollar
    y.boru([(4.05, .64, 1.62), (3.86, .64, 1.86), (3.74, .64, 1.955)], .045, ICK, 'plastik', 14); y.kutu(3.74, 3.90, .56, .72, 1.84, 1.98, ICK, 'plastik', pah=.02); wx, wz, eg = 3.62, 2.04, .52
    y.grup('direksiyon', (wx, .64, wz), dict(tip='direksiyon', egim=eg)); y.it((wx, .64, wz), (0, -eg, 0)); R = .225
    P = [(0, math.cos(a) * R, math.sin(a) * R) for a in np.linspace(0, 2 * pi, 41)]; y.boru(P, .0165, 0x17191b, 'kaucuk', 10, don=.0005, kap=False); [y.boru([(0, math.cos(a) * .05, math.sin(a) * .05), (.01, math.cos(a) * (R - .01), math.sin(a) * (R - .01))], .013, 0x50565c, 'celik', 8) for a in (.18, pi - .18, -pi / 2 - .25, -pi / 2 + .25)]; y.sil(-.012, 0, 0, .075, .05, 'x', 0x17191b, 'plastik', 30, pah=.012); [y.kutu(-.016, -.008, s * .115 - .03, s * .115 + .03, -.02, .025, 0x2c3034, 'plastik', pah=.004) for s in (-1, 1)]; y.cek(); y.ana()
    y.grup('sinyalkolu', (3.78, .70, 1.95), dict(tip='mentese', eksen='x', yon=1)); y.boru([(3.78, .71, 1.95), (3.74, .86, 1.97)], .009, 0x24282c, 'plastik', 8); y.ana(); y.grup('viteskolu', (3.78, .58, 1.95), dict(tip='mentese', eksen='x', yon=1)); y.boru([(3.78, .57, 1.95), (3.74, .42, 1.97)], .009, 0x24282c, 'plastik', 8); y.sil(3.74, .43, 1.97, .015, .03, '-x' if False else 'x', 0x24282c, 'plastik', 12); y.ana()
    # pedallar, telsiz, bardak, evrak
    for ad, q, w in (('gaz', .50, .035), ('fren', .68, .045)): y.grup('pedal_' + ad, (4.06, q, 1.62), dict(tip='mentese', eksen='y', yon=1)); y.it((4.03, q, 1.50), (0, .55, 0)); y.kutu(-.01, .01, -w, w, 0, .17, 0x1a1c1e, 'kaucuk', pah=.005); y.cek(); y.ana()
    y.kutu(3.60, 3.78, -.52, -.16, 2.955 - .06, 2.965, ICK, 'plastik', pah=.01); [y.kutu(3.50, 3.52, q - .32, q + .32, 2.78, 2.95, ICA, 'bez', pah=.004) for q in (-.62, .62)] if False else None; y.sil(3.90, -.05, 2.0, .035, .09, 'z', 0xe8e4da, 'plastik', 18); y.kutu(3.92, 4.14, -.75, -.45, 2.02, 2.025, 0xf4f4ee, 'plastik', pah=0); y.yuzey((3.0, -.2, 3.03), (0, .4, 0), (.3, 0, 0), 0xfff4dc, 'isikli3') if False else None
    y.meta['ek']['cekici'] = dict(on=3.10, arka=-.60, iz=1.02, yuk=1.15, burun=4.50, son=-1.45, goz=[3.20, 2.62, -.64], koltuk=[3.12, 1.80, -.64], dir=[wx, wz, -.64], dirR=.225, kapi=[3.55, -1.25], bas=[[.46, 3.90], [.78, 3.90], [1.08, 3.90], [1.45, 3.75]])
    y.kat(1.5, 0, 6.0, 2.5, 0, 3.8); N = y.nkt; N('genel', 1.5, 0, 1.8, d=8); N('besteker', 0, 0, 1.12, d=2.2, b=(-.6, 1, .6)); N('hortum', 1.97, 0, 1.5, d=2.0, b=(-.5, 1, .25)); N('kilitkolu', .05, .7, 1.05, d=1.6, b=(-.2, 1, .3)); N('far', 4.5, .9, .84, d=1.8, b=(1, .5, .2)); N('kapi', 3.5, 1.3, 1.6, d=2.6, b=(.2, 1, .1)); N('ayna', 4.1, 1.5, 2.4, d=1.5, b=(-1, .2, 0)); N('depo', 1.35, 1.2, .7, d=2.0, b=(0, 1, .2)); N('fren', -.6, .7, .6, d=1.6, b=(-.5, 1, .3)); y.meta['boy'] = 6; return y
# ---------------- DORSE ----------------
def dorse(y):
    X0, X1 = -12.0, 1.60; W = 1.275; zt = 1.20; top = 4.0; BEY = 0xe9ebec; GK = 0x50565c
    for s in (-1, 1): y.kutu(X0 + .1, 1.3, s * .48 - .07, s * .48 + .07, .78 if True else 0, 1.06, GK, pah=.01)  # boyuna kirişler
    [y.kutu(x - .04, x + .04, -W + .05, W - .05, 1.0, 1.08, GK, pah=0) for x in np.arange(X0 + .3, 1.5, .62)]; y.kutu(-1.2, 1.55, -.9, .9, 1.06, 1.16, GK, pah=.01); y.torna(0, 0, 1.08, [(.045, 0), (.056, .0), (.056, -.02), (.0365, -.03), (.0365, -.06), (.045, -.07), (.045, -.085), (0, -.085)], 'z', 0x8d9294, 'celik', 24)  # kral pimi (50 mm)
    y.kutu(X0, X1, -W, W, 1.08, zt, 0x7a7f83, pah=.01); y.kutu(X0 + .06, X1 - .06, -W + .04, W - .04, zt - .004, zt + .002, 0x5a4634, 'ahsap2', pah=0); [y.kutu(X0 + .06, X1 - .06, q - .004, q + .004, zt, zt + .0035, 0x3a2c20, 'ahsap2', pah=0) for q in np.arange(-1.1, 1.2, .2)]
    # ön duvar + çatı + köşe direkleri
    y.kutu(X1 - .06, X1, -W, W, zt, top, BEY, pah=.015); [y.kutu(X1 - .065, X1 + .006, q - .02, q + .02, zt + .1, top - .1, 0xc9cdcf, pah=.004) for q in np.linspace(-1.0, 1.0, 7)]; y.kutu(X0, X1, -W, W, top - .06, top, BEY, pah=.02); y.kutu(X0 + .1, X1 - .1, -W + .06, W - .06, top - .09, top - .06, 0xd8dbdc, pah=0)
    for s in (-1, 1):
        for x in (X0 + .05, X1 - .08): y.kutu(x - .05, x + .05, s * W - (.08 if s > 0 else 0), s * W + (0 if s > 0 else .08), zt, top, 0xb9bfc2, pah=.01)
        for x in (-8.0, -4.6, -1.4): y.kutu(x - .05, x + .05, s * (W - .05) - .025, s * (W - .05) + .025, zt, top - .06, 0xb9bfc2, pah=.006); [y.kutu(a + .07, b - .07, s * (W - .05) - .012, s * (W - .05) + .012, z, z + .10, 0xa9865a, 'ahsap2', pah=0) for z in (1.75, 2.35, 2.95) for a, b in ((x, min(x + 3.3, X1 - .06)),)]
        # tente: dalgalı branda
        n = 46; V, NN, F = [], [], []
        for i in range(n + 1): x = X0 + .12 + (X1 - X0 - .24) * i / n; d = .006 + .012 * (math.sin(i * 1.9) * .5 + .5); V += [(x, s * (W + .004 + d), 1.10), (x, s * (W + .004 + d * .4), top - .07)]; NN += [(.25 * math.cos(i * 1.9), s, 0)] * 2
        for i in range(n): a = 2 * i; f = np.cross(np.array(V[a + 2]) - V[a], np.array(V[a + 1]) - V[a]); F += [(a, a + 2, a + 3), (a, a + 3, a + 1)] if f[1] * s > 0 else [(a, a + 3, a + 2), (a, a + 1, a + 3)]
        y.sinif = 0; y.ekle('bez', V, NN, [(0, 0)] * len(V), F, C(0xe6e8e9)); y.ekle('bez', [(a, b - s * .006, c) for a, b, c in V], [(-a, -b, -c) for a, b, c in NN], [(0, 0)] * len(V), [(a, c, b) for a, b, c in F], C(0xc9ccce)); y.sinif = None
        y.kutu(X0 + .1, X1 - .1, s * (W + .02) - .006, s * (W + .02) + .006, 1.62, 1.86, BOYA, 'bez', pah=0); y.yazi('YÜK TAŞIMA', -5.2, s * (W + .035), 2.9, 4.4, .80, 0 if s < 0 else pi, 'bordo')
        for x in np.arange(X0 + .5, X1 - .2, .62): y.kutu(x - .025, x + .025, s * (W + .022) - .005, s * (W + .022) + .005, 1.02, 1.62, 0x3a3f43, 'bez', pah=0); y.kutu(x - .035, x + .035, s * (W + .03) - .012, s * (W + .03) + .012, 1.14, 1.24, GRI, 'celik', pah=.003)
        # yan koruma, yan işaret lambaları, çamurluk
        [y.kutu(-5.6, -3.0, s * (W - .04) - .015, s * (W - .04) + .015, z, z + .10, 0xc4c9cb, pah=.006) for z in (.45, .78)]; [y.kutu(x - .03, x + .03, s * (W - .06) - .02, s * (W - .06) + .02, .45, 1.08, GK, pah=0) for x in (-5.4, -3.2)]
        y.kutu(-9.80, -5.80, s * 1.02 - .22, s * 1.02 + .22, 1.02, 1.045, SIY, 'plastik', pah=.006); y.kutu(-9.84, -9.80, s * 1.02 - .22, s * 1.02 + .22, .35, 1.03, SIY, 'kaucuk', pah=0)
        # ayaklar (takoz): sabit dış boru + inen iç boru
        y.kutu(-2.52, -2.36, s * .78 - .07, s * .78 + .07, .55, 1.08, GK, pah=.01); y.grup('ayak_' + ('sol' if s > 0 else 'sag'), (-2.44, s * .78, .55), dict(tip='ayak', eksen='z', yol=.42)); y.kutu(-2.50, -2.38, s * .78 - .055, s * .78 + .055, .06, .95, 0x6d7274, 'celik', pah=.006); y.kutu(-2.60, -2.28, s * .78 - .13, s * .78 + .13, .0, .05, GK, pah=.01); y.ana()
    y.kutu(-2.47, -2.41, -.78, .78, .74, .82, GK, pah=.006); y.grup('krank', (-2.44, 1.0, .80), dict(tip='don', eksen='y', oran=0)); y.boru([(-2.44, .85, .80), (-2.44, 1.12, .80), (-2.44, 1.12, .55), (-2.44, 1.22, .55)], .014, 0xe0b010, 'boya', 8); y.ana()
    for x in (-6.45, -7.76, -9.07): y.sil(x, 0, .535, .065, 1.9, 'y', GK, 'boya', 18, ort=True); [(y.sil(x + .0, s * .60, .62, .15, .24, 'z', 0x17181a, 'kaucuk', 24), y.sil(x + .18, s * .42, .55, .085, .16, 'x', GK, 'boya', 20), y.boru([(x + .5, s * .60, .78), (x, s * .60, .55)], .035, GK, 'celik', 8)) for s in (-1, 1)]
    for k in range(2): y.sil(-4.9 + k * .7, -.0, .70, .14, .60, 'x', GK, 'boya', 22)  # hava tankları
    y.kutu(-3.2, -2.65, -1.15, -.62, .50, .98, 0x24282c, 'plastik', pah=.03); y.yazi('TAKOZ', -2.92, -1.155, .78, .3, .1, stil='koyu'); [y.torna(-5.0 if False else -4.3, 0, .72, [(.0, 0)], 'z') for _ in ()]
    # ön bağlantı paneli: kırmızı/sarı hava kaplini + 15 pin soket
    y.kutu(X1 + .002, X1 + .03, -.34, .34, 1.34, 1.56, GK, pah=.006)
    for ad, q, c in (('kap_kirmizi', .20, 0xc01a14), ('kap_sari', 0, 0xf0b010), ('kap_kablo', -.20, 0x1a1c1e)): y.grup(ad, (X1 + .05, q, 1.45), dict(tip='parca')); y.sil(X1 + .03, q, 1.45, .034, .045, 'x', c, 'plastik', 18); y.sil(X1 + .075, q, 1.45, .022, .012, 'x', GRI, 'celik', 16); y.ana()
    y.kutu(X1 + .002, X1 + .035, .46, .62, 1.38, 1.52, GK, pah=.006); y.sil(X1 + .03, .50, 1.45, .018, .03, 'x', 0xc01a14, 'plastik', 14); y.grup('frendugme', (X1 + .06, .50, 1.45), dict(tip='git', eksen='x', yol=.03)); y.sil(X1 + .045, .50, 1.45, .024, .018, 'x', 0xc01a14, 'plastik', 14); y.ana(); y.sil(X1 + .035, .58, 1.45, .022, .02, 'x', 0x1a1c1e, 'plastik', 14)  # dorse park/manevra düğmeleri
    # arka kapılar
    y.kutu(X0 - .02, X0 + .02, -W, W, 1.02, 1.10, GK, pah=.006)
    for s, ad in ((1, 'sol'), (-1, 'sag')):
        y.grup('akapi_' + ad, (X0 - .01, s * W, 2.55), dict(tip='mentese', eksen='z', yon=s)); a, b = (min(s * .012, s * (W - .01)), max(s * .012, s * (W - .01))); y.kutu(X0 - .035, X0 + .01, a, b, zt - .06, top - .03, BEY, pah=.008); [y.kutu(X0 - .045, X0 - .034, a + .05, b - .05, z, z + .02, 0xc9cdcf, pah=0) for z in np.arange(1.5, 3.9, .42)]
        for q in (s * .30, s * .78): y.sil(X0 - .06, q, zt - .04, .0135, top - zt - .0, 'z', 0xb9bfc2, 'celik', 10); [y.kutu(X0 - .075, X0 - .035, q - .035, q + .035, z, z + .06, 0x8d9294, 'celik', pah=.004) for z in (1.3, 2.2, 3.1, 3.85)]; y.boru([(X0 - .065, q, 1.72), (X0 - .085, q + s * .10, 1.72), (X0 - .085, q + s * .34, 1.70)], .010, 0x8d9294, 'celik', 7)
        [y.kutu(X0 - .05, X0 + .0, s * W - .05, s * W + .05, z, z + .12, 0x8d9294, 'celik', pah=.006) for z in (1.35, 2.2, 3.0, 3.75)]; y.yazi('UZUN ARAÇ' if s > 0 else 'GERİ YANAŞIR', X0 - .047, s * .64, 2.52, .98, .18, -pi / 2, 'sari'); y.ana()
    # arka tampon, lambalar, plaka, lastik tampon
    y.kutu(X0 + .02, X0 + .14, -1.18, 1.18, .48, .62, GK, pah=.01); [y.kutu(X0 + .05, X0 + .12, s * .62 - .04, s * .62 + .04, .6, 1.02, GK, pah=0) for s in (-1, 1)]; [y.kutu(X0 - .07, X0 + .0, s * 1.05 - .09, s * 1.05 + .09, .92, 1.10, 0x15171a, 'kaucuk', pah=.02) for s in (-1, 1)]; [y.kutu(X0 - .012, X0 + .05, s * .84 - .30, s * .84 + .30, .68, .84, 0x1a1c1e, 'plastik', pah=.01) for s in (-1, 1)]; y.yazi('34 DRS 136', X0 - .01, 0, .76, .52, .11, -pi / 2, stil='levha')
    def lam(ad, L, renk): y.grup('isik_' + ad, (0, 0, 0), dict(tip='isik')); [y.kutu(*q, renk, 'isikli', pah=0) for q in L]; y.ana()
    lam('arka', [(X0 - .02, X0 - .01, s * .98 - .07, s * .98 + .07, .71, .81) for s in (-1, 1)] + [(X0 - .04, X0 - .01, s * 1.20 - .03, s * 1.20 + .03, 3.94, 3.97) for s in (-1, 1)], 0xc01010); lam('fren', [(X0 - .02, X0 - .01, s * .82 - .06, s * .82 + .06, .71, .81) for s in (-1, 1)], 0xff1408); lam('geri', [(X0 - .02, X0 - .01, s * .70 - .04, s * .70 + .04, .71, .81) for s in (-1, 1)], 0xffffff); lam('sol_arka', [(X0 - .02, X0 - .01, .58, .64, .71, .81)], 0xff8a10); lam('sag_arka', [(X0 - .02, X0 - .01, -.64, -.58, .71, .81)], 0xff8a10); lam('yan', [(x - .05, x + .05, s * (W + .032) - .006, s * (W + .032) + .006, 1.01, 1.04) for s in (-1, 1) for x in (-10.8, -8.4, -5.9, -3.4, -.9, 1.1)], 0xff9a20); lam('on', [(X1, X1 + .02, s * 1.15 - .03, s * 1.15 + .03, 3.9, 3.94) for s in (-1, 1)], 0xffffff)
    y.meta['ek']['dorse'] = dict(akslar=[-6.45, -7.76, -9.07], orta=-7.76, iz=1.02, R=.535, on=X1, son=X0, zemin=zt, en=2.48, boy=13.5, tavan=top - .1, ayak=-2.44); y.kat(-5.2, 0, 13.6, 2.55, .9, 4.0); y.kat(-7.76, 0, 3.8, 2.4, 0, 1.2); N = y.nkt; N('genel', -5.2, 0, 2.2, d=14); N('pim', 0, 0, 1.05, d=1.8, b=(.7, 1, -.2)); N('kaplin', X1 + .05, 0, 1.45, d=1.6, b=(1, .4, .2)); N('ayak', -2.44, .9, .6, d=2.0, b=(.1, 1, .2)); N('fren', -6.3, .6, .6, d=1.8, b=(.4, 1, .2)); N('arkakapi', X0, 0, 2.2, d=4.5, b=(-1, .25, .1)); N('tente', -4, W, 1.4, d=2.6, b=(.1, 1, .15)); N('tekerlek', -7.76, 1.1, .55, d=2.6, b=(.1, 1, .15)); y.meta['boy'] = 13.6; return y
# ---------------- YÜKLEME RAMPASI (dış duvar y=0, araç -y'den geri yanaşır; zemin kotu iç hol = 0, araç çukuru -1.2) ----------------
def rampa(y, no=1):
    """Araç arkasını y=0'a dayar. Rampa kotu: dış zemin 0, hol döşemesi ile dorse tabanı arası 1,2 m -> iç platform yükseltilir."""
    w = 1.55; h = 2.75; zt = 1.20
    y.kutu(-2.6, 2.6, .0, .35, 0, zt, 0xa4a7a5, 'betonp', pah=.02); y.kutu(-2.6, 2.6, -.02, .0, zt - .12, zt, SARI, 'ikaz', pah=0)
    # körük (yastıklı conta): iki yan + üst
    for s in (-1, 1): y.kutu(s * (w + .18) - .20, s * (w + .18) + .20, -.62, .0, zt - .05, zt + h + .55, 0x1b1d1f, 'kaucuk', pah=.06); y.kutu(s * (w + .02) - .05, s * (w + .02) + .05, -.66, -.60, zt + .2, zt + h, 0xf0b010, 'boya', pah=.01)
    y.kutu(-w - .38, w + .38, -.62, .0, zt + h, zt + h + .60, 0x1b1d1f, 'kaucuk', pah=.06); y.lev([(-w, zt + h - .35), (w, zt + h - .35), (w, zt + h + .1), (-w, zt + h + .1)], -.60, -.57, 0x26292c, 'kaucuk', pah=0)
    # lastik tamponlar
    for s in (-1, 1): y.kutu(s * 1.20 - .13, s * 1.20 + .13, -.16, .0, .72, 1.18, 0x15171a, 'kaucuk', pah=.03); [y.civata(s * 1.20, -.162, z, .02, 'y', -1) for z in (.80, 1.10)]
    # seviye ayarlayıcı (hidrolik platform + dudak)
    y.grup('seviye', (0, .35, zt), dict(tip='mentese', eksen='x', yon=1)); y.kutu(-1.05, 1.05, .36, 2.75, zt - .03, zt + .002, 0x7d8286, 'celik', pah=.004); [y.kutu(a - .012, a + .012, .4, 2.7, zt + .002, zt + .005, 0x6d7276, 'celik', pah=0) for a in np.arange(-.95, 1.0, .19)]; y.ana(); y.grup('dudak', (0, .36, zt), dict(tip='mentese', eksen='x', yon=1)); y.kutu(-1.0, 1.0, -.05, .36, zt - .02, zt + .004, 0x8d9296, 'celik', pah=.004); y.ana(); [y.kutu(s * 1.09 - .03, s * 1.09 + .03, .36, 2.75, zt - .03, zt + .01, SARI, pah=0) for s in (-1, 1)]
    # trafik ışığı dışarıda, kumanda içeride
    y.kutu(2.20, 2.46, -.18, .0, 2.35, 2.95, 0x24282c, 'plastik', pah=.02); y.grup('isik_kirmizi', (0, 0, 0), dict(tip='isik')); y.sil(2.33, -.20, 2.79, .085, .02, 'y', 0xff1a10, 'isikli', 24, pah=0); y.ana(); y.grup('isik_yesil', (0, 0, 0), dict(tip='isik')); y.sil(2.33, -.20, 2.51, .085, .02, 'y', 0x20e050, 'isikli', 24, pah=0); y.ana(); [y.torna(2.33, -.18, z, [(.09, 0), (.105, 0), (.105, -.10), (.09, -.10)], 'y', 0x15171a, 'plastik', 24) for z in (2.79, 2.51)]
    y.yazi(str(no), 0, -.66 + .02, zt + h + .30, .55, .48, stil='no'); y.yazi('KIRMIZIDA HAREKET ETME', 2.33, -.03, 2.12, 1.0, .22, stil='kirmizi')
    y.boru([(-2.2, .0, 3.6), (-2.2, -1.1, 3.75)], .03, GRK, 'boya', 8); y.sil(-2.2, -1.15, 3.66, .10, .12, 'z', 0x2b2f33, 'boya', 18); y.grup('isik_rampa', (0, 0, 0), dict(tip='isik')); y.sil(-2.2, -1.15, 3.655, .085, .008, 'z', 0xfff2d4, 'isikli', 20, pah=0); y.ana()
    # takozlar (zincirli) + yer kılavuzu
    for s in (-1, 1): y.grup('takoz_' + ('sag' if s > 0 else 'sol'), (s * 1.9, -.35, 0), dict(tip='parca')); y.it((s * 1.9, -.35, 0)); y.lev([(-.20, 0), (.20, 0), (.20, .05), (.06, .22), (-.02, .22)], -.10, .10, SARI, 'kaucuk', pah=.01); y.cek(); y.ana()
    for s in (-1, 1): y.boru([(s * 1.62, -1.2, .16), (s * 1.50, -6.5, .16)], .085, SARI, 'boya', 12); [y.kutu(s * (1.62 - .12 * t) - .05, s * (1.62 - .12 * t) + .05, -1.2 - 5.3 * t - .08, -1.2 - 5.3 * t + .08, 0, .14, GRK, pah=0) for t in (.05, .5, .95)]
    # seksiyonel kapı (açılır grup)
    y.grup('kapi', (0, .30, zt), dict(tip='git', eksen='z', yol=2.6)); n = 5; [y.kutu(-w, w, .24, .30, zt + h * i / n + .006, zt + h * (i + 1) / n - .006, 0xd8dcde, pah=.008) for i in range(n)]; [y.kutu(a - .25, a + .25, .235, .24, zt + h * .62, zt + h * .76, 0x9fc4d4, 'krom', pah=0) for a in (-.75, .75)]; y.ana(); [y.kutu(s * (w + .06) - .05, s * (w + .06) + .05, .20, .36, zt, zt + h + .1, GRK, pah=.004) for s in (-1, 1)]
    y.kutu(2.0, 2.4, .36, .50, 2.2, 2.9, ACIK, pah=.01); [y.buton(2.09 + k * .075, .36, 2.5, c) if False else y.sil(2.08 + k * .08, .50, 2.55, .018, .015, 'y', c, 'plastik', 14) for k, c in enumerate((0x1f9a3c, 0xc01a14, 0xe8e8e4, 0x1a4fa8))]; y.yazi('RAMPA KUMANDA', 2.2, .502, 2.78, .36, .08, pi, 'koyu')
    y.meta['ek']['rampa'] = dict(kot=zt, w=w, h=h); N = y.nkt; N('genel', 0, -.4, 2.0, d=6, b=(.3, -1, .2)); N('koruk', -1.7, -.6, 2.6, d=2.6, b=(-.3, -1, .1)); N('seviye', 0, 1.2, 1.25, d=2.8, b=(.4, 1, .8)); N('tampon', 1.2, -.16, .95, d=1.5, b=(.3, -1, .1)); N('isik', 2.33, -.2, 2.65, d=1.6, b=(.1, -1, 0)); N('takoz', 1.9, -.35, .15, d=1.4, b=(.3, -1, .6)); N('kumanda', 2.2, .5, 2.55, d=1.2, b=(0, 1, .05)); y.meta['boy'] = 5.2; return y
def rampa2(y): return rampa(y, 2)
# ---------------- EL TRANSPALETİ, PALET, YÜK, KONİ ----------------
def transpalet(y):
    AK = 0xd9601a; y.grup('catal', (0, 0, 0), dict(tip='git', eksen='z', yol=.12))
    for s in (-1, 1): y.kutu(-1.15, .02, s * .19 - .075, s * .19 + .075, .060, .085, AK, pah=.006); y.kutu(-1.10, .0, s * .19 - .078, s * .19 - .066, .030, .062, AK, pah=0); y.kutu(-1.10, .0, s * .19 + .066, s * .19 + .078, .030, .062, AK, pah=0); y.lev([(-1.15, .060), (-1.05, .035), (-1.05, .085), (-1.15, .075)], s * .19 - .07, s * .19 + .07, AK, pah=.003); [y.sil(-.98 + q, s * .19, .040, .037, .11, 'y', 0xd8d4c0, 'plastik', 20, ort=True) for q in (0,)]
    y.kutu(-.02, .06, -.27, .27, .05, .36, AK, pah=.012); y.lev([(.06, .06), (.16, .06), (.10, .36), (.06, .36)], -.10, .10, AK, pah=.008); y.yazi('2500 kg', .022, 0, .24, .26, .07, -pi / 2, 'levha') if False else None; y.ana()
    y.sil(.20, 0, .18, .035, .22, 'z', 'krom', 'krom', 18); y.sil(.20, 0, .10, .055, .10, 'z', KOYU, 'celik', 20); y.grup('kol', (.22, 0, .30), dict(tip='mentese', eksen='y', yon=1)); [y.sil(.22, s * .05, .10, .10, .05, 'y', KOYU, 'kaucuk', 28, ort=True) for s in (-1, 1)]; y.sil(.22, 0, .10, .022, .16, 'y', GRI, 'celik', 14, ort=True); y.kutu(.17, .27, -.05, .05, .24, .38, AK, pah=.01); y.boru([(.22, 0, .36), (.22, 0, 1.08)], .018, AK, 'boya', 10); y.boru([(.22, 0, 1.05), (.22, -.13, 1.12), (.22, -.15, 1.22), (.22, 0, 1.25), (.22, .15, 1.22), (.22, .13, 1.12), (.22, 0, 1.05)], .016, KOYU, 'kaucuk', 9); y.boru([(.20, .0, 1.08), (.17, .0, 1.16)], .007, KIRMIZI, 'plastik', 7); y.ana(); y.meta['boy'] = 1.6; y.nkt('genel', -.4, 0, .4, d=2.4); return y
def palet_(y): y.palet(0, 0); y.meta['boy'] = 1.2; y.nkt('genel', 0, 0, .1, d=2); return y
def yuk(y, tip=0):  # 80x120 palet üstü yük: 0 koli, 1 bobin, 2 çuval, 3 streçli koli
    y.palet(0, 0)
    if tip in (0, 3):
        for k in range(4):
            for i in range(3):
                for j in range(2): a = -.6 + i * .4; b = -.4 + j * .4; y.kutu(a + .004, a + .396, b + .004, b + .396, .145 + k * .30 + .002, .145 + (k + 1) * .30 - .002, (0xc09868, 0xb98f5e)[(i + j + k) % 2], 'bez', pah=.006); y.kutu(a + .003, a + .397, b + .18, b + .22, .145 + (k + 1) * .30 - .003, .145 + (k + 1) * .30 - .0005, 0xd8c8a0, 'plastik', pah=0)
        y.yazi('AMBALAJ|KIRILIR', -.2, -.403, .9, .30, .18, stil='levha')
        if tip == 3: y.kutu(-.612, .612, -.412, .412, .06, 1.36, 0xdfe9ee, 'cam', pah=.03)
    elif tip == 1: [y.torna(a, 0, .145, [(.045, 0), (.28, 0), (.285, .01), (.285, .99), (.28, 1.0), (.045, 1.0)], 'z', (0xd89a30, 0xdfe6e8)[i], 'film_r', 36) for i, a in enumerate((-.30, .30))]; [y.sil(a, 0, .145, .046, 1.001, 'z', 0xa8783c, 'bez', 18) for a in (-.30, .30)]
    elif tip == 2:
        for k in range(6): [y.kutu(-.58 + i * .39, -.58 + i * .39 + .37, -.39, .39, .15 + k * .15, .15 + (k + 1) * .15 - .01, 0xe6e8e4, 'bez', pah=.05) for i in range(3)]
    y.meta['boy'] = 1.2; y.nkt('genel', 0, 0, .7, d=2.6); return y
def yuk0(y): return yuk(y, 0)
def yuk1(y): return yuk(y, 1)
def yuk2(y): return yuk(y, 2)
def yuk3(y): return yuk(y, 3)
def koni(y): y.kutu(-.17, .17, -.17, .17, 0, .025, 0x17181a, 'kaucuk', pah=.006); y.torna(0, 0, .025, [(.125, 0), (.118, .03), (.028, .48), (.0, .485)], 'z', 0xe85a10, 'plastik', 26); [y.torna(0, 0, .025, [(a, z0), (b, z1)], 'z', 0xf2f2ee, 'plastik', 26) for a, z0, b, z1 in ((.0955, .155, .0775, .245), (.0665, .30, .0525, .37))]; y.meta['boy'] = .5; y.nkt('genel', 0, 0, .2, d=1); return y
def kulube(y):  # güvenlik kulübesi + kollu bariyer
    y.kutu(-1.4, 1.4, -1.1, 1.1, 0, .12, 0x8d9294, 'betonp', pah=.01); [y.kutu(*q, .12, 2.55, 0xe9ebe9, 'panel', pah=0) for q in ((-1.4, -1.3, -1.1, 1.1), (1.3, 1.4, -1.1, 1.1), (-1.4, 1.4, 1.0, 1.1))]; y.kutu(-1.4, 1.4, -1.1, -1.0, .12, 1.0, 0xe9ebe9, 'panel', pah=0); [y.kutu(a - .04, a + .04, -1.1, -1.02, 1.0, 2.4, ANT, pah=0) for a in (-1.36, -.45, .45, 1.36)]; y.yuzey((-1.36, -1.06, 1.0), (2.72, 0, 0), (0, 0, 1.4), 0x7f9fae, 'cam3', cift=True); y.kutu(-1.6, 1.6, -1.35, 1.3, 2.5, 2.66, BOYA, pah=.02); y.yazi('GÜVENLİK', 0, -1.36, 2.58, 1.3, .14, stil='koyu'); y.kutu(-1.2, 1.2, -.95, -.45, .95, 1.0, 0xb58d5a, 'ahsap2', pah=.01); y.kat(0, 0, 2.8, 2.2, 0, 2.7)
    y.kutu(1.9, 2.25, -.18, .18, 0, 1.05, 0xf0b010, pah=.03); y.grup('kol', (2.07, 0, .95), dict(tip='mentese', eksen='y', yon=-1)); [y.kutu(2.07 + k * .9, 2.07 + (k + 1) * .9, -.03, .03, .90, 1.0, (0xd81818, 0xf4f4f2)[k % 2], pah=0) for k in range(6)]; y.ana(); y.kat(2.07, 0, .4, .4, 0, 1.1); y.meta['boy'] = 7; y.nkt('genel', 0, 0, 1.3, d=6); return y
def projektor(y): y.sil(0, 0, 0, .10, 9.5, 'z', 0x8d9497, 'boya', 12, r2=.07); y.kutu(-.9, .9, -.06, .06, 9.35, 9.5, 0x6d757a, pah=.01); [y.kutu(a - .22, a + .22, -.14, .10, 9.05, 9.40, 0x2b2f33, pah=.02) for a in (-.6, .6)]; y.grup('isik_proj', (0, 0, 0), dict(tip='isik')); [y.kutu(a - .19, a + .19, -.145, -.138, 9.09, 9.36, 0xfff6e0, 'isikli', pah=0) for a in (-.6, .6)]; y.ana(); y.nkt('genel', 0, 0, 8, d=6); return y

def oto(y, tip=0):  # markasız yerel araç: 0 hatchback, 1 sedan, 2 panelvan, 3 kamyonet. Burun +x
    R = (0xe8eaeb, 0x24405f, 0xd9dcdd, 0x6b1f24)[tip]; L = (4.1, 4.6, 5.3, 5.2)[tip]; w = (.88, .90, .98, .93)[tip]; a, b = -L / 2, L / 2; CM = 0x1a242b
    if tip in (0, 1): AL = [(a, .30), (a, .62), (a + .06, .88), (a + .30, .96), (b - 1.05, .93), (b - .25, .76), (b, .60), (b, .30)]; US = [(a + (.10 if tip == 0 else .75), .94), (a + (.62 if tip == 0 else 1.30), 1.42), (b - 2.25, 1.47), (b - 1.75, 1.40), (b - 1.05, .92)]
    elif tip == 2: AL = [(a, .32), (a, 1.0), (b - .95, 1.0), (b - .25, .92), (b, .70), (b, .32)]; US = [(a, .98), (a + .04, 2.20), (a + .2, 2.30), (b - 2.1, 2.30), (b - 1.6, 2.1), (b - .9, .98)]
    else: AL = [(a, .48), (a, .95), (b - 1.2, .98), (b - .2, .92), (b, .78), (b, .42)]; US = [(-.5, .95), (-.42, 1.62), (.2, 1.74), (.72, 1.68), (b - 1.25, .96)]
    y.lev(AL, -w, w, R, 'boyap', pah=.05); y.lev(US, -w + .10, w - .10, R, 'boyap', pah=.05); cx = sum(p[0] for p in US) / len(US); cz = .98 if tip != 2 else 1.05
    ic = lambda k: [(cx + (p[0] - cx) * k, max(cz + .02, cz + (p[1] - cz) * (k - .06))) for p in US]
    if tip != 2: [y.lev(ic(.90), s * (w - .10) - .012, s * (w - .10) + .012, CM, 'krom', pah=0) for s in (-1, 1)]; [y.kutu(x - .035, x + .035, s * (w - .09) - .012, s * (w - .09) + .012, cz, max(p[1] for p in US) - .08, R, 'boyap', pah=0) for s in (-1, 1) for x in ((cx + .05,) if tip != 3 else ())]
    else: [y.lev([(b - 2.0, 1.15), (b - 1.95, 2.0), (b - 1.62, 2.0), (b - 1.12, 1.15)], s * (w - .10) - .012, s * (w - .10) + .012, CM, 'krom', pah=0) for s in (-1, 1)]
    def cam(p, q, n=.02): d = np.array((q[0] - p[0], q[1] - p[1])); k = np.array((d[1], -d[0])) / np.linalg.norm(d) * (1 if d[1] > 0 else -1); y.yuzey((p[0] + k[0] * n * np.sign(k[0] or 1) * (1 if p[0] > cx else 1), -w + .2, p[1] + .03), (0, 2 * w - .4, 0), (d[0] * .94, 0, d[1] * .94), CM, 'krom', cift=True)
    O = US[-1], US[-2]; y.it((.03, 0, .01)); cam(O[0], O[1]); y.cek(); y.it((-.03, 0, .01)); (tip != 2) and cam(US[0], US[1]); y.cek()
    for s in (-1, 1): y.kutu(b - .12, b + .01, s * (w - .22) - .15, s * (w - .22) + .15, .58, .70, 0xe8f0f4, 'krom', pah=.02); y.kutu(a - .01, a + .10, s * (w - .20) - .13, s * (w - .20) + .13, .66, .80, 0x8a1010, 'plastik', pah=.02); y.kutu(b - 1.35, b - 1.2, s * (w + .08) - .09, s * (w + .08) + .09, .98, 1.12, R, 'boyap', pah=.03)
    y.kutu(b - .06, b + .03, -w + .1, w - .1, .30, .50, 0x1c1f22, 'plastik', pah=.03); y.kutu(a - .03, a + .06, -w + .1, w - .1, .32, .52, 0x1c1f22, 'plastik', pah=.03); tr = .32 if tip < 2 else .36
    if tip == 3: y.kutu(a + .06, -.55, -w + .08, w - .08, .955, .965, 0x24282b, 'plastik', pah=0); [y.kutu(a, -.5, s * (w - .04) - .04, s * (w - .04) + .04, .95, 1.22, R, 'boyap', pah=.02) for s in (-1, 1)]; y.kutu(a, a + .07, -w, w, .95, 1.22, R, 'boyap', pah=.02)
    for x in (a + .82, b - .86):
        for s in (-1, 1): y.torna(x, s * (w - .09), tr, [(tr * .62, -.10), (tr * .95, -.11), (tr, -.07), (tr, .07), (tr * .95, .11), (tr * .62, .10)], 'y', 0x17181a, 'kaucuk', 22); y.torna(x, s * (w - .09), tr, [(0, .085), (tr * .2, .09), (tr * .6, .07), (tr * .64, .10)] if s > 0 else [(tr * .64, -.10), (tr * .6, -.07), (tr * .2, -.09), (0, -.085)], 'y', 0xaeb4b8, 'krom', 18); y.sil(x, s * (w - .02), tr, tr * 1.14, .03, 'y', 0x0d0e0f, 'plastik', 20, ort=True, pah=0) if False else None
    y.kat(0, 0, L, 2 * w, 0, 1.5); y.meta['boy'] = L; y.nkt('genel', 0, 0, .8, d=6); return y
def oto0(y): return oto(y, 0)
def oto1(y): return oto(y, 1)
def oto2(y): return oto(y, 2)
def oto3(y): return oto(y, 3)
