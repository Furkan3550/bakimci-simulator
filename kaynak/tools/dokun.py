# El nereye değecek: kumanda noktaları için gerçek yüzey, kürsüdeki başlat / durdur / acil stop düğmeleri için renkten bulunan yer (json 'dok')
import json, struct, sys, math, subprocess, numpy as np, bpy
from mathutils import Vector as V
import led, bakis
K = led.K
SIRA = json.loads(subprocess.run(['node', '/home/claude/bs2/tools/sira.mjs'], capture_output=True, text=True).stdout.splitlines()[0])
def noktalar(f):  # opak köşeler: konum, renk (0-255)
    b = open(f, 'rb').read(); jl = struct.unpack_from('<I', b, 12)[0]; J = json.loads(b[20:20 + jl]); B = b[20 + jl + 8:]; P, C = [], []
    def ham(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; n = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[a['type']]; t = np.dtype(led.CT[a['componentType']]); st = v.get('byteStride') or n * t.itemsize; o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
        return np.lib.stride_tricks.as_strided(np.frombuffer(B, np.uint8, offset=o), (a['count'], n * t.itemsize), (st, 1)).copy().view(t).reshape(a['count'], n)
    for nd in J['nodes']:
        if 'mesh' not in nd: continue
        s = np.array(nd.get('scale', [1, 1, 1]), np.float32); o = np.array(nd.get('translation', [0, 0, 0]), np.float32)
        for p in J['meshes'][nd['mesh']]['primitives']:
            A = p['attributes']
            if '_RME' not in A or J['materials'][p['material']]['name'] != 'o': continue
            P.append(ham(A['POSITION'])[:, :3].astype(np.float32) / 32767 * s + o); C.append(ham(A['COLOR_0'])[:, :3].astype(int))
    return np.concatenate(P), np.concatenate(C)
def kume(P, r=.03):
    L = []
    for p in P:
        for q in L:
            if np.linalg.norm(q[0] - p) < r: q[1].append(p); q[0] = np.mean(q[1], 0); break
        else: L.append([p.copy(), [p]])
    return [(np.array(q[1]).min(0) * .5 + np.array(q[1]).max(0) * .5, np.linalg.norm(np.array(q[1]).max(0) - np.array(q[1]).min(0)), len(q[1])) for q in L]
def yuzey(A, p, b, uz=.5, tol=.30):
    b = b / np.linalg.norm(b); s1 = np.cross(b, [0, 1, 0]); n = np.linalg.norm(s1); s1 = s1 / n if n > 1e-6 else np.array([1., 0, 0]); s2 = np.cross(s1, b)
    for yc in [.0, .03, .06, .09, .12, .16, .20, .25, .30]:
        for a in ([0] if not yc else np.arange(0, 6.28, .785)):
            o = p + (s1 * np.cos(a) + s2 * np.sin(a)) * yc + b * uz; q = A.ray_cast(V(o), V(-b), uz + tol)
            if q[0] is not None and q[3] > .12:
                n = np.array(q[1]); n = -n if n @ b < 0 else n; return [*np.round(np.array(q[0]), 4).tolist(), *np.round(n, 3).tolist()]
def yaz(ad):
    f = K + ad + '.json'; J = json.load(open(f)); A = bakis.agac(ad); N = J['nkt']; D = {}; eksik = []
    for k in dict.fromkeys(SIRA.get(ad, []) + ['hmi', 'kursu', 'panel', 'pano', 'acil']):
        if k not in N or (ad == 'pano' and k in ('sigorta', 'kontaktor', 'termik', 'klemens', 'bara', 'kompanzasyon', 'kondansator')): continue  # pano içi: kapak açılınca noktanın kendisine dokunulur
        r = yuzey(A, np.array(N[k]['p'], float), np.array(N[k]['b'], float))
        if r: D[k] = r
        else: eksik.append(k)
    an = N.get('hmi') or N.get('kursu') or N.get('panel')
    if an:
        P, C = noktalar(K + ad + '.glb'); w = np.linalg.norm(P - np.array(an['p']), axis=1) < 1.5; P, C = P[w], C[w]; r, g, b = C[:, 0], C[:, 1], C[:, 2]; kir = kume(P[(r > 120) & (g < 70) & (b < 70)][:4000], .035); yes = [q for q in kume(P[(g > 95) & (r < 95) & (g > b * 1.35) & (g > r * 1.5)][:4000]) if q[1] < .06 and q[2] >= 6]; sar = P[(r > 170) & (g > 120) & (b < 90)]
        bb = np.array(an['b'], float)
        ac = [q for q in kir if q[1] < .09 and len(sar) and np.linalg.norm(sar - q[0], axis=1).min() < .07]; ac.sort(key=lambda q: np.linalg.norm(q[0] - np.array(an['p'])))
        yes.sort(key=lambda q: np.linalg.norm(q[0] - np.array(an['p'])))
        def dug(ad2, c):
            r2 = yuzey(A, c, bb + np.array([0, .25, 0]), .35, .06)
            if r2 and np.linalg.norm(np.array(r2[:3]) - c) < .07: D[ad2] = r2
        if ac: dug('acil', ac[0][0])
        if yes:
            dug('basla', yes[0][0]); du = [q for q in kir if q[1] < .06 and q[2] >= 6 and np.linalg.norm(q[0] - yes[0][0]) < .14 and (not ac or np.linalg.norm(q[0] - ac[0][0]) > .05)]
            if du: dug('dur', min(du, key=lambda q: np.linalg.norm(q[0] - yes[0][0]))[0])
    J['dok'] = D; json.dump(J, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print(ad.ljust(12), 'var', list(D), 'yok', eksik, 'düğme', [k for k in ('basla', 'dur', 'acil') if k in D], flush=True)
if __name__ == '__main__': [yaz(a) for a in (sys.argv[1:] or SIRA)]
