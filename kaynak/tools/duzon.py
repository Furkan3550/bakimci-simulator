# bütün düzenekleri tek görselde önizle
import sys; sys.argv=sys.argv or ['x']
from uret import *
import onizle, bpy, re
from PIL import Image, ImageDraw
AD=sys.argv[1].split(','); I=[]
for ad in AD:
    try: y=kur_('d_'+ad)
    except Exception as e: import traceback; traceback.print_exc(limit=-2); print('HATA',ad,e); continue
    n=y.meta.get('nkt') or y.meta.get('noktalar') or {}
    k=n['genel'] if isinstance(n,dict) and 'genel' in n else None
    P=np.concatenate([np.concatenate(q[0]) for g in y.g.values() for q in g.m.values()]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; L=max(hi-lo)
    K=[((c[0]+L*.45,c[1]-L*1.25,c[2]+L*.75),tuple(c),38)]
    onizle.sahne(y); onizle.isikla(1.1); bpy.data.objects['Plane'].location.z=lo[2]-.002; onizle.cek('/tmp/c/_d.jpg',K,480,340,10,1); im=Image.open('/tmp/c/_d.jpg').copy(); ImageDraw.Draw(im).text((8,6),f'{ad} {sum(sum(len(a) for a in q[4]) for g in y.g.values() for q in g.m.values())}',fill=(160,20,20)); I.append(im)
n=4; S=Image.new('RGB',(480*n,340*(-(-len(I)//n)))); [S.paste(x,((i%n)*480,(i//n)*340)) for i,x in enumerate(I)]; S.save(sys.argv[2],quality=86)
