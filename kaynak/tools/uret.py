# uret.py <makine> [on|ao|hizli] : makineyi kurar; on = önizleme resmi, ao = AO pişir + dışa aktar, hizli = AO'suz aktar
import sys, importlib, glob, os, time
sys.path.insert(0, '/home/claude/bs2/tools'); sys.path.insert(0, '/home/claude/bs2/tools/mak')
from yapi import *
def bul(ad):
    for p in sorted(glob.glob('/home/claude/bs2/tools/mak/*.py')):
        s = open(p).read()
        if f'\ndef {ad}(y' in s: return getattr(importlib.import_module(os.path.basename(p)[:-3]), ad)
    raise SystemExit('makine yok: ' + ad)
DUNYA = ('forklift', 'cekici', 'dorse', 'teker_', 'rampa', 'transpalet', 'palet_', 'yuk', 'koni', 'oto', 'kulube', 'projektor', 'fab_', 'tesis', 'tir', 'tramvay', 'durak', 'sokaklambasi', 'zeminler', 'trafik')
def kur_(ad): y = Y(); bul(ad)(y); return y
if __name__ == '__main__':
    ad, m = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'hizli'; t = time.time(); y = kur_(ad)
    if m == 'on':
        import numpy as np; P = np.concatenate([np.concatenate(q[0]) for g in y.g.values() for q in g.m.values()]); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; L = max(hi[0] - lo[0], (hi[1] - lo[1]) * 1.2, .2 if ad.startswith('d_') else 3)
        K = eval(sys.argv[3]) if len(sys.argv) > 3 else [((c[0] - L * .35, lo[1] - L * .55, hi[2] * .8 + L * .12), (c[0], c[1], c[2] * .8), 30), ((c[0] + L * .45, lo[1] - L * .45, hi[2] * .6 + L * .1), (c[0], c[1], c[2] * .8), 30), ((c[0], lo[1] - L * .75, c[2] + L * .02), (c[0], c[1], c[2]), 32), ((c[0] - L * .1, hi[1] + L * .6, hi[2] * .8 + L * .1), (c[0], c[1], c[2] * .8), 30)]
        print('sınır', lo.round(2), hi.round(2)); onizleme(y, f'/tmp/c/m_{ad}.jpg', K, W=int(os.environ.get('W', 800)), H=int(os.environ.get('H', 450)), spp=int(os.environ.get('SPP', 12)))
    else:
        A = aobak(y) if m == 'ao' else {}; y.aktar(VERI + (f'duzenek/{ad[2:]}.glb' if ad.startswith('d_') else f'duzenek/{ad}.glb' if ad == 'aletler' else f'dunya/{ad}.glb' if ad.startswith(DUNYA) else f'makine/{ad}.glb'), A)
    print(ad, f'{time.time()-t:.0f} sn', flush=True)
