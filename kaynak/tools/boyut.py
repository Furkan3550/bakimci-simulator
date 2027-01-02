from uret import *
import io, contextlib
L=sys.argv[1:] or 'tifdruk tifdruk6 flekso laminasyon laminasyons aktarma dilme wicket pouch katlama mikroperf bopp cpp metalize blown silindir galvanik gravurm klise ayirma yikama granul gerikazanim lazer agv strec kompresor chiller kazan pano scada atolye'.split()
R={}
for ad in L:
    y=kur_(ad); P=np.concatenate([np.concatenate(q[0]) for g in y.g.values() for q in g.m.values()]); lo,hi=P.min(0),P.max(0); R[ad]=[*lo.round(2).tolist(),*hi.round(2).tolist()]; n=sum(sum(len(a) for a in q[4]) for g in y.g.values() for q in g.m.values())
    print(f"{ad:12s} x {lo[0]:7.2f} {hi[0]:7.2f}  y {lo[1]:7.2f} {hi[1]:7.2f}  z {hi[2]:5.2f}  boy {hi[0]-lo[0]:5.1f} en {hi[1]-lo[1]:5.1f} tri {n//1000}k merdane {len(y.meta['merdane'])} nkt {len(y.meta['ek'].get('nkt',{}))}", flush=True)
json.dump(R,open('boyut.json','w'))
