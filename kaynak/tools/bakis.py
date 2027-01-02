# Parça bakışları: kamera ile parça arasında makinenin kendi gövdesi varsa yeni bakış yönü seçer (json nkt.b / d). Yalnız görünmeyenler değişir.
import json, sys, math, numpy as np, bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
import led
K = led.K; TOL = .15; SAHIP = []
def agac(ad):  # gövde + merdaneler (merdane oyunda ayrı çizilir, GLB'de yoktur)
    T = [led.ucgenler(K + ad + '.glb').astype(float)]; SAHIP.clear(); SAHIP.append((len(T[0]), None)); n = len(T[0])
    for q in json.load(open(K + ad + '.json')).get('merdane', []):
        x, y, z, R, B = q[:5]; dik = q[7] if len(q) > 7 else 0; e = np.array([0, 1., 0] if dik == 1 else [1., 0, 0] if dik == 2 else [0, 0, 1.]); u = np.array([1., 0, 0] if dik != 2 else [0, 0, 1.]); v = np.cross(e, u); c = np.array([x, y, z]); a = np.linspace(0, 2 * math.pi, 15)[:-1]; h = [c + (u * math.cos(t) + v * math.sin(t)) * R for t in a]; M = []
        for i in range(14): p0, p1 = h[i], h[(i + 1) % 14]; A0, A1, B0, B1 = p0 - e * B / 2, p1 - e * B / 2, p0 + e * B / 2, p1 + e * B / 2; M += [[A0, A1, B1], [A0, B1, B0], [c - e * B / 2, A1, A0], [c + e * B / 2, B0, B1]]
        T.append(np.array(M)); SAHIP.append((n + len(M), (c, e, R, B))); n += len(M)
    v = np.concatenate(T).reshape(-1, 3).tolist(); return BVHTree.FromPolygons(v, [(i, i + 1, i + 2) for i in range(0, len(v), 3)], epsilon=0)
def sahip(i): return next((m for s, m in SAHIP if i < s), None)
def merdanede(p, m): c, e, R, B = m; d = p - c; b = d @ e; return abs(b) < B / 2 + .15 and np.linalg.norm(d - e * b) < R + .07
def gorunur(A, p, b, d, r):  # p çevresindeki küçük dairenin kameradan görünen oranı
    c = p + b * d * 1.35; s1 = np.cross(b, [0, 1, 0]); n = np.linalg.norm(s1); s1 = s1 / n if n > 1e-6 else np.array([1., 0, 0]); s2 = np.cross(s1, b); top = 0; N = [(0, 0, 3)] + [(r * math.cos(a), r * math.sin(a), 1) for a in np.arange(0, 6.28, .785)] + [(r * .5 * math.cos(a), r * .5 * math.sin(a), 1.5) for a in np.arange(0, 6.28, 1.571)]; tw = sum(q[2] for q in N)
    for x, y, w in N:
        h = p + s1 * x + s2 * y; u = h - c; L = np.linalg.norm(u); q = A.ray_cast(V(c), V(u / L), L)
        if q[0] is None or q[3] > L - TOL: top += w
        elif (m := sahip(q[2])) and merdanede(p, m): top += w
    return top / tw
def icinde(A, c):  # kamera dolu bir gövdenin içinde mi: 6 yönde de çok yakın yüzey varsa içeridedir
    return sum(1 for y in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)) if A.ray_cast(V(c), V(y), .35)[0] is not None) >= 3
def yaz(ad, goster=False):
    f = K + ad + '.json'; J = json.load(open(f)); A = agac(ad); n = 0; kotu = []
    for k, q in J['nkt'].items():
        if k == 'genel' or (ad == 'pano' and k in ('sigorta', 'kontaktor', 'termik', 'klemens', 'bara', 'kompanzasyon', 'kondansator')): continue  # pano içi: kapak açılır
        p, b, d = np.array(q['p'], float), np.array(q['b'], float), q['d']; b /= np.linalg.norm(b); r = min(.16, d * .09); g0 = gorunur(A, p, b, d, r) * (0 if icinde(A, p + b * d * 1.35) else 1)
        if g0 >= .72: continue
        az0 = math.atan2(b[0], b[2]); el0 = math.asin(max(-1, min(1, b[1]))); en = (g0 - 0, b, d)
        for de in (0, .2, -.2, .4, -.35, .6, .8, 1.0):
            for da in (0, .25, -.25, .5, -.5, .75, -.75, 1.0, -1.0, 1.3, -1.3, 1.7, -1.7, 2.2, -2.2, 2.7, -2.7, 3.14):
                for kd in (1, .75, 1.3, .55):
                    e = el0 + de
                    if e < -.5 or e > 1.35: continue
                    a = az0 + da; b2 = np.array([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]); d2 = d * kd; c = p + b2 * d2 * 1.35
                    if c[1] < .25: continue
                    ceza = .10 * abs(da) + .16 * abs(de) + .30 * abs(math.log(kd)) + (.25 if abs(da) > 1.6 else 0)
                    if 1 - ceza <= en[0] + .03: continue
                    g = gorunur(A, p, b2, d2, r)
                    if g - ceza > en[0] + .03 and not icinde(A, c): en = (g - ceza, b2, d2, g)
        if len(en) > 3:
            n += 1; print(f'  {ad}.{k}: görünürlük {g0:.2f} -> {en[3]:.2f} uzaklık {d} -> {en[2]:.2f} yön {np.round(b, 2)} -> {np.round(en[1], 2)}'); q['b'] = np.round(en[1], 3).tolist(); q['d'] = round(en[2], 2)
        else: kotu.append((k, round(g0, 2)))
    if kotu: print('  ', ad, 'DÜZELMEYEN', kotu)
    json.dump(J, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); return n
if __name__ == '__main__':
    import glob, os
    ads = sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(K + '*.glb'))
    for a in ads:
        try: print(a, yaz(a), 'bakış değişti', flush=True)
        except Exception as e: print(a, 'HATA', e)
