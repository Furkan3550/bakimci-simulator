# Bakımcı Simülatör 2 — geometri katmanı (kur.py üstüne). Metre, Z yukarı; dışa aktarımda Y yukarı.
# Çıktı biçimi: opak her şey TEK malzeme 'o' (COLOR_0 = renk+AO, _RME = pürüz/metal/ışıma), 't' = yazı/ekran atlası, 'c' = cam, 'k' = tel/ızgara.
import sys, json, math, struct, os, re
sys.path.insert(0, '/home/claude/assets/work')
import numpy as np
import kur
from kur import Yapi4, filmyolu, rot, euler, hx, R as RENK, pi
KOK = '/home/claude/bs2/'
VERI = KOK + 'public/veri/'
C = lambda k: hx(RENK[k]) if isinstance(k, str) else hx(k)

# malzeme -> (pürüz, metal, ışıma 0..1)
RME = dict(boyap=(.24, .25, 0), boya=(.42, 0, 0), boya2=(.5, 0, 0), celik=(.36, .9, 0), krom=(.16, 1, 0), galvaniz=(.46, .55, 0), plastik=(.48, 0, 0), kaucuk=(.82, 0, 0),
           ahsap=(.8, 0, 0), ahsap2=(.58, 0, 0), cam2=(.08, .1, 0), isikli=(.35, 0, .55), isikli2=(.35, 0, .32), isikli3=(.35, 0, .38), lamba=(.4, 0, 1), murekkep=(.08, 0, 0),
           film_r=(.2, 0, 0), bakir=(.3, 1, 0), tavan=(.85, 0, 0), panel=(.55, 0, 0), betonp=(.85, 0, 0), mat=(.9, 0, 0), bant=(.62, 0, 0), bakla=(.42, .4, 0), cizgi=(.5, 0, 0), bez=(.95, 0, 0), deri=(.6, 0, 0), sivi=(.05, 0, 0), kor=(.6, 0, .8))
ATLAS = {'yazi', 'etiket', 'ekran', 'kadran'}
CAM = {'cam', 'cam3', 'fume'}
KES = {'tel', 'izgara', 'ikaz'}
ZEM = {'cizgi'}
YERM = {'yer'}  # dış dünya zemini: rme.r = tür/16

# ---------- yazı / ekran atlası: istenen her levha kayda geçer, görüntü sonra üretilir ----------
AT = KOK + 'tools/atlas.json'; ABOY = 2048
class Atlas:
    """İki geçişli: modelleme sırasında kayıt tutar (yer yoksa geçici yer verir), paketle() hepsini bir kerede yerleştirir."""
    def __init__(s):
        s.d = json.load(open(AT)) if os.path.exists(AT) else dict(raf=[], y=0, k={})
    def al(s, anahtar, w, h):  # piksel dikdörtgeni
        if anahtar in s.d['k']: return s.d['k'][anahtar]['r']
        w, h = int(w), int(h); q = None; gec = False
        for r in s.d['raf']:
            if r[1] >= h + 4 and r[1] <= h * 1.35 + 4 and r[2] + w + 4 <= ABOY: q = [r[2] + 2, r[0] + 2, w, h]; r[2] += w + 4; break
        else:
            if s.d['y'] + h + 4 > ABOY: q = [2, 2, w, h]; gec = True
            else: s.d['raf'].append([s.d['y'], h + 4, w + 4]); q = [2, s.d['y'] + 2, w, h]; s.d['y'] += h + 4
        s.d['k'][anahtar] = dict(r=q, **({'gec': 1} if gec else {})); json.dump(s.d, open(AT, 'w'), ensure_ascii=False, indent=0); return q
    def paketle(s):
        """Kayıtlı bütün levhaları 2048² içine sığdırır; gerekirse hepsini aynı oranda küçültür."""
        K = [(k, int(k.rsplit('|', 1)[1].split('x')[0]), int(k.rsplit('|', 1)[1].split('x')[1])) for k in s.d['k']]
        for o in np.arange(1, .3, -.02):
            L = sorted([(k, max(20, round(w * o)) if w > 60 else w, max(12, round(h * o)) if h > 40 else h) for k, w, h in K], key=lambda q: (-q[2], -q[1])); sky = [(0, 0, ABOY)]; R = {}; ok = True
            for k, w, h in L:
                W, H = w + 4, h + 4; best = None
                for i in range(len(sky)):
                    x = sky[i][0]
                    if x + W > ABOY: break
                    y, j, xx = 0, i, x
                    while xx < x + W: y = max(y, sky[j][1]); xx = sky[j][0] + sky[j][2]; j += 1
                    if y + H <= ABOY and (best is None or (y, x) < best[:2]): best = (y, x)
                if best is None: ok = False; break
                y, x = best; R[k] = [x + 2, y + 2, w, h]; ns = []
                for a, b_, c in sky:
                    if a + c <= x or a >= x + W: ns.append((a, b_, c)); continue
                    if a < x: ns.append((a, b_, x - a))
                    if a + c > x + W: ns.append((x + W, b_, a + c - x - W))
                ns.append((x, y + H, W)); ns.sort(); sky = []
                for q in ns:
                    if sky and sky[-1][1] == q[1]: sky[-1] = (sky[-1][0], q[1], sky[-1][2] + q[2])
                    else: sky.append(q)
            if ok: break
        s.d = dict(raf=[], y=ABOY, k={k: dict(r=r) for k, r in R.items()}); json.dump(s.d, open(AT, 'w'), ensure_ascii=False, indent=0); return len(R), round(float(o), 2)
ATL = Atlas()
def uvr(q): x, y, w, h = q; return ((x + .5) / ABOY, (y + h - .5) / ABOY, (x + w - .5) / ABOY, (y + .5) / ABOY)

SRT = {12: ('BASINÇLI HAVA', 'SOĞUK SU GİDİŞ', 'SOĞUK SU DÖNÜŞ', 'KIZGIN YAĞ GİDİŞ'), 13: ('KIZGIN YAĞ DÖNÜŞ', 'DOĞALGAZ', 'YANGIN SUYU', 'KABLO'), 23: ('P1', 'P2', 'YAĞ-SU AYIRICI', 'ATIK YAĞ'), 24: ('ANA GİRİŞ', 'BASKI HATTI', 'DİLME', 'LAMİNASYON'), 25: ('YARDIMCI TESİS', 'KOMPANZASYON', 'KURUTMA FANLARI', 'AYDINLATMA'), 26: ('ATÖLYE', 'UPS', 'YEDEK', 'YEDEK'), 27: ('M1', 'M2', 'M3', 'M4')}
DUZ = {14: 'K1', 15: 'P1', 16: 'P2', 17: 'K2', 18: 'İZİNSİZ|ŞALT|YAPMA', 22: 'KİLİTLE|ETİKETLE|DENE', 29: 'HAVA TANKI|500 L', 30: 'HİDROLİK|HLP 46', 33: 'KIZGIN|YAĞ'}
def eskietiket(i, r):
    if i in SRT: return f'koyu|{SRT[i][r]}|180x44'
    if 48 <= i <= 54: return f"kadran|{ {49: 'bar', 52: '°C', 53: 'mbar', 51: 'V'}.get(i, 'bar') }|120x120"
    if i == 19: return 'zorunlu|KULAKLIK TAK|110x130'
    if i == 20: return 'elektrik|400 V AC|110x110'
    if i == 21: return 'elektrik|34.500 V|110x110'
    if i in DUZ: return f"{'kirmizi' if i == 18 else 'levha' if i in (22, 29) else 'mavi'}|{DUZ[i]}|110x110"
    return 'levha|KONTROL|110x80'
class Y(Yapi4):
    """Yeni yapı: parça boyuna göre ayrıntı sınıfı (0 kaba, 1 orta, 2 ince) kendiliğinden seçilir."""
    def __init__(s): super().__init__(); s._r = None; s.sinif = None; s.meta['ek'] = {}; s.sade = 1.0
    def grup(s, ad, pivot=(0, 0, 0), ek=None):  # aynı ad ikinci kez açılırsa üstüne eklenir
        if ad in s.g and ad != 'sabit': s.cur = ad; return s
        return super().grup(ad, pivot, ek)
    def ekle(s, mal, V, N, U, F, renk, ao=None):
        V = np.asarray(V, float)
        if s.bos or len(V) == 0: return s
        if mal in ('kadran', 'etiket', 'ekran'):  # eski kitaplığın dokuları -> ortak atlas
            a, b, c, dd = uvr(ATL.al({'kadran': 'kadran|bar|120x120', 'etiket': 'plaka|motor|96x60', 'ekran': 'ekran|hat|320x200'}[mal], *{'kadran': (120, 120), 'etiket': (96, 60), 'ekran': (320, 200)}[mal])); U = np.asarray(U, float); lo, hi = (U[0], U[2]) if len(U) == 4 else (U.min(0), U.max(0)); di = hi - lo; q = (U - lo) / np.where(np.abs(di) < 1e-9, 1e-9, di); U = np.stack([a + q[:, 0] * (c - a), b + q[:, 1] * (dd - b)], 1); mal = 'yazi'
        elif mal in ('etikety', 'etiket2'):  # eski yardımcı tesis atlası: hücre numarasından yeni levha
            U = np.asarray(U, float); m = U.mean(0); i = int(m[0] * 8) + int(m[1] * 8) * 8; r = int((m[1] * 8) % 1 * 4); K = eskietiket(i, r) if mal == 'etikety' else 'plaka|motor|96x60'; w_, h_ = map(int, K.rsplit('|', 1)[1].split('x')); a, b, c, dd = uvr(ATL.al(K, w_, h_)); lo, hi = U.min(0), U.max(0); q = (U - lo) / np.maximum(hi - lo, 1e-9); U = np.stack([a + q[:, 0] * (c - a), dd + q[:, 1] * (b - dd)], 1); mal = 'yazi'
        e = np.sort(V.max(0) - V.min(0))[::-1]
        k = s.sinif if s.sinif is not None else (2 if (e[0] < .085 or (s._r is not None and s._r < .0075) or (e[1] < .014 and e[0] < .5)) else 1 if (e[0] < .30 or (s._r is not None and s._r < .016)) else 0)
        n0 = s.g[s.cur].m.get(mal, [0, 0, 0, 0, 0, 0])[5] if mal in s.g[s.cur].m else 0
        super().ekle(mal, V, N, U, F, renk, ao)
        s.__dict__.setdefault('par', {}).setdefault((s.cur, mal), []).append((n0, len(V), len(F), k)); return s
    def yuzey(s, p, u, v, renk='beyaz', mal='ekran', uv=(0, 0, 1, 1), cift=False):  # çift yüzlü levhanın iki yüzü 0,8 mm ayrık (AO ve çakışma için)
        if not cift: return super().yuzey(p, u, v, renk, mal, uv, False)
        p, u, v = (np.array(q, float) for q in (p, u, v)); n = np.cross(u, v); n = n / np.linalg.norm(n) * .0004; super().yuzey(tuple(p + n), tuple(u), tuple(v), renk, mal, uv, False); return super().yuzey(tuple(p + u - n), tuple(-u), tuple(v), renk, mal, (uv[2], uv[1], uv[0], uv[3]), False)
    def _seg(s, r, seg): return max(6, min(seg, int(8 + r * 110)))
    def kutu(s, x0, x1, y0, y1, z0, z1, renk='ral7035', mal='boya', pah=.006, r=None, uv=None):
        if max(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)) < .07: pah = 0
        elif r is None and mal in ('boya', 'celik', 'plastik', 'boya2'):  # çakışan yüzey titremesin: her kutu birkaç onda bir mm farklı
            s._n = getattr(s, '_n', 0) + 1; e = (s._n * 5 % 11) * .00016; x0, x1 = min(x0, x1) - e, max(x0, x1) + e; y0, y1 = min(y0, y1) - e, max(y0, y1) + e; z1 = max(z0, z1) + e * .7 if z1 > z0 else z1
        return super().kutu(x0, x1, y0, y1, z0, z1, renk, mal, pah, r, uv)
    def sil(s, x, y, z, r, L, e='z', renk='celik', mal='celik', seg=24, pah=.004, r2=None, kap=True, ort=False, yari=None):
        if r < .02: pah = 0 if r < .012 else min(pah, .001)
        return super().sil(x, y, z, r, L, e, renk, mal, seg if seg <= 8 else s._seg(r, seg), pah, r2, kap, ort, yari)
    def torna(s, x, y, z, prof, e='z', renk='celik', mal='celik', seg=28, keskin=.6):
        m = max(p[0] for p in prof); return super().torna(x, y, z, prof, e, renk, mal, seg if seg <= 8 else s._seg(m, seg), keskin)
    def boru(s, P, r, renk='celik', mal='celik', seg=12, don=None, kap=True):
        s._r = r; seg = 5 if r < .004 else 6 if r < .009 else 8 if r < .02 else min(seg, 12) if r < .05 else seg
        super().boru(P, r, renk, mal, seg, don, kap); s._r = None; return s
    def m18(s, x, y, z, e='z', renk='pirinc', uc=0xd05a10, L=.06, r=.009):  # vida dişi yerine halkalar
        M = {'z': (0, 0, 0), '-z': (pi, 0, 0), 'x': (0, pi/2, 0), '-x': (0, -pi/2, 0), 'y': (-pi/2, 0, 0), '-y': (pi/2, 0, 0)}[e]; s.it((x, y, z), M); k = 'krom' if renk != 'pirinc' else 'pirinc'
        n = max(3, int(L / .006)); P = [(0, 0)]
        for i in range(n): a = L * i / n; b = L / n; P += [(r, a), (r * 1.07, a + b * .5), (r, a + b)]
        s.torna(0, 0, 0, P + [(0, L)], 'z', k, 'celik', 14, keskin=.99); s.sil(0, 0, L, r * .94, .004, 'z', uc, 'plastik', 14)
        for q in (.35, .55): s.sil(0, 0, L * q, r * 1.5, .004, 'z', 'galvaniz', 'celik', 6, pah=0)
        s.kablo([(0, 0, -.002), (0, 0, -.04), (.02, .01, -.08), (.02, .03, -.18)], .0026); s.cek(); return s
    # ---- yazılar ----
    def yazi(s, t, x, y, z, w, h=None, yon=0, stil='levha', px=None, egim=0, cift=False):
        """Yüzü -y'ye bakan yazı levhası. stil: levha(beyaz) koyu bordo sari mavi yesil kirmizi cip ekran:<ad>"""
        if h is None: h = w * .32
        px = px or (1300 if w < .12 else 620 if w < .25 else 400 if w < .5 else 215 if w < 1.2 else 145 if w < 2 else 92 if w < 3 else 74 if w < 5.5 else 52 if w < 9 else 32); W, H = w * px, h * px; o = min(1, 620 / W, 300 / H); W, H = max(20, round(W * o)), max(13, round(H * o)); ex = stil.startswith('ekran')
        if ex: W, H = (320, 200)
        q = ATL.al(f'{stil}|{t}|{W}x{H}', W, H); s.it((x, y, z), (egim, 0, yon))
        if not ex and stil != 'cip': s.kutu(-w/2 - .004, w/2 + .004, .0005, .005, -h/2 - .004, h/2 + .004, 0x8b9194, 'boya', pah=0)
        s.yuzey((-w/2, -.001, -h/2), (w, 0, 0), (0, 0, h), 0xffff00 if ex else 0xffffff, 'yazi', uvr(q))
        if cift: s.it((0, .006, 0), (0, 0, pi)); s.yuzey((-w/2, -.001, -h/2), (w, 0, 0), (0, 0, h), 0xffffff, 'yazi', uvr(q)); s.cek()
        s.cek(); return s
    def ekranl(s, ad, x, y, z, w, h, yon=0, egim=0): return s.yazi(ad, x, y, z, w, h, yon, 'ekran', egim=egim)
    def etk(s, i, x, y, z, w, h=None, yon=0):  # eski levha numaraları -> yazı
        T = {0: 'BARET TAK', 1: 'KULAKLIK TAK', 2: 'GÖZLÜK TAK', 3: 'İŞ AYAKKABISI GİY', 4: 'ELEKTRİK TEHLİKESİ', 5: 'DÖNEN MERDANE|ELİNİ SOKMA', 6: 'SICAK YÜZEY', 7: 'FORKLİFT YOLU', 8: 'ATEŞLE YAKLAŞMA', 9: 'YETKİSİZ GİREMEZ', 30: 'HAVA|6 BAR'}
        t = T.get(i) or (str(i - 11) if 12 <= i < 18 else str(i)); st = 'zorunlu' if i < 4 else 'uyari' if i in (4, 5, 6, 7) else 'yasak' if i in (8, 9) else 'no' if 12 <= i < 18 else 'levha'
        return s.yazi(t, x, y, z, w, h or w, yon, st)
    def etk2(s, i, x, y, z, w, yon=0): return s
    def ekr(s, i, x, y, z, w, h, yon=0): return s.ekranl({0: 'hat', 1: 'gergi', 2: 'motor', 3: 'kurutma', 4: 'dolum', 5: 'kompresor', 6: 'kazan', 7: 'pompa'}[i], x, y, z, w, h, yon)
    # ---- film: asama metin olabilir ----
    def nkt(s, ad, x, y, z, **o):  # öğretme noktası: konum + isteğe bağlı bakış (bx,by,bz) ve uzaklık d
        p = s.dunya((x, y, z)); b = o.pop('b', (0, -1, .25)); M, T = s.st[-1]; bb = M @ np.array(b, float); bb /= np.linalg.norm(bb)
        s.meta['ek'].setdefault('nkt', {})[ad] = dict(p=[round(float(p[0]), 3), round(float(p[2]), 3), round(float(-p[1]), 3)], b=[round(float(bb[0]), 3), round(float(bb[2]), 3), round(float(-bb[1]), 3)], d=o.pop('d', 1.6), **o); return s
    # ---------- dışa aktarma ----------
    def aktar(s, yol, ao={}, hucre=5.0, ayir=True, ekmeta=None):
        """ayir: sabit gruplar uzay hücresi x ayrıntı sınıfına bölünür; hareketli gruplar tek düğüm."""
        Zy = lambda V: np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1); kova = {}; say = [0, 0, 0]
        for ad, g in s.g.items():
            for m, q in g.m.items():
                V, N, U, K, F = [np.concatenate(q[i]) for i in range(5)]; A = ao.get((ad, m)); A = np.ones(len(V)) if A is None else A
                sn = 'y' if m in YERM else 'z' if m in ZEM else 't' if m in ATLAS else 'c' if m in CAM else 'k' if m in KES else 'o'
                rme = RME.get(m, (.5, 0, 0)); rk = np.tile(np.array([*rme, 1.0]), (len(V), 1)) if sn in 'oz' else None
                if sn == 'y': rk = np.concatenate([U[:, :1] / 16, np.zeros((len(V), 2)), np.ones((len(V), 1))], 1)
                if sn == 'c': rk = np.tile(np.array([{'cam': .16, 'cam3': .45, 'fume': .62}[m], 0, 0, 1]), (len(V), 1))
                if sn == 'k': rk = np.tile(np.array([{'tel': 0, 'izgara': .5, 'ikaz': 1}[m], 0, 0, 1]), (len(V), 1))
                f0 = 0
                for (n0, nv, nf, k) in s.par[(ad, m)]:
                    f = F[f0:f0 + nf] - n0; f0 += nf; v = V[n0:n0 + nv]
                    if s.cur is None: pass
                    if ad == 'sabit' and ayir:
                        c = (v.max(0) + v.min(0)) / 2; h = (int(math.floor(c[0] / hucre)), int(math.floor(c[1] / (hucre * 1.6)))) if k < 2 else (int(math.floor(c[0] / (hucre * .8))), int(math.floor(c[1] / (hucre * .8)))); key = (ad, k, h)
                    else: key = (ad, 0, None); k = 0
                    b = kova.setdefault(key, {}).setdefault(sn, [[], [], [], [], [], [], 0]); b[0].append(v); b[1].append(N[n0:n0 + nv]); b[2].append(U[n0:n0 + nv]); b[3].append(np.concatenate([np.clip(K[n0:n0 + nv], 0, 1), A[n0:n0 + nv, None]], 1)); b[4].append(rk[n0:n0 + nv] if rk is not None else np.zeros((nv, 4))); b[5].append(f + b[6]); b[6] += nv; say[k] += nf
        ms = []
        for i, (key, B) in enumerate(sorted(kova.items(), key=lambda q: str(q[0]))):
            ad, k, h = key; P = []
            for sn, b in B.items():
                V, N, U, K, RK = [np.concatenate(b[j]) for j in range(5)]; F = np.concatenate(b[5]); P.append(dict(mat=sn, pos=Zy(V), nor=Zy(N), uv=U if sn in 'tk' else None, col=K, rme=RK if sn != 't' else None, idx=F))
            pv = s.pivot.get(ad); ek = {q: (w if not isinstance(w, np.generic) else float(w)) for q, w in s.ek.get(ad, {}).items()}; ex = dict(s=k, **ek)
            if pv is not None: ex['pivot'] = [round(float(pv[0]), 4), round(float(pv[2]), 4), round(-float(pv[1]), 4)]
            ms.append(dict(name=ad if ad != 'sabit' else f'sabit{k}_{i}', prims=P, extras=ex))
        n = glbyaz(yol, ms); M = dict(s.meta); ek = M.pop('ek', {}); M.update(ek); M.pop('lamba', None); M.update(ekmeta or {}); M['nokta'] = {a: [q[0], q[2], -q[1], q[3]] for a, q in M['nokta'].items()}; M['merdane'] = [[q[0], q[2], -q[1], *q[3:]] for q in M['merdane']]; M['ikaz'] = [[q[0], q[2], -q[1]] for q in M['ikaz']]; M['kati'] = [[q[0], -q[3], q[2], -q[1], q[4], q[5]] for q in M['kati']]
        if 'platform' in M: M['platform'] = [[p[0], -p[3], p[2], -p[1], p[4]] for p in M['platform']]
        if 'rampa' in M: M['rampa'] = [[p[0], -p[3], p[2], -p[1], p[4], p[5]] for p in M['rampa']]
        json.dump(M, open(yol.replace('.glb', '.json'), 'w'), separators=(',', ':'), ensure_ascii=False); print(f'{os.path.basename(yol)}: uçgen kaba {say[0]} orta {say[1]} ince {say[2]}, düğüm {len(ms)}, {n//1024} KB', flush=True); return n

def glbyaz(path, meshes):
    b = bytearray(); bv = []; ac = []; mats = []; G = dict(asset=dict(version='2.0', generator='bs2'), scene=0, extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'])
    def add(a, comp, typ, tgt, norm=False, mm=False, stride=None):
        while len(b) % 4: b.append(0)
        o = len(b); b.extend(a.tobytes()); v = dict(buffer=0, byteOffset=o, byteLength=a.nbytes)
        if tgt: v['target'] = tgt
        if stride: v['byteStride'] = stride
        bv.append(v); d = dict(bufferView=len(bv) - 1, componentType=comp, count=len(a), type=typ)
        if norm: d['normalized'] = True
        if mm: d['min'] = a.min(0).tolist()[:3]; d['max'] = a.max(0).tolist()[:3]
        ac.append(d); return len(ac) - 1
    M = []; N = []
    for m in meshes:
        P = []; allp = np.concatenate([p['pos'] for p in m['prims']]); lo = allp.min(0); hi = allp.max(0); c = (lo + hi) / 2; s = float(max((hi - lo).max() / 2, 1e-4))
        for p in m['prims']:
            # aynı köşeleri birleştir
            nn = np.asarray(p['nor'], float); nn = nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
            kol = [np.round((p['pos'] - c) / s * 32767), np.round(nn * 127), np.round(np.concatenate([np.sqrt(np.clip(p['col'][:, :3], 0, 1)), np.clip(p['col'][:, 3:], 0, 1)], 1) * 255)]
            if p.get('rme') is not None: kol.append(np.round(np.clip(p['rme'], 0, 1) * 255))
            if p.get('uv') is not None: kol.append(np.round(np.asarray(p['uv'], float) * 8192))
            T = np.concatenate(kol, 1).astype(np.int64); _, ix, inv = np.unique(T, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); idx = inv[np.asarray(p['idx']).ravel()].reshape(-1, 3); idx = idx[(idx[:, 0] != idx[:, 1]) & (idx[:, 1] != idx[:, 2]) & (idx[:, 0] != idx[:, 2])]
            n = len(ix); q = np.zeros((n, 4), '<i2'); q[:, :3] = T[ix, :3]; at = dict(POSITION=add(q, 5122, 'VEC3', 34962, True, True, 8)); z = np.zeros((n, 4), 'i1'); z[:, :3] = T[ix, 3:6]; at['NORMAL'] = add(z, 5120, 'VEC3', 34962, True, False, 4)
            if p.get('uv') is not None: at['TEXCOORD_0'] = add(np.asarray(p['uv'], '<f4')[ix], 5126, 'VEC2', 34962)
            at['COLOR_0'] = add(T[ix, 6:10].astype('u1'), 5121, 'VEC4', 34962, True)
            if p.get('rme') is not None: at['_RME'] = add(T[ix, 10:14].astype('u1'), 5121, 'VEC4', 34962, True)
            big = n > 65535; ii = add(idx.ravel().astype('<u4' if big else '<u2'), 5125 if big else 5123, 'SCALAR', 34963)
            if p['mat'] not in mats: mats.append(p['mat'])
            P.append(dict(attributes=at, indices=ii, material=mats.index(p['mat'])))
        M.append(dict(name=m['name'], primitives=P)); N.append(dict(name=m['name'], mesh=len(M) - 1, translation=[float(x) for x in c], scale=[s] * 3))
        if m.get('extras'): N[-1]['extras'] = m['extras']
    G.update(meshes=M, nodes=N, scenes=[dict(nodes=list(range(len(N))))], materials=[dict(name=x) for x in mats], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(b))])
    j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4)
    while len(b) % 4: b.append(0)
    open(path, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(b)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(b), 0x004E4942) + bytes(b)); return 28 + len(j) + len(b)

# ---------- köşe AO (Cycles) ----------
def aobak(y, mes=.6, spp=24, zemin=True, merdane=True):
    import bpy, onizle
    O = onizle.sahne(y, merdane=merdane); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = mes; sc.cycles.samples = spp
    if zemin: bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0))
    bpy.ops.object.select_all(action='DESELECT'); L = []; A = {}
    for (g, m), o in O.items():
        if m in ATLAS or m in ('lamba', 'isikli', 'isikli2', 'isikli3', 'cam', 'cam3', 'fume'): continue
        a = o.data.color_attributes.new('ao', 'FLOAT_COLOR', 'POINT'); o.data.attributes.active_color = a; o.select_set(True); L.append(((g, m), o))
    bpy.context.view_layer.objects.active = L[0][1]; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    for k, o in L: a = o.data.color_attributes['ao']; b = np.empty(len(a.data) * 4, np.float32); a.data.foreach_get('color', b); A[k] = np.clip(.18 + .9 * b.reshape(-1, 4)[:, 0] ** .85, 0, 1)
    return A
def onizleme(y, out, K, W=760, H=430, spp=16, cols=2, poz=0):
    import onizle; onizle.sahne(y); onizle.isikla(); onizle.cek(out, K, W, H, spp, cols, poz)
