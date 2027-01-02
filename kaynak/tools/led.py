# Sensör lambaları: her algılayıcı noktasına bakış ışını atılır, değdiği yüzeye küçük lamba yeri yazılır (json 'led')
import json, struct, sys, numpy as np
K = '/home/claude/bs2/public/veri/makine/'
TIP = dict(kenar='kenar', fotosel='isaret', register='isaret', kamera='cakar', lel='gaz', voc='gaz', tarayici='alan', dedektor='metal', alev='alev', kalinlik='sabit', viskozite='doz')
CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
def ucgenler(f):
    b = open(f, 'rb').read(); jl = struct.unpack_from('<I', b, 12)[0]; J = json.loads(b[20:20 + jl]); B = b[20 + jl + 8:]; T = []
    def acc(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; n = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[a['type']]; t = np.dtype(CT[a['componentType']]); st = v.get('byteStride') or n * t.itemsize; o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
        r = np.lib.stride_tricks.as_strided(np.frombuffer(B, np.uint8, offset=o)[:a['count'] * st - st + n * t.itemsize], (a['count'], n * t.itemsize), (st, 1)).copy(); r = r.view(t).reshape(a['count'], n)
        return r.astype(np.float32) / {np.int16: 32767., np.int8: 127., np.uint8: 255., np.uint16: 65535.}[t.type] if a.get('normalized') else r
    for nd in J['nodes']:
        if 'mesh' not in nd: continue
        s = np.array(nd.get('scale', [1, 1, 1]), np.float32); o = np.array(nd.get('translation', [0, 0, 0]), np.float32)
        for p in J['meshes'][nd['mesh']]['primitives']:
            m = J['materials'][p['material']]['name']
            if m in ('c', 'k'): continue  # cam ve tel örgüden geçer
            P = acc(p['attributes']['POSITION'])[:, :3] * s + o; I = acc(p['indices']).reshape(-1).astype(np.int64); T.append(P[I].reshape(-1, 3, 3))
    return np.concatenate(T)
def isin(T, o, d):
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; e1, e2 = b - a, c - a; h = np.cross(d, e2); q = np.einsum('ij,ij->i', e1, h); ok = np.abs(q) > 1e-12; f = np.where(ok, 1 / np.where(ok, q, 1), 0); s = o - a; u = f * np.einsum('ij,ij->i', s, h); w = np.cross(s, e1); v = f * (w @ d); t = f * np.einsum('ij,ij->i', e2, w); ok &= (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .004)
    if not ok.any(): return None
    i = np.where(ok)[0][np.argmin(t[ok])]; n = np.cross(e1[i], e2[i]); n /= np.linalg.norm(n) or 1; return float(t[i]), o + d * t[i], -n if n @ d > 0 else n
def renkten(f):  # fotosel() gövdesindeki sarı çıkış lambası: 0xffb020, ışımalı
    b = open(f, 'rb').read(); jl = struct.unpack_from('<I', b, 12)[0]; J = json.loads(b[20:20 + jl]); B = b[20 + jl + 8:]; C = []
    def ham(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; n = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[a['type']]; t = np.dtype(CT[a['componentType']]); st = v.get('byteStride') or n * t.itemsize; o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
        return np.lib.stride_tricks.as_strided(np.frombuffer(B, np.uint8, offset=o), (a['count'], n * t.itemsize), (st, 1)).copy().view(t).reshape(a['count'], n)
    for nd in J['nodes']:
        if 'mesh' not in nd: continue
        s = np.array(nd.get('scale', [1, 1, 1]), np.float32); o = np.array(nd.get('translation', [0, 0, 0]), np.float32)
        for p in J['meshes'][nd['mesh']]['primitives']:
            A = p['attributes']
            if '_RME' not in A or 'COLOR_0' not in A: continue
            c = ham(A['COLOR_0']).astype(int); r = ham(A['_RME']).astype(int); w = (r[:, 2] > 120) & (c[:, 0] > c[:, 1] * 1.25) & (c[:, 1] > c[:, 2] * 2.2) & (c[:, 0] > 60)
            if w.any(): C.append(ham(A['POSITION'])[w][:, :3].astype(np.float32) / 32767 * s + o)
    return np.concatenate(C) if C else np.zeros((0, 3))
def yaz(ad):
    f = K + ad + '.json'; J = json.load(open(f)); T = ucgenler(K + ad + '.glb'); L = []
    for k, q in J['nkt'].items():
        t = TIP.get(k.split('.')[-1])
        if not t: continue
        p, b, d = np.array(q['p']), np.array(q['b']), q['d']; b = b / np.linalg.norm(b); uz = min(.6, d * .55); s1 = np.cross(b, [0, 1, 0]); s1 /= np.linalg.norm(s1); s2 = np.cross(s1, b); r = None; ek = 0
        for yc in [0] + [.02 * i for i in range(1, 14)]:
            for a in ([0] if not yc else np.arange(0, 6.28, .52)):
                k1 = (s1 * np.cos(a) + s2 * np.sin(a)) * yc; q1 = isin(T, p + k1 + b * uz, -b)
                if q1 and abs(q1[0] - uz) < .11 and (r is None): r = q1; ek = yc; kx = k1
            if r: break
        if r is None: print(ad, k, 'bulunamadı'); continue
        p = p + kx
        kay = [0] if not (ad.startswith('tifdruk') and k in ('register', 'viskozite', 'lel')) else [2.4 * i for i in range(-9, 10)]
        for dx in kay:
            r2 = r if not dx else isin(T, p + b * uz + np.array([dx, 0, 0]), -b)
            if r2 is None or abs(r2[0] - r[0]) > .012 or r2[2] @ r[2] < .98: continue
            L.append([*np.round(r2[1] + r2[2] * .001, 4).tolist(), *np.round(r2[2], 3).tolist(), t])
        print(ad, k, t, 'kaydı', round(ek, 2), 'uzaklık', round(r[0] - uz, 3), 'normal', np.round(r[2], 2), 'adet', sum(1 for q in L if q[6] == t))
    if ad in ('pouch', 'wicket', 'strec'):  # gövdesinde hazır lamba var: rengiyle bulunur, çerçeve konmaz
        R = renkten(K + ad + '.glb'); p = np.array(J['nkt']['fotosel']['p']); R = R[np.linalg.norm(R - p, axis=1) < .25]; L = [[*np.round(R.mean(0), 4).tolist(), 0, 1, 0, 'yuk' if ad == 'strec' else 'isaret', 1]]; print(ad, 'gövde lambası', L)
    J['led'] = L; json.dump(J, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); return len(L)
if __name__ == '__main__': [yaz(a) for a in (sys.argv[1:] or 'agv aktarma ayirma blown bopp cpp dilme flekso gerikazanim granul katlama kazan laminasyons pouch strec tifdruk tifdruk6 wicket'.split())]
