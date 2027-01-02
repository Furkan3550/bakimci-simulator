# bütün yapıları kurup etiketleri kaydeder, sonra atlası bir kerede paketler
import sys; sys.argv = ['x']
from uret import *
import re, yapi
MAK = 'tifdruk tifdruk6 flekso laminasyon laminasyons aktarma dilme wicket pouch katlama mikroperf bopp cpp metalize blown silindir galvanik gravurm klise ayirma yikama granul gerikazanim lazer agv strec kompresor chiller kazan pano scada atolye'.split()
DZ = [m for f in ('duzenek', 'duzenek2') for m in re.findall(r'^def (d_\w+)\(y', open(f'mak/{f}.py').read(), re.M)] + ['aletler']
TIR = 'cekici dorse teker_on teker_arka teker_dorse rampa rampa2 transpalet palet_ yuk0 yuk1 yuk2 yuk3 koni kulube projektor'.split()
DUN = [f'fab_{a}' for a in 'amb1 amb2 amb3 ek film pe gravur donusum'.split()] + [f'tesis{i}' for i in range(8)] + ['tramvay', 'durak', 'sokaklambasi']
if __name__ == '__main__':
    json.dump(dict(raf=[], y=0, k={}), open(yapi.AT, 'w')); yapi.ATL.d = json.load(open(yapi.AT)); t = time.time()
    for a in MAK + DZ + DUN + TIR + ['forklift']: kur_(a)
    import hol2
    for a in hol2.DUZ: hol2.holkur(a)
    import dunya; z, J = dunya.yap(); y = z.y
    for x, n, a, b in J['levha']: y.yazi(a, x + .02, n, 2.85, 1.5, .30, 0, 'mavi', cift=True); y.yazi(b, x, n + .02, 2.50, 1.5, .30, pi / 2, 'mavi', cift=True)
    for t_, o in (('AMBALAJ 1  2  3|EK AMBALAJ', '<'), ('FİLM|POLİETİLEN', '>'), ('GRAVÜR|10008 SOKAK', '<'), ('AMBALAJ 2', '<'), ('ALİAĞA|GERİ DÖNÜŞÜM', '^'), ('ÇİĞLİ OSB|MERKEZ', 'v')): y.yazi(('← ' if o == '<' else '→ ' if o == '>' else '↑ ' if o == '^' else '↓ ') + t_, 0, 0, 3.9, 3.4, 1.3, 0, 'yesil', cift=True)
    y.yazi('YOKUŞ %8', 15.4, 1945, 2.6, .9, .5, 0, 'sari', cift=True)
    print('levha', len(yapi.ATL.d['k']), 'paket', yapi.ATL.paketle(), f'{time.time()-t:.0f} sn')
