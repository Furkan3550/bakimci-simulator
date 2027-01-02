# Makine kitaplığı: gerçek parça ölçüleriyle sayısal ağ üretimi (metre, Z yukarı)
import numpy as np, math, json, os, sys
sys.path.insert(0,'/home/claude/assets/work')
from glbw import write
pi=math.pi
def hx(c): return tuple((( (c>>s)&255)/255)**2.2 for s in (16,8,0))
R=dict(beyaz=0xe9e9e4,ral7035=0xc9cbc6,gri=0x8b9194,koyu=0x2b2e31,siyah=0x121315,mavi=0x17447f,acikmavi=0x5b8fb5,lacivert=0x14284a,sari=0xf0ab0c,kirmizi=0xa81a14,yesil=0x246b3c,turkuaz=0x0d6266,turuncu=0xd45510,celik=0xb9bdbf,krom=0xd9dcdd,kaucuk=0x17181a,bakir=0xb0693a,ahsap=0xa58258,krem=0xd9d2be,pirinc=0xc0963f,galvaniz=0xa9b0b3,bej=0xc9bfa5)
C=lambda k:hx(R[k]) if isinstance(k,str) else hx(k)
def rot(ax,a):
    c,s=math.cos(a),math.sin(a); return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def euler(r): return rot('z',r[2])@rot('y',r[1])@rot('x',r[0]) if np.any(np.asarray(r)) else np.eye(3)
class Grup:
    def __init__(s): s.m={}   # malzeme -> [P,N,U,C,I,n]
class Yapi:
    def __init__(s): s.g={'sabit':Grup()}; s.pivot={}; s.ek={}; s.st=[(np.eye(3),np.zeros(3))]; s.cur='sabit'; s.meta=dict(merdane=[],kati=[],nokta={},ikaz=[],lamba=[],film=[]); s.isiklar=[]; s.bos=False; s.kop={}
    # konum yığını
    def it(s,p=(0,0,0),r=(0,0,0)): M,T=s.st[-1]; s.st.append((M@euler(r),T+M@np.array(p,float))); return s
    def cek(s): s.st.pop(); return s
    def grup(s,ad,pivot=(0,0,0),ek=None): # hareketli parça: pivot dünya konumu; sonraki parçalar buna girer
        M,T=s.st[-1]; s.g[ad]=Grup(); s.pivot[ad]=(T+M@np.array(pivot,float)); s.ek[ad]=ek or {}; s.cur=ad; return s
    def ana(s): s.cur='sabit'; return s
    def kopya(s,ad,L): s.kop[ad]=L; return s # L: [x,y,z,donus] dünya konumları (Z yukarı)
    def dunya(s,p): M,T=s.st[-1]; return T+M@np.array(p,float)
    def ekle(s,mal,V,N,U,F,renk,ao=None):
        if s.bos: return s
        M,T=s.st[-1]; V=np.asarray(V,float)@M.T+T; N=np.asarray(N,float)@M.T; g=s.g[s.cur]
        if s.cur!='sabit': V=V-s.pivot[s.cur]
        q=g.m.setdefault(mal,[[],[],[],[],[],0]); c=np.asarray(renk,float); c=np.tile(c,(len(V),1)) if c.ndim==1 else c
        q[0].append(V);q[1].append(N);q[2].append(np.asarray(U,float));q[3].append(c);q[4].append(np.asarray(F,int)+q[5]);q[5]+=len(V); return s
    # ---- ilkel şekiller ----
    def kutu(s,x0,x1,y0,y1,z0,z1,renk='ral7035',mal='boya',pah=.006,r=None,uv=None):
        cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2; h=np.array([abs(x1-x0)/2,abs(y1-y0)/2,abs(z1-z0)/2]); b=min(pah,h.min()*.95); V=[];N=[];U=[];F=[]
        idx={}
        for a in range(3):
            for sg in (-1,1):
                u,v=[(1,2),(0,2),(0,1)][a]; k=len(V)
                for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):
                    p=np.zeros(3); p[a]=sg*h[a]; p[u]=su*(h[u]-b); p[v]=sv*(h[v]-b); n=np.zeros(3); n[a]=sg; V.append(p);N.append(n); 
                    if uv: U.append(((su+1)/2*uv[0],(sv+1)/2*uv[1]))
                    else: U.append((p[u]+cx+cy,p[v]+cz if a!=2 else p[v]+cy))
                    q=[0,0,0];q[a]=sg;q[u]=su;q[v]=sv; idx[(a,tuple(q))]=len(V)-1
                fl=(sg>0)==(a!=1); F+= [(k,k+1,k+2),(k,k+2,k+3)] if fl else [(k,k+2,k+1),(k,k+3,k+2)]
        if b>1e-5:
            for a in range(3): # kenarlar: a ekseni boyunca
                u,v=[(1,2),(0,2),(0,1)][a]
                for su in(-1,1):
                    for sv in(-1,1):
                        q0=[0,0,0];q0[a]=-1;q0[u]=su;q0[v]=sv;q1=list(q0);q1[a]=1; A,B,D,E=idx[(u,tuple(q0))],idx[(u,tuple(q1))],idx[(v,tuple(q1))],idx[(v,tuple(q0))]
                        nn=np.cross(V[B]-V[A],V[D]-V[A]); 
                        F+=[(A,B,D),(A,D,E)] if np.dot(nn,N[A]+N[D])>0 else [(A,D,B),(A,E,D)]
            for sx in(-1,1):
                for sy in(-1,1):
                    for sz in(-1,1):
                        q=(sx,sy,sz); A,B,D=idx[(0,q)],idx[(1,q)],idx[(2,q)]; nn=np.cross(V[B]-V[A],V[D]-V[A]); F.append((A,B,D) if np.dot(nn,(sx,sy,sz))>0 else (A,D,B))
        V=np.array(V); N=np.array(N)
        if r is not None: M=euler(r); V=V@M.T; N=N@M.T
        return s.ekle(mal,V+np.array([cx,cy,cz]),N,U,F,C(renk))
    def k(s,x,y,z,w,d,h,*a,**o): return s.kutu(x-w/2,x+w/2,y-d/2,y+d/2,z,z+h,*a,**o) # taban merkezli
    def _eks(s,e): return {'z':np.eye(3),'x':np.array([[0,0,1],[0,1,0],[-1,0,0.]]),'y':np.array([[1,0,0],[0,0,1],[0,-1,0.]])}[e]
    def sil(s,x,y,z,r,L,e='z',renk='celik',mal='celik',seg=24,pah=.004,r2=None,kap=True,ort=False,yari=None):
        r2=r if r2 is None else r2; b=min(pah,r*.45,L*.45); V=[];N=[];U=[];F=[]; a0,a1=yari or (0,2*pi); T=[a0+(a1-a0)*i/seg for i in range(seg+1)]; z0=-L/2 if ort else 0
        sl=(r-r2)/max(L,1e-6)
        for zz,rr,uz in((z0+b,r,b),(z0+L-b,r2,L-b)):
            for t in T: V.append((rr*math.cos(t),rr*math.sin(t),zz)); n=np.array([math.cos(t),math.sin(t),sl]); N.append(n/np.linalg.norm(n)); U.append((t*r,uz))
        m=seg+1
        for i in range(seg): F+=[(i,i+1,m+i+1),(i,m+i+1,m+i)]
        if kap:
            for zz,rr,sg,yan in((z0,r,-1,0),(z0+L,r2,1,m)):
                c=len(V); V.append((0,0,zz));N.append((0,0,sg));U.append((0,0))
                for t in T: V.append(((rr-b)*math.cos(t),(rr-b)*math.sin(t),zz));N.append((0,0,sg));U.append((rr*math.cos(t),rr*math.sin(t)))
                for i in range(seg):
                    A,B=c+1+i,c+2+i; F.append((c,A,B) if sg>0 else (c,B,A)); P,Q=yan+i,yan+i+1; F+= [(P,Q,B),(P,B,A)] if sg>0 else [(P,B,Q),(P,A,B)]
        M=s._eks(e); return s.ekle(mal,np.array(V)@M.T+np.array([x,y,z]),np.array(N)@M.T,U,F,C(renk))
    def torna(s,x,y,z,prof,e='z',renk='celik',mal='celik',seg=28,keskin=.6):
        # prof: [(r,z)...]; keskin köşelerde normal bölünür
        P=[np.array(p,float) for p in prof]; V=[];N=[];U=[];F=[]; L=0
        for i in range(len(P)-1):
            d=P[i+1]-P[i]; l=np.linalg.norm(d); 
            if l<1e-7: continue
            n=np.array([d[1],-d[0]])/l
            def nr(j,on):
                if 0<=j<len(P)-1:
                    q=P[j+1]-P[j]; m=np.linalg.norm(q)
                    if m>1e-7:
                        k=np.array([q[1],-q[0]])/m
                        if np.dot(k,n)>keskin: return (k+n)/np.linalg.norm(k+n)
                return n
            for p,nn,uz in((P[i],nr(i-1,1),L),(P[i+1],nr(i+1,0),L+l)):
                for t in range(seg+1): a=2*pi*t/seg; V.append((p[0]*math.cos(a),p[0]*math.sin(a),p[1])); N.append((nn[0]*math.cos(a),nn[0]*math.sin(a),nn[1])); U.append((a*max(p[0],.02),uz))
            k0=len(V)-2*(seg+1); m=seg+1; L+=l
            for t in range(seg): F+=[(k0+t,k0+t+1,k0+m+t+1),(k0+t,k0+m+t+1,k0+m+t)]
        M=s._eks(e); return s.ekle(mal,np.array(V)@M.T+np.array([x,y,z]),np.array(N)@M.T,U,F,C(renk))
    def boru(s,P,r,renk='celik',mal='celik',seg=12,don=None,kap=True): # köşeleri yuvarlatılmış boru
        P=[np.array(p,float) for p in P]; don=don if don is not None else r*2.6; Q=[P[0]]
        for i in range(1,len(P)-1):
            a,b=P[i-1]-P[i],P[i+1]-P[i]; la,lb=np.linalg.norm(a),np.linalg.norm(b); d=min(don,la*.45,lb*.45); a/=la;b/=lb
            for k in range(7): t=k/6; Q.append((P[i]+a*d)*(1-t)**2+P[i]*2*t*(1-t)+(P[i]+b*d)*t*t)
        Q.append(P[-1]); V=[];N=[];U=[];F=[]; L=0; up=None
        for i,p in enumerate(Q):
            d=Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]; d/=np.linalg.norm(d)
            if up is None: up=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0])
            a=np.cross(d,up); a/=np.linalg.norm(a); b=np.cross(a,d); up=b
            if i: L+=np.linalg.norm(Q[i]-Q[i-1])
            for j in range(seg+1): t=2*pi*j/seg; n=a*math.cos(t)+b*math.sin(t); V.append(p+n*r);N.append(n);U.append((t*r,L))
        m=seg+1
        for i in range(len(Q)-1):
            for j in range(seg): k=i*m+j; F+=[(k,k+1,k+m+1),(k,k+m+1,k+m)]
        if kap:
            for i,sg in((0,-1),(len(Q)-1,1)):
                d=Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]; d=d/np.linalg.norm(d)*sg; c=len(V); V.append(Q[i]);N.append(d);U.append((0,0))
                for j in range(m): V.append(V[i*m+j]);N.append(d);U.append((0,0))
                for j in range(seg): F.append((c,c+1+j,c+2+j) if sg>0 else (c,c+2+j,c+1+j))
        # yön denetimi
        A,B,D=[np.array(V[q]) for q in F[0]]; 
        if np.dot(np.cross(B-A,D-A),N[F[0][0]])<0: F=[(a,c,b) for a,b,c in F]
        return s.ekle(mal,V,N,U,F,C(renk))
    def lev(s,P,y0,y1,renk='gri',mal='boya',pah=.006): # (x,z) çokgeni y boyunca kalınlaştır
        import mapbox_earcut as ec
        P=np.array(P,float); 
        if sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))<0: P=P[::-1]
        n=len(P); E=np.array([P[(i+1)%n]-P[i] for i in range(n)]); E/=np.linalg.norm(E,axis=1,keepdims=True); K=np.stack([E[:,1],-E[:,0]],1); ic=np.array([(K[i-1]+K[i])/max(1+np.dot(K[i-1],K[i]),.35) for i in range(n)]); Pi=P-ic*pah; tr=ec.triangulate_float64(Pi,np.array([n],np.uint32)).reshape(-1,3); V=[];N=[];U=[];F=[]
        for y,sg in((y0,-1),(y1,1)):
            k=len(V); V+=[(p[0],y,p[1]) for p in Pi];N+=[(0,sg,0)]*n;U+=[(p[0],p[1]) for p in Pi]
            for a,b,c in tr:
                q=np.cross(np.array(V[k+b])-V[k+a],np.array(V[k+c])-V[k+a])[1]; F.append((k+a,k+b,k+c) if q*sg>0 else (k+a,k+c,k+b))
        for i in range(n):
            j=(i+1)%n; k=len(V); nn=(K[i][0],0,K[i][1]); l=np.linalg.norm(P[j]-P[i])
            for p,q,y in((P[i],0,y0+pah),(P[j],l,y0+pah),(P[j],l,y1-pah),(P[i],0,y1-pah)): V.append((p[0],y,p[1]));N.append(nn);U.append((q,y))
            t=np.cross(np.array(V[k+1])-V[k],np.array(V[k+2])-V[k]); ok=np.dot(t,nn)>0; F+=[(k,k+1,k+2),(k,k+2,k+3)] if ok else [(k,k+2,k+1),(k,k+3,k+2)]
            for (a,b),(c,d) in(((k,k+1),(i,j)),((k+3,k+2),(n+i,n+j))):
                t=np.cross(np.array(V[b])-V[a],np.array(V[d])-V[a]); m=np.array(N[a])+np.array(N[c]); F+=[(a,b,d),(a,d,c)] if np.dot(t,m)>0 else [(a,d,b),(a,c,d)]
        return s.ekle(mal,V,N,U,F,C(renk))
    def yuzey(s,p,u,v,renk='beyaz',mal='ekran',uv=(0,0,1,1),cift=False): # dörtgen: köşe p, kenar vektörleri u,v
        p,u,v=[np.array(q,float) for q in(p,u,v)]; n=np.cross(u,v); n/=np.linalg.norm(n); V=[p,p+u,p+u+v,p+v]; a,b,c,d=uv; U=[(a,b),(c,b),(c,d),(a,d)]; s.ekle(mal,V,[n]*4,U,[(0,1,2),(0,2,3)],C(renk))
        if cift: s.ekle(mal,V,[-n]*4,U,[(0,2,1),(0,3,2)],C(renk))
        return s
    def civata(s,x,y,z,r=.008,e='z',yon=1,renk='celik'): s.sil(x,y,z,r,r*.9*yon if yon>0 else r*.9,e,renk,'celik',6,pah=.001); return s
    def civatalar(s,L,r=.008,e='z'): [s.civata(*p,r,e) for p in L]; return s
    # ---- hazır endüstri parçaları ----
    def merdane(s,x,y,z,r,L,tur='krom',yon=1,yatak=True,mil=.018): # dönen: oyunda örneklenir (y ekseni boyunca)
        p=s.dunya((x,y,z)); s.meta['merdane'].append([*[round(float(q),4) for q in p],round(r,4),round(L,3),tur,yon*(1 if s.st[-1][0][0,0]>-.5 else -1)]); 
        s.sil(x,y-L/2-.07,z,mil,L+.14,'y','celik','celik',10,pah=.002)
        if yatak:
            for sg in(-1,1): s.sil(x,y+sg*(L/2+.045)-.012,z,mil*2.1,.024,'y','koyu','boya',14,pah=.003)
        return s
    def motor(s,x,y,z,b=.25,yon='x',renk='mavi',fan=True): # IEC gövde: b ~ boy; mil +yon tarafında
        A={'x':0,'-x':pi,'y':pi/2,'-y':-pi/2}[yon]; r=b*.30; L=b*1.0; s.it((x,y,z),(0,0,A)); h=r*1.32
        s.sil(-L*.5,0,h,r*.93,L,'x',renk,'boya',26,pah=.01); n=22
        for i in range(n):
            a=2*pi*i/n+.07
            if 1.15<a<2.0: continue
            s.it((0,0,h),(a-pi/2,0,0)); s.kutu(-L*.46,L*.46,-.0022,.0022,r*.88,r*1.1,renk,pah=0); s.cek()
        s.torna(L*.5,0,h,[(r*.98,0),(r*.98,b*.05),(r*.6,b*.1),(r*.3,b*.11),(r*.3,b*.14),(0,b*.14)],'x',renk,'boya',26); s.sil(L*.5+b*.13,0,h,r*.17,b*.22,'x','celik','celik',14)
        if fan: s.torna(-L*.5,0,h,[(0,-b*.30),(r*.55,-b*.30),(r*.95,-b*.27),(r*1.03,-b*.2),(r*1.03,.01)],'x',renk,'boya',26); [s.torna(-L*.5-b*.302,0,h,[(q*r,0),(q*r+.004,-.002),(q*r+.008,0)],'x','koyu','plastik',22) for q in(.25,.4,.55,.7)]
        s.k(b*.06,0,h+r*.86,b*.42,b*.36,b*.24,renk,pah=.008); s.k(b*.06,0,h+r*.86+b*.24,b*.44,b*.38,.008,renk,pah=.003); s.sil(b*.06,b*.17,h+r*1.12,.011,.05,'y','koyu','plastik',10)
        for sg in(-1,1): s.kutu(-L*.36,L*.36,sg*r*.95-.03,sg*r*.95+.03,0,.014,renk); s.kutu(-L*.3,L*.3,sg*r*.72-.01,sg*r*.72+.01,.01,h*.5,renk,pah=.003); [s.civata(q*L*.3,sg*r*.98,.014,.009) for q in(-1,1)]
        s.torna(-b*.05,0,h+r*1.0,[(.0,0),(.02,0)],'z',renk,'boya',8); s.yuzey((-b*.2,-r*1.005,h-.02),(b*.18,0,0),(0,0,b*.1),'celik','etiket',(0,0,.25,.25)); s.cek(); return s
    def reduktor(s,x,y,z,b=.3,yon='x',renk='mavi'):
        s.it((x,y,z),(0,0,{'x':0,'y':pi/2,'-x':pi,'-y':-pi/2}[yon])); s.lev([(-b*.5,0),(b*.5,0),(b*.5,b*.6),(b*.3,b*.95),(-b*.32,b*.95),(-b*.5,b*.7)],-b*.33,b*.33,renk,pah=.015); s.sil(0,b*.3,b*.5,b*.27,.05,'y',renk,'boya',24); s.sil(0,b*.33,b*.5,b*.09,b*.3,'y','celik','celik',16)
        for i in range(8): a=i*pi/4; s.civata(math.cos(a)*b*.22,b*.3+.05,b*.5+math.sin(a)*b*.22,.008,'y')
        for q in(-.42,.42): [s.civata(q*b,w*b*.28,.0,.01) for w in(-1,1)]
        s.sil(b*.0,0,b*.95,.012,.02,'z','pirinc','celik',8); s.cek(); return s
    def silindir(s,x,y,z,r=.032,strok=.2,acik=.5,yon='z',hortum=True,renk='celik'): # pnömatik profil silindir
        s.it((x,y,z),{'z':(0,0,0),'-z':(pi,0,0),'x':(0,pi/2,0),'-x':(0,-pi/2,0),'y':(-pi/2,0,0),'-y':(pi/2,0,0)}[yon]); L=strok+.07; a=r*1.25
        s.kutu(-a*.9,a*.9,-a*.9,a*.9,.02,L-.02,0xc3c7c9,'celik',pah=a*.25); 
        for z0 in(0,L-.026): s.kutu(-a,a,-a,a,z0,z0+.026,0x3b3f43,'boya',pah=.004)
        for sx in(-1,1):
            for sy in(-1,1): s.civata(sx*a*.75,sy*a*.75,L,.005)
        s.sil(0,0,L,r*.33,.006+strok*acik+.03,'z','krom','krom',12); s.k(0,0,L+strok*acik+.03,r*.8,r*.8,.03,'galvaniz','celik')
        for z0 in(.012,L-.014): s.sil(a,0,z0,.007,.018,'x','pirinc','celik',8); s.sil(a+.016,0,z0,.0085,.012,'x',0x1b4f9b,'plastik',10)
        s.k(-a*.95,0,L*.3,.012,.018,.03,'siyah','plastik'); s.k(-a*.95,0,L*.72,.012,.018,.03,'siyah','plastik')
        if hortum: s.boru([(a+.02,0,.012),(a+.07,.01,.012),(a+.09,.02,-.06)],.004,0x1b5fb0,'plastik',7); s.boru([(a+.02,0,L-.014),(a+.08,.01,L-.03),(a+.10,.02,-.06)],.004,0x1b5fb0,'plastik',7)
        s.cek(); return s
    def valfada(s,x,y,z,n=8,yon=0): # valf adası
        s.it((x,y,z),(0,0,yon)); w=.0235; s.kutu(-.05,n*w+.05,-.045,.045,0,.035,0xb7bbbd,'celik'); s.kutu(-.05,-.004,-.045,.045,.035,.11,0x2a2d30,'plastik')
        for i in range(n): s.kutu(i*w+.001,(i+1)*w-.001,-.042,.042,.035,.095,0x3a3e42 if i%2 else 0x34383b,'plastik',pah=.002); s.kutu(i*w+.006,(i+1)*w-.006,-.02,-.008,.095,.0965,0xf2b30c if i%3==0 else 0x203a20,'isikli',pah=0); s.sil(i*w+w/2,-.046,.018,.0062,.014,'y',0x1b4f9b,'plastik',8); s.boru([(i*w+w/2,-.056,.018),(i*w+w/2,-.09,.01),(i*w+w/2+.01*(i-n/2),-.12,-.08)],.003,0x1b5fb0,'plastik',6)
        s.cek(); return s
    def sartlandirici(s,x,y,z): # FRL
        for i,c in enumerate((0xb9bdbf,0xb9bdbf)): s.k(x+i*.062,y,z,.056,.056,.05,'gri','boya'); s.sil(x+i*.062,y,z-.10,.022,.10,'z',0xd8e4ea if i==0 else 0xd8c27a,'cam',16); 
        s.sil(x,y,z+.05,.021,.04,'z','siyah','plastik',16); s.sil(x,y-.028,z+.03,.02,.012,'y','beyaz','plastik',18); return s
    def kablo(s,P,r=.004,renk='siyah'): return s.boru(P,r,renk,'plastik',7,don=.05)
    def fotosel(s,x,y,z,yon=0,egim=0,renk=0x2356a8,direk=None): # optik sensör gövdesi + braket + kablo
        s.it((x,y,z),(0,egim,yon)); s.kutu(-.021,.021,-.0065,.0065,-.018,.018,renk,'plastik',pah=.002); s.kutu(-.024,-.0205,-.0055,.0055,-.013,.013,0x301010,'cam2',pah=.001); s.sil(.005,0,.018,.002,.0015,'z',0x20ff50,'isikli',8); s.sil(.014,0,.018,.002,.0015,'z',0xffb020,'isikli',8); s.kutu(-.022,.026,.007,.0095,-.03,.02,'galvaniz','celik',pah=.001); s.kutu(-.022,.026,.007,.045,-.032,-.0295,'galvaniz','celik',pah=.001); s.sil(.021,0,-.01,.0045,.012,'x','siyah','plastik',8); s.kablo([(.033,0,-.01),(.07,0,-.012),(.09,.01,-.06),(.085,.03,-.16)],.0024); s.cek(); return s
    def m18(s,x,y,z,e='z',renk='pirinc',uc=0xd05a10,L=.06,r=.009): # endüktif/kapasitif/ultrasonik namlu
        M={'z':(0,0,0),'-z':(pi,0,0),'x':(0,pi/2,0),'-x':(0,-pi/2,0),'y':(-pi/2,0,0),'-y':(pi/2,0,0)}[e]; s.it((x,y,z),M); s.sil(0,0,0,r,L,'z','krom' if renk!='pirinc' else 'pirinc','celik',18,pah=.0008)
        for i in range(int(L/.004)): s.torna(0,0,i*.004,[(r,0),(r*1.05,.002),(r,.004)],'z','krom' if renk!='pirinc' else 'pirinc','celik',16,keskin=2)
        s.sil(0,0,L,r*.94,.004,'z',uc,'plastik',18); 
        for q in(.35,.55): s.sil(0,0,L*q,r*1.5,.004,'z','galvaniz','celik',6,pah=.0005)
        s.sil(0,0,-.012,r*.6,.012,'z','siyah','plastik',10); s.kablo([(0,0,-.012),(0,0,-.04),(.02,.01,-.08),(.02,.03,-.18)],.0026); s.cek(); return s
    def ikaz(s,x,y,z): # ikaz kulesi (lambalar oyunda)
        s.sil(x,y,z,.028,.012,'z','siyah','plastik',18); s.sil(x,y,z+.012,.011,.16,'z','celik','celik',12); s.sil(x,y,z+.17,.027,.018,'z','siyah','plastik',20); p=s.dunya((x,y,z+.188)); s.meta['ikaz'].append([round(float(q),4) for q in p]); s.sil(x,y,z+.188+.156,.027,.012,'z','siyah','plastik',20); return s
    def acil(s,x,y,z,yon=0): # acil stop kutusu (yüzü -y)
        s.it((x,y,z),(0,0,yon)); s.kutu(-.036,.036,0,.055,-.036,.036,'sari','plastik',pah=.006); s.sil(0,-.012,0,.014,.014,'y','celik','celik',14); s.torna(0,-.012,0,[(.0,-.022),(.012,-.021),(.0195,-.014),(.02,-.006),(.017,0),(.0,0)],'y','kirmizi','plastik',22); s.cek(); return s
    def buton(s,x,y,z,renk,isik=False,yon=0): s.it((x,y,z),(0,0,yon)); s.sil(0,-.004,0,.0145,.006,'y','krom','krom',18); s.sil(0,-.011,0,.0115,.008,'y',renk,'isikli' if isik else 'plastik',18); s.cek(); return s
    def pano(s,x,y,z,w=.8,h=2.0,d=.5,yon=0,renk='ral7035',ekran=None,ad=None,kapi=False,hava=True): # elektrik panosu, yüzü -y
        s.it((x,y,z),(0,0,yon)); s.kutu(-w/2,w/2,-d/2,d/2,0,.1,'koyu',pah=.003)
        if not kapi:
            s.kutu(-w/2,w/2,-d/2+.022,d/2,.1,.1+h,renk,pah=.008); s.kutu(-w/2+.006,w/2-.006,-d/2,-d/2+.021,.106,.094+h,renk,pah=.006); s.kutu(w/2-.075,w/2-.05,-d/2-.012,-d/2,.1+h*.46,.1+h*.56,'koyu','plastik',pah=.005); s.sil(w/2-.0625,-d/2-.02,.1+h*.5,.008,.01,'y','krom','krom',12)
            if hava:
                for zz in(.24,): s.kutu(-w*.28,w*.02,-d/2-.012,-d/2,.1+zz,.1+zz+.2,'koyu','plastik',pah=.004); [s.kutu(-w*.26,0,-d/2-.017,-d/2-.012,.1+zz+.02+i*.022,.1+zz+.031+i*.022,'gri','plastik',pah=.001) for i in range(8)]
            if ekran is not None: hz=.1+h*.68; s.kutu(-w*.34,w*.10,-d/2-.014,-d/2,hz,hz+.26,'siyah','plastik',pah=.006); s.yuzey((-w*.31,-d/2-.0145,hz+.022),(w*.38,0,0),(0,0,.215),'beyaz','ekran',ekran)
            for i,(c,l) in enumerate(((0x1f9a3c,1),(0xc01a14,1),(0xe8e8e4,1),(0x1a4fa8,1))): s.buton(-w*.28+i*.06,-d/2,.1+h*.60,c,l==1)
            s.acil(w*.27,-d/2-.028,.1+h*.74) if ekran is not None else None; s.kutu(-w*.33,-w*.33+.09,-d/2-.002,-d/2,.1+h*.93,.1+h*.93+.045,'sari','etiket2',pah=0,uv=(1,1))
        else: # açılır kapılı: iç hacim boş
            for q in((-w/2,-w/2+.02,-d/2+.02,d/2,.1,.1+h),(w/2-.02,w/2,-d/2+.02,d/2,.1,.1+h),(-w/2,w/2,-d/2+.02,d/2,.1,.12),(-w/2,w/2,-d/2+.02,d/2,.08+h,.1+h),(-w/2,w/2,d/2-.02,d/2,.1,.1+h)): s.kutu(*q,renk,pah=.004)
        s.kutu(-w/2-.01,w/2+.01,-d/2-.01,d/2+.01,.1+h,.112+h,renk,pah=.003); s.cek(); p=s.dunya((x,y,z)); s.kat(x,y,w,d,z,z+h,yon); return s
    def hmi(s,x,y,z,yon=0,ekran=(0,0,.5,.5),kol=True,b=.38): # döner kollu operatör paneli
        s.it((x,y,z),(0,0,yon)); s.kutu(-b*.62,b*.62,-.05,.07,-.02,b*1.05,'ral7035',pah=.012); s.kutu(-b*.55,b*.55,-.056,-.05,b*.25,b*1.0,'siyah','plastik',pah=.004); s.yuzey((-b*.5,-.0565,b*.30),(b,0,0),(0,0,b*.63),'beyaz','ekran',ekran)
        for i,(c,l) in enumerate(((0x1f9a3c,1),(0xc01a14,1),(0xe8e8e4,1),(0x1a4fa8,1),(0xe0a010,1))): s.buton(-b*.42+i*.055,-.05,b*.11,c,True)
        s.torna(b*.45,-.05,b*.11,[(0,-.03),(.012,-.029),(.0195,-.02),(.02,-.012),(.015,-.004),(.015,0),(0,0)],'y','kirmizi','plastik',20); s.sil(b*.45,-.051,b*.11,.03,.002,'y','sari','plastik',22); s.boru([(-b*.7,-.03,b*.02),(-b*.7,-.03,b*.95)],.008,'siyah','plastik',8); 
        if kol: s.sil(0,.01,b*1.05,.03,.06,'z','gri','boya',16); s.kutu(-.035,.035,-.025,.6,b*1.05+.05,b*1.05+.12,'gri',pah=.01)
        s.cek(); return s
    def kat(s,x,y,w,d,z0=0,z1=2,yon=0): # çarpışma kutusu
        P=[s.dunya((x+a*w/2*math.cos(yon)-b*d/2*math.sin(yon),y+a*w/2*math.sin(yon)+b*d/2*math.cos(yon),z0)) for a in(-1,1) for b in(-1,1)]; P=np.array(P); q=s.dunya((x,y,z1)); s.meta['kati'].append([round(float(v),3) for v in(P[:,0].min(),P[:,1].min(),P[:,0].max(),P[:,1].max(),P[:,2].min(),q[2])]); return s
    def nokta(s,ad,x,y,z=0,yon=0): p=s.dunya((x,y,z)); s.meta['nokta'][ad]=[round(float(v),3) for v in p]+[round(yon+math.atan2(s.st[-1][0][1,0],s.st[-1][0][0,0]),3)]; return s
    def ikiris(s,x0,y0,z0,x1,y1,z1,h=.3,b=.2,renk='gri',mal='boya'): # I profil
        a=np.array([x0,y0,z0.__float__()]); c=np.array([x1,y1,float(z1)]); d=c-a; L=np.linalg.norm(d); d/=L; up=np.array([0,0,1.]) if abs(d[2])<.95 else np.array([1.,0,0]); v=np.cross(up,d); v/=np.linalg.norm(v); w=np.cross(d,v); t=.012; M=np.stack([d,v,w],1); s.st.append((s.st[-1][0]@M,s.st[-1][1]+s.st[-1][0]@a)); s.kutu(0,L,-b/2,b/2,h/2-t,h/2,renk,mal,pah=.002); s.kutu(0,L,-b/2,b/2,-h/2,-h/2+t,renk,mal,pah=.002); s.kutu(0,L,-t*.35,t*.35,-h/2+t,h/2-t,renk,mal,pah=0); s.cek(); return s
    def korkuluk(s,P,h=1.05,renk='sari',taban=0): # (x,y) noktaları
        for i in range(len(P)-1):
            a,b=np.array(P[i],float),np.array(P[i+1],float); L=np.linalg.norm(b-a); n=max(1,round(L/1.3))
            for z in(h,h*.52): s.boru([(*a,taban+z),(*b,taban+z)],.019,renk,'boya',10)
            u=(b-a)/L; ang=math.atan2(u[1],u[0]); s.it((*a,taban),(0,0,ang)); s.kutu(0,L,-.003,.003,.01,.11,renk,pah=.001); [s.sil(L*k/n,0,0,.021,h,'z',renk,'boya',10) for k in range(n+1)]; s.cek(); s.kat(*(a+b)/2,max(abs(b[0]-a[0]),.08),max(abs(b[1]-a[1]),.08),taban,taban+h)
        return s
    def citpanel(s,P,h=2.0,renk='sari',tel='koyu'): # makine koruma çiti
        for i in range(len(P)-1):
            a,b=np.array(P[i],float),np.array(P[i+1],float); L=np.linalg.norm(b-a); n=max(1,round(L/1.2)); u=(b-a)/L; ang=math.atan2(u[1],u[0]); s.it((*a,0),(0,0,ang))
            for k in range(n+1): s.kutu(L*k/n-.025,L*k/n+.025,-.025,.025,0,h+.05,renk,pah=.004); s.kutu(L*k/n-.06,L*k/n+.06,-.05,.05,0,.008,renk,pah=.001)
            for k in range(n):
                q0,q1=L*k/n+.035,L*(k+1)/n-.035
                for z in(.16,h): s.kutu(q0,q1,-.012,.012,z-.012,z+.012,tel,pah=.002)
                for q in(q0+.01,q1-.01): s.kutu(q-.01,q+.01,-.01,.01,.16,h,tel,pah=.002)
                s.yuzey((q0,0,.16),(q1-q0,0,0),(0,0,h-.16),tel,'tel',(0,0,(q1-q0),h-.16),True)
            s.cek(); s.kat(*(a+b)/2,max(abs(b[0]-a[0]),.12),max(abs(b[1]-a[1]),.12),0,h)
        return s
    def flans(s,x,y,z,r,e='x',renk='mavi',n=8): 
        s.sil(x,y,z,r*1.75,.022,e,renk,'boya',26,pah=.003,ort=True)
        for i in range(n):
            a=2*pi*i/n+.2; c,d=math.cos(a)*r*1.42,math.sin(a)*r*1.42; p={'x':(x,y+c,z+d),'y':(x+c,y,z+d),'z':(x+c,y+d,z)}[e]; s.sil(*p,.009,.05,e,'celik','celik',6,pah=.001,ort=True)
        return s
    def vana(s,x,y,z,r=.06,e='x',renk='mavi',volan='kirmizi'): # sürgülü/kelebek vana
        for q in(-1,1): p=[x,y,z]; p['xyz'.index(e)]+=q*r*1.5; s.flans(*p,r,e,renk)
        s.sil(x,y,z,r*1.35,r*3,e,renk,'boya',22,ort=True); s.sil(x,y,z,r*.9,r*2.6,'z',renk,'boya',18); s.sil(x,y,z+r*2.6,.014,r*1.4,'z','celik','celik',10); s.it((x,y,z+r*3.9)); T=[(math.cos(2*pi*i/24)*r*1.5,math.sin(2*pi*i/24)*r*1.5,0) for i in range(25)]; s.boru(T,.012,volan,'boya',8,don=.002,kap=False); [s.boru([(0,0,0),(math.cos(a)*r*1.5,math.sin(a)*r*1.5,0)],.007,volan,'boya',6) for a in(0,2.09,4.19)]; s.cek(); return s
    def manometre(s,x,y,z,yon=0,r=.045): s.it((x,y,z),(0,0,yon)); s.sil(0,0,-r-.05,.008,.05,'z','pirinc','celik',8); s.sil(0,0,0,r,.03,'y','siyah','plastik',26,ort=True); s.sil(0,-.0165,0,r*.92,.002,'y','beyaz','plastik',26); s.yuzey((-r*.85,-.0178,-r*.85),(r*1.7,0,0),(0,0,r*1.7),'beyaz','kadran'); s.cek(); return s
    def palet(s,x,y,z=0,yon=0): 
        s.it((x,y,z),(0,0,yon)); [s.kutu(-.6,.6,q-.05,q+.05,.122,.144,'ahsap','ahsap',pah=.003) for q in(-.35,-.21,-.07,.07,.21,.35)]; [s.kutu(q-.05,q+.05,-.4,.4,.1,.122,'ahsap','ahsap',pah=.003) for q in(-.55,0,.55)]; [s.kutu(q-.05,q+.05,w-.05,w+.05,.022,.1,'ahsap','ahsap',pah=.003) for q in(-.55,0,.55) for w in(-.35,0,.35)]; [s.kutu(-.6,.6,w-.05,w+.05,0,.022,'ahsap','ahsap',pah=.003) for w in(-.35,0,.35)]; s.cek(); return s
    def bobin(s,x,y,z,r,L,e='y',film=0xdfe6e8,mal='film_r',goz=.055): # film bobini
        s.torna(*( (x,y-L/2,z) if e=='y' else (x,y,z)),[(goz,0),(r-.004,0),(r,.004),(r,L-.004),(r-.004,L),(goz,L)],e,film,mal,40); s.torna(*((x,y-L/2-.006,z) if e=='y' else (x,y,z-.004)),[(goz-.012,0),(goz,0),(goz,L+.012),(goz-.012,L+.012),(goz-.012,0)],e,0x9a7a52,'ahsap',24); return s
    def kablotava(s,P,w=.3,z=5,renk='galvaniz'):
        for i in range(len(P)-1):
            a,b=np.array(P[i],float),np.array(P[i+1],float); L=np.linalg.norm(b-a); u=(b-a)/L; s.it((*a,z),(0,0,math.atan2(u[1],u[0]))); s.kutu(0,L,-w/2,w/2,0,.004,renk,'celik',pah=0); [s.kutu(0,L,q*w/2-.0015,q*w/2+.0015,0,.07,renk,'celik',pah=0) for q in(-1,1)]; [s.boru([(0,-w*.38+j*w*.1,.015+(j%3)*.012),(L,-w*.38+j*w*.1,.015+(j%2)*.014)],.009,['siyah',0x55585c,'turuncu',0x1b4f9b][j%4],'plastik',6) for j in range(8)]; [s.boru([(k*2.4+.4,q*w/2,.03),(k*2.4+.4,q*w/2,2.2)],.005,'galvaniz','celik',6) for k in range(int(L/2.4)+1) for q in(-1,1) if k*2.4+.4<L]; s.cek()
        return s
    # ---- dışa aktarma ----
    def topla(s,ad):
        out={}
        for m,q in s.g[ad].m.items(): out[m]=[np.concatenate(q[i]) for i in range(5)]
        return out
    def yaz(s,yol,ao={},ekmeta=None): # Z yukarı -> Y yukarı
        Z=lambda V:np.stack([V[:,0],V[:,2],-V[:,1]],1); ms=[]
        for ad in s.g:
            P=[]
            for m,(V,N,U,K,F) in s.topla(ad).items():
                a=ao.get((ad,m)); a=np.ones(len(V)) if a is None else a; P.append(dict(mat=m,pos=Z(V),nor=Z(N),uv=U,col=np.concatenate([np.clip(K,0,1),a[:,None]],1),idx=F))
            if P: 
                pv=s.pivot.get(ad); ms.append(dict(name=ad,prims=P,extras=dict(pivot=None if pv is None else [float(pv[0]),float(pv[2]),-float(pv[1])],**({'kopya':[[float(q[0]),float(q[2]),-float(q[1]),float(q[3])] for q in s.kop[ad]]} if ad in s.kop else {}),**s.ek.get(ad,{}))))
        n=write(yol,ms); M=dict(s.meta); M.update(ekmeta or {}); json.dump(M,open(yol.replace('.glb','.json'),'w'),separators=(',',':')); print(os.path.basename(yol),'ucgen',sum(len(p['idx']) for m in ms for p in m['prims']),'nokta',sum(len(p['pos']) for m in ms for p in m['prims']),n//1024,'KB'); return n
    def blender(s,ao_ad=None): # Cycles sahnesine kur: {ad: nesne}
        import bpy; O={}
        ozl=dict(boya=(.42,0),celik=(.32,1),krom=(.12,1),kaucuk=(.8,0),plastik=(.45,0),cam=(.05,0),cam2=(.05,0),isikli=(.4,0),film=(.15,0),film_r=(.2,0),ahsap=(.8,0),beton=(.85,0),sac=(.5,0),zemin=(.45,0),bakla=(.5,1),tel=(.5,.5),galvaniz=(.45,1))
        for ad in s.g:
            for m,(V,N,U,K,F) in s.topla(ad).items():
                me=bpy.data.meshes.new(ad+'|'+m); V2=V+(s.pivot[ad] if ad in s.pivot else 0); me.from_pydata(V2.tolist(),[],F.tolist()); ca=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate([K,np.ones((len(K),1))],1).ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(N.tolist()); o=bpy.data.objects.new(ad+'|'+m,me); bpy.context.scene.collection.objects.link(o); O[(ad,m)]=o
                mt=bpy.data.materials.get('M_'+m)
                if not mt:
                    mt=bpy.data.materials.new('M_'+m); mt.use_nodes=True; b=mt.node_tree.nodes['Principled BSDF']; at=mt.node_tree.nodes.new('ShaderNodeVertexColor'); at.layer_name='renk'; mt.node_tree.links.new(at.outputs[0],b.inputs['Base Color']); r,q=ozl.get(m.split('_')[0] if m not in ozl else m,(.5,0)); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=q
                    if m=='cam': b.inputs['Alpha'].default_value=.22
                    if m=='tel': b.inputs['Alpha'].default_value=.25
                    if m=='isikli': mt.node_tree.links.new(at.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2
                me.materials.append(mt)
                for j,(x,y,z,a) in enumerate(s.kop.get(ad,[])):
                    if j==0: continue
                    pv=s.pivot[ad]; o2=bpy.data.objects.new(o.name+f'#{j}',me); import mathutils as mu; o2.matrix_world=mu.Matrix.Translation((x,y,z))@mu.Matrix.Rotation(a,4,'Z')@mu.Matrix.Translation([-q for q in pv]); bpy.context.scene.collection.objects.link(o2)
        return O

E=lambda i:((i%8)/8+.002,(i//8+1)/8-.002,(i%8+1)/8-.002,(i//8)/8+.002) # etiket hücresi
EK=lambda i:((i%2)/2,(i//2+1)/4,(i%2+1)/2,(i//2)/4) # ekran hücresi
def filmyolu(R,bas=None,son=None,adim=.12):
    """R: [(x,z,r,yon)] yon=+1 saat tersi, -1 saat yönü (x sağ, z yukarı). Teğet yol noktaları ve her noktanın rulo sırası."""
    T=[]
    for i in range(len(R)-1):
        a,b=R[i],R[i+1]; d=np.array([b[0]-a[0],b[1]-a[1]]); D=np.hypot(*d); k=b[3]*b[2]-a[3]*a[2]; L=math.sqrt(max(D*D-k*k,1e-9)); Rd=np.array([d[1],-d[0]]); u=(L*d+k*Rd)/D**2; m=np.array([u[1],-u[0]]); T.append((np.array(a[:2])+a[3]*a[2]*m,np.array(b[:2])+b[3]*b[2]*m))
    P=[];K=[]
    def yay(c,p,q,s,i):
        a0,a1=math.atan2(p[1]-c[1],p[0]-c[0]),math.atan2(q[1]-c[1],q[0]-c[0]); f=(a1-a0)*s; f%=2*pi
        if f>2*pi-.02: f=0
        n=max(1,int(f/.22)); r=c[2]
        for j in range(n+1): t=a0+s*f*j/n; P.append((c[0]+math.cos(t)*r,c[1]+math.sin(t)*r)); K.append(i)
    for i in range(len(R)):
        if i==0: P.append(tuple(T[0][0]));K.append(0)
        elif i==len(R)-1: P.append(tuple(T[-1][1]));K.append(i)
        else: yay(R[i],T[i-1][1],T[i][0],R[i][3],i)
    return P,K

class Yapi2(Yapi):
    # ---- elektrik panosu elemanları (yüzleri -y; x sağ, z yukarı; y=montaj sacı) ----
    def ray(s,x0,x1,y,z): s.kutu(x0,x1,y-.0075,y,z-.0175,z+.0175,'galvaniz','celik',pah=.001); s.kutu(x0,x1,y-.0085,y-.0065,z+.0135,z+.0175,'galvaniz','celik',pah=0); s.kutu(x0,x1,y-.0085,y-.0065,z-.0175,z-.0135,'galvaniz','celik',pah=0); return s
    def kanal(s,x0,x1,y,z,h=.04,dik=False): # kablo kanalı (tırnaklı)
        if dik: s.kutu(x0-h/2,x0+h/2,y-.05,y,z,x1,0x9aa2a6,'plastik',pah=.001); [s.kutu(x0-h/2-.0012,x0+h/2+.0012,y-.044,y-.012,z+.012+i*.0125,z+.016+i*.0125,0x4a5054,'plastik',pah=0) for i in range(int((x1-z)/.0125)-1)]
        else: s.kutu(x0,x1,y-.05,y,z-h/2,z+h/2,0x9aa2a6,'plastik',pah=.001); [s.kutu(x0+.012+i*.0125,x0+.016+i*.0125,y-.044,y-.012,z-h/2-.0012,z+h/2+.0012,0x4a5054,'plastik',pah=0) for i in range(int((x1-x0)/.0125)-1)]
        return s
    def vida(s,x,y,z,r=.0032): s.sil(x,y-.0015,z,r,.002,'y',0xc9c4a8,'celik',10,pah=.0004); s.kutu(x-r*.8,x+r*.8,y-.0019,y-.0014,z-.0005,z+.0005,'siyah','plastik',pah=0); return s
    def sig(s,x,y,z,n=1,renk=0xf0f0ec,kol=0x1b4f9b,ad=None): # otomatik sigorta (MCB), n kutup
        w=.0178
        for i in range(n):
            a=x+i*w; s.kutu(a+.0003,a+w-.0003,y-.044,y-.008,z-.042,z+.042,renk,'plastik',pah=.0012); s.kutu(a+.0003,a+w-.0003,y-.066,y-.044,z-.0225,z+.0225,renk,'plastik',pah=.0015); s.vida(a+w/2,y-.044,z+.034); s.vida(a+w/2,y-.044,z-.034)
        s.kutu(x+w*n/2-.005-.006*(n>1)*n/2,x+w*n/2+.005+.006*(n>1)*n/2,y-.079,y-.064,z+.002,z+.013,kol,'plastik',pah=.0015)
        if ad: s.meta['nokta'][ad]=[round(float(v),4) for v in s.dunya((x+w*n/2,y-.066,z))]+[0]
        return s
    def kont(s,x,y,z,ad=None,renk=0x34383b): # kontaktör 45 mm
        w=.045; s.kutu(x,x+w,y-.060,y-.008,z-.0405,z+.0405,renk,'plastik',pah=.0018); s.kutu(x+.002,x+w-.002,y-.082,y-.060,z-.026,z+.026,0x4a4f53,'plastik',pah=.002); s.kutu(x+.0145,x+.0305,y-.0845,y-.081,z-.008,z+.008,0xd9dcda,'plastik',pah=.001)
        for i in range(3): s.vida(x+.0085+i*.014,y-.060,z+.034,.0036); s.vida(x+.0085+i*.014,y-.060,z-.034,.0036)
        s.vida(x+.0065,y-.0605,z+.0425,.0025); s.vida(x+.0385,y-.0605,z+.0425,.0025); s.kutu(x+.004,x+.018,y-.0828,y-.0815,z+.014,z+.022,0xf4f4f0,'etiket2',pah=0)
        if ad: s.meta['nokta'][ad]=[round(float(v),4) for v in s.dunya((x+w/2,y-.084,z))]+[0]
        return s
    def termik(s,x,y,z,ad=None): w=.045; s.kutu(x,x+w,y-.07,y-.012,z-.04,z+.03,0x34383b,'plastik',pah=.002); [s.kutu(x+.006+i*.014,x+.011+i*.014,y-.045,y-.040,z+.03,z+.05,0xb0693a,'celik',pah=0) for i in range(3)]; s.sil(x+.012,y-.0705,z+.012,.006,.004,'y',0xe9e9e4,'plastik',14); s.buton2(x+.028,y-.07,z+.012,0x1b4f9b); s.buton2(x+.038,y-.07,z+.012,0xb3241c); [s.vida(x+.0085+i*.014,y-.07,z-.030,.0034) for i in range(3)]; s.meta['nokta'].update({ad:[round(float(v),4) for v in s.dunya((x+w/2,y-.07,z))]+[0]} if ad else {}); return s
    def buton2(s,x,y,z,renk,r=.0035): return s.sil(x,y-.004,z,r,.004,'y',renk,'plastik',12,pah=.0005)
    def role(s,x,y,z,led=0x30ff60): s.kutu(x,x+.0155,y-.075,y-.008,z-.04,z+.04,0x3a3f43,'plastik',pah=.0012); s.kutu(x+.0015,x+.014,y-.092,y-.075,z-.014,z+.022,0xd8c9a0,'cam2',pah=.001); s.sil(x+.0078,y-.0935,z+.016,.0016,.002,'y',led,'isikli',8); s.vida(x+.0078,y-.0755,z+.032,.0024); s.vida(x+.0078,y-.0755,z-.032,.0024); return s
    def zaman(s,x,y,z,ad=None): s.kutu(x,x+.0225,y-.09,y-.008,z-.045,z+.045,0xe4e6e3,'plastik',pah=.0015); s.sil(x+.01125,y-.0905,z+.014,.0075,.005,'y',0x2c6e9a,'plastik',16); s.sil(x+.01125,y-.0905,z-.008,.0075,.005,'y',0x2c6e9a,'plastik',16); s.sil(x+.006,y-.0905,z-.026,.0016,.002,'y',0x30ff60,'isikli',8); s.sil(x+.016,y-.0905,z-.026,.0016,.002,'y',0xffb020,'isikli',8); s.meta['nokta'].update({ad:[round(float(v),4) for v in s.dunya((x+.011,y-.09,z))]+[0]} if ad else {}); return s
    def klemens(s,x,y,z,n,renk=None,ad=None): # klemens dizisi 5.2 mm
        for i in range(n):
            c=(renk[i%len(renk)] if renk else 0x9aa3a8); a=x+i*.0062; s.kutu(a+.0002,a+.006,y-.042,y-.008,z-.024,z+.024,c,'plastik',pah=.0006); s.vida(a+.0031,y-.042,z+.015,.0019); s.vida(a+.0031,y-.042,z-.015,.0019); s.kutu(a+.0008,a+.0054,y-.0425,y-.0418,z-.004,z+.004,0xf6f6f2,'plastik',pah=0)
        if ad: s.meta['nokta'][ad]=[round(float(v),4) for v in s.dunya((x+n*.0031,y-.042,z))]+[0]
        return s
    def guckay(s,x,y,z,ad=None): s.kutu(x,x+.055,y-.115,y-.008,z-.0625,z+.0625,0xb9bfc2,'celik',pah=.002); [s.kutu(x+.004+i*.0052,x+.0065+i*.0052,y-.1155,y-.1145,z-.02,z+.04,0x30363a,'plastik',pah=0) for i in range(6)]; s.sil(x+.046,y-.1155,z+.01,.0022,.002,'y',0x30ff60,'isikli',8); [s.vida(x+.008+i*.0078,y-.1145,z-.052,.0026) for i in range(6)]; [s.vida(x+.008+i*.0078,y-.1145,z+.053,.0026) for i in range(5)]; s.meta['nokta'].update({ad:[round(float(v),4) for v in s.dunya((x+.027,y-.115,z))]+[0]} if ad else {}); return s
    def plc(s,x,y,z,mod=2,ad=None): # kompakt PLC + G/Ç modülleri; üstte giriş LED'leri, altta çıkış
        w=.13; P=[(x,w)]+[(x+w+i*.0455,.045) for i in range(mod)]
        for j,(a,b) in enumerate(P):
            s.kutu(a,a+b-.0006,y-.075,y-.008,z-.05,z+.05,0xdfe3e4,'plastik',pah=.002); s.kutu(a+.003,a+b-.0036,y-.0762,y-.074,z+.026,z+.046,0x3b4247,'plastik',pah=.001); s.kutu(a+.003,a+b-.0036,y-.0762,y-.074,z-.046,z-.026,0x3b4247,'plastik',pah=.001); n=16 if j==0 else 8
            for r,(zz,c) in enumerate(((z+.019,0x2cff62),(z-.019,0x2cff62))):
                for i in range(n): s.sil(a+b*(.12+.76*i/(n-1)),y-.0765,zz,.0011,.0015,'y',c if (i*7+j*3+r)%3==0 else 0x24402c,'isikli',6,pah=0)
            for zz in(z+.036,z-.036): [s.sil(a+b*(.1+.8*i/(n-1)),y-.0768,zz,.0019,.0015,'y',0x9aa0a2,'celik',8,pah=0) for i in range(n)]
        s.kutu(x+.008,x+.05,y-.0765,y-.0748,z-.012,z+.012,0x0f7f86,'plastik',pah=.001); [s.sil(x+.062+i*.01,y-.0765,z+.006,.0018,.0015,'y',c,'isikli',8,pah=0) for i,c in enumerate((0x2cff62,0x331414,0x33290c))]; s.kutu(x+.10,x+.116,y-.077,y-.066,z-.008,z+.006,0x1a1d1f,'plastik',pah=.001)
        s.meta['nokta'].update({ad:[round(float(v),4) for v in s.dunya((x+.09,y-.076,z))]+[0]} if ad else {}); return s
    def surucu(s,x,y,z,w=.13,h=.26,ad=None,renk=0x3a3f43): # hız kontrol cihazı (VFD)
        s.kutu(x,x+w,y-.16,y-.004,z,z+h,renk,'plastik',pah=.004); s.kutu(x+w*.18,x+w*.82,y-.168,y-.159,z+h*.48,z+h*.92,0x17191b,'plastik',pah=.003); s.kutu(x+w*.24,x+w*.76,y-.1695,y-.1675,z+h*.74,z+h*.88,0x0c2f1a,'isikli2',pah=0); [s.buton2(x+w*(.3+.2*(i%3)),y-.168,z+h*(.66-.075*(i//3)),[0x2a9a48,0xb3241c,0x8a9094][i%3],.0055) for i in range(6)]; [s.kutu(x+w*.1,x+w*.9,y-.161,y-.159,z+h*(.05+.03*i),z+h*(.062+.03*i),'siyah','plastik',pah=0) for i in range(9)]; s.meta['nokta'].update({ad:[round(float(v),4) for v in s.dunya((x+w/2,y-.168,z+h*.8))]+[0]} if ad else {}); return s
    def tel(s,P,renk=0x1a1a1c,r=.0014): return s.boru(P,r,renk,'plastik',5,don=.012,kap=False)
    def etk(s,i,x,y,z,w,h=None,yon=0): # etiket levhası, yüzü -y (merkez)
        h=h or w; s.it((x,y,z),(0,0,yon)); s.kutu(-w/2-.004,w/2+.004,.0,.004,-h/2-.004,h/2+.004,'gri','boya',pah=.001); s.yuzey((-w/2,-.001,-h/2),(w,0,0),(0,0,h),0xffffff,'etiket',E(i)); s.cek(); return s
    def etk2(s,i,x,y,z,w,yon=0): # 2 hücre geniş tabela, iki yüzlü
        a,b,c,d_=E(i); c=((i%8)+2)/8-.002; s.it((x,y,z),(0,0,yon)); s.kutu(-w/2,w/2,-.006,.006,-w/4,w/4,'gri','boya',pah=.002)
        for q in(0,pi): s.it((0,0,0),(0,0,q)); s.yuzey((-w/2+.01,-.0075,-w/4+.01),(w-.02,0,0),(0,0,w/2-.02),0xffffff,'etiket',(a,b,c,d_)); s.cek()
        s.cek(); return s
    def ekr(s,i,x,y,z,w,h,yon=0): s.it((x,y,z),(0,0,yon)); s.yuzey((-w/2,0,-h/2),(w,0,0),(0,0,h),0xffffff,'ekran',EK(i)); s.cek(); return s
    def film(s,ad,R,kes,y,w): # kes: [(ruloNo,asama)...] o rulodan itibaren asama
        P,Kk=filmyolu(R); M,T=s.st[-1]; seg=[]; cur=None; a=kes[0][1]; kd=dict(kes)
        for (px,pz),kk in zip(P,Kk):
            n=max([q for q in kd if q<=kk]); st=kd[n]; g=T+M@np.array([px,y,pz])
            if cur is None or cur[0]!=st:
                if cur: cur[1]+= [round(float(g[0]),4),round(float(g[2]),4)]
                cur=[st,[]]; seg.append(cur)
            cur[1]+=[round(float(g[0]),4),round(float(g[2]),4)]
        s.meta['film'].append(dict(ad=ad,y=round(float((T+M@np.array([0,y,0]))[1]),4),w=w,seg=seg)); return s
class Yapi3(Yapi2):
    # ---- konveyörler ----
    def bantk(s,ad,x0,x1,y,z,w=.4,r=.045,renk='siyah',sensor=(),kilavuz=True,ayak=True,motor=1,ip=True,yan='celik',hiz=.4,mal='bant'): # lastik/PVC bantlı konveyör, +x yönünde
        L=x1-x0; a,b=x0+r,x1-r; P=[]; n=10
        for i in range(n+1): t=-pi/2+pi*i/n; P.append((b+r*math.cos(t),z-r+r*math.sin(t)))
        for i in range(n+1): t=pi/2+pi*i/n; P.append((a+r*math.cos(t),z-r+r*math.sin(t)))
        P.append(P[0]); V=[];N=[];U=[];F=[]; l=0
        for i,p in enumerate(P):
            q0,q1=P[max(i-1,0)],P[min(i+1,len(P)-1)]; 
            if 0<i<=n: c=(b,z-r)
            elif i>n and i<=2*n+1: c=(a,z-r)
            else: c=(b,z-r)
            nn=np.array([p[0]-c[0],0,p[1]-c[1]])/r; 
            if i: l+=math.hypot(p[0]-P[i-1][0],p[1]-P[i-1][1])
            for q in(-w/2,w/2): V.append((p[0],y+q,p[1]));N.append(nn);U.append((l,q+w/2))
        for i in range(len(P)-1): k=2*i; F+=[(k,k+1,k+3),(k,k+3,k+2)]
        t=np.cross(np.array(V[1])-V[0],np.array(V[3])-V[0]); F=F if np.dot(t,N[0])>0 else [(a_,c_,b_) for a_,b_,c_ in F]; eski=s.cur; s.grup('bant_'+ad,(x0,y,z),dict(hiz=hiz)); s.ekle(mal,V,N,U,F,C(renk)); s.cur=eski
        for sg in(-1,1): # yan profil + yataklar + gergi vidası
            q=y+sg*(w/2+.022); s.kutu(a-.02,b+.02,q-.018,q+.018,z-r-.055,z-r+.05,yan,'celik',pah=.004); s.kutu(a,b,q+sg*.0185-.001,q+sg*.0185+.001,z-r-.02,z-r+.02,'koyu','plastik',pah=0)
            s.sil(b,q,z-r,.032,.05,'y','koyu','boya',16,ort=True); s.sil(a-.01,q,z-r,.032,.05,'y','koyu','boya',16,ort=True); s.sil(a-.07,q,z-r,.006,.12,'x','celik','celik',8,ort=True); s.kutu(a-.135,a-.12,q-.02,q+.02,z-r-.025,z-r+.025,'galvaniz','celik',pah=.002); s.civata(a-.142,q,z-r,.011,'x')
            if kilavuz: s.sil(a,q+sg*.0,z+.07,.0075,L-2*r,'x','krom','krom',10); [ (s.boru([(xx,q+sg*.05,z-r),(xx,q+sg*.05,z+.07),(xx,q,z+.07)],.0055,'krom','krom',7),s.sil(xx,q+sg*.05,z-r+.02,.012,.02,'z','siyah','plastik',10)) for xx in np.linspace(a+.12,b-.12,max(2,int(L/.7)))]
        for i in range(max(1,int(L/.9))): s.sil(a+(i+.5)*(L-2*r)/max(1,int(L/.9)),y-w/2,z-2*r-.02,.018,w,'y','celik','celik',12) # alt dönüş ruloları
        if ayak:
            m=max(2,round(L/1.6)+1)
            for i in range(m):
                xx=a+.15+(L-2*r-.3)*i/(m-1)
                for sg in(-1,1): q=y+sg*(w/2+.022); s.kutu(xx-.022,xx+.022,q-.022,q+.022,.06,z-r-.05,yan,'celik',pah=.004); s.sil(xx,q,.012,.008,.06,'z','celik','celik',8); s.sil(xx,q,0,.035,.014,'z','siyah','plastik',14)
                s.kutu(xx-.018,xx+.018,y-w/2,y+w/2,.22,.26,yan,'celik',pah=.003)
        if motor: # alttan/yandan redüktörlü tahrik
            q=y+motor*(w/2+.045); s.k(b,q+motor*.05,z-r-.06,.11,.09,.13,'mavi',pah=.012); s.sil(b,q+motor*.0,z-r,.045,.02,'y','mavi','boya',18,ort=True); s.motor(b,q+motor*.05,z-r-.36,.17,'x',renk='mavi') if False else (s.sil(b,q+motor*.05,z-r-.27,.055,.21,'z','mavi','boya',20),[s.it((b,q+motor*.05,0),(0,0,2*pi*i/14)).kutu(.05,.064,-.0018,.0018,z-r-.25,z-r-.08,'mavi',pah=0).cek() for i in range(14)],s.sil(b,q+motor*.05,z-r-.30,.05,.03,'z','koyu','plastik',18),s.k(b+.075,q+motor*.05,z-r-.2,.05,.08,.08,'mavi',pah=.006),s.kablo([(b+.09,q+motor*.05,z-r-.2),(b+.10,q+motor*.05,z-r-.45),(b-.3,q+motor*.05,.05)],.006))
        for i,xx in enumerate(sensor): s.k(xx,y-w/2-.085,z-r-.02,.03,.012,.16,'galvaniz','celik'); s.fotosel(xx,y-w/2-.07,z+.055,yon=-pi/2); s.k(xx,y+w/2+.062,z+.03,.05,.008,.05,0xd8dce0,'cam2'); s.k(xx,y+w/2+.07,z-r-.02,.03,.008,.12,'galvaniz','celik')
        if ip and L>2.5: # acil stop ipi
            q=y-w/2-.11; s.boru([(a+.1,q,z-.02),(b-.25,q,z-.02)],.0025,'kirmizi','plastik',5); s.kutu(b-.25,b-.15,q-.03,q+.03,z-.06,z+.02,'sari','boya',pah=.006); s.sil(b-.2,q-.03,z-.02,.014,.02,'y','kirmizi','plastik',14); [s.sil(xx,q,z-.02,.008,.012,'x','celik','celik',8) for xx in np.arange(a+.6,b-.4,1.2)]
        s.meta.setdefault('bant',{})[ad]=[round(float(v),3) for v in(*s.dunya((x0,y,z)),*s.dunya((x1,y,z)))]+[w,hiz]; s.kat((x0+x1)/2,y,L+.2,w+.25,0,z); return s
    def rulok(s,x0,x1,y,z,w=1.2,r=.04,adim=.12,renk='sari',tahrik=True): # rulolu konveyör (palet)
        n=int((x1-x0)/adim)
        for sg in(-1,1): q=y+sg*(w/2+.03); s.kutu(x0,x1,q-.025,q+.025,z-.13,z+.02,renk,pah=.005); [s.civata(x0+(i+.5)*adim,q+sg*.025,z-r,.009,'y') for i in range(n)]
        for i in range(n): s.merdane(x0+(i+.5)*adim,y,z-r,r,w-.02,'celik',-1,False,.012)
        for xx in np.arange(x0+.2,x1,1.4):
            for sg in(-1,1): s.kutu(xx-.035,xx+.035,y+sg*(w/2+.03)-.03,y+sg*(w/2+.03)+.03,0,z-.13,renk,pah=.004); s.kutu(xx-.08,xx+.08,y+sg*(w/2+.03)-.06,y+sg*(w/2+.03)+.06,0,.01,renk)
        if tahrik: q=y+w/2+.12; s.kutu(x0+.05,x1-.05,q-.035,q+.045,z-.12,z-.0,0xd8a40a,pah=.01); s.motor((x0+x1)/2,q+.06,z-.42,.24,'-x')
        s.kat((x0+x1)/2,y,x1-x0,w+.25,0,z); return s
class Yapi4(Yapi3):
    def yolnrm(s,P):
        P=np.array(P,float); T=np.zeros_like(P); T[1:-1]=P[2:]-P[:-2]; T[0]=P[1]-P[0]; T[-1]=P[-1]-P[-2]; T/=np.linalg.norm(T,axis=1,keepdims=True); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); return P,np.stack([-T[:,1],T[:,0]],1),L # sol normal
    def serit(s,P,a,b,z,renk,mal='boya',alt=False): # yatay şerit: merkez çizgiden a..b ötelemesi
        P,N,L=s.yolnrm(P); V=[];U=[];F=[]
        for p,n,l in zip(P,N,L): V+=[(*(p+n*a),z),(*(p+n*b),z)]; U+=[(l,0),(l,b-a)]
        for i in range(len(P)-1): k=2*i; F+=[(k,k+2,k+3),(k,k+3,k+1)] if (b>a)!=alt else [(k,k+3,k+2),(k,k+1,k+3)]
        return s.ekle(mal,V,[(0,0,-1 if alt else 1)]*len(V),U,F,C(renk))
    def perde(s,P,a,z0,z1,renk,mal='celik',yon=1): # dikey şerit (a ötelemesinde), yüzü normal*yon
        P,N,L=s.yolnrm(P); V=[];U=[];F=[];Nn=[]
        for p,n,l in zip(P,N,L): V+=[(*(p+n*a),z0),(*(p+n*a),z1)]; U+=[(l,z0),(l,z1)]; Nn+=[(n[0]*yon,n[1]*yon,0)]*2
        for i in range(len(P)-1): k=2*i; F+=[(k,k+1,k+3),(k,k+3,k+2)] if yon>0 else [(k,k+3,k+1),(k,k+2,k+3)]
        return s.ekle(mal,V,Nn,U,F,C(renk))
    def boruy(s,P,a,z,r,renk='krom',mal='krom',seg=8): P,N,L=s.yolnrm(P); s.boru([(*(p+n*a),z) for p,n in zip(P,N)],r,renk,mal,seg,don=.001); return s
    def zincirk(s,ad,P,z=1.05,w=.0825,hiz=1.26,kilavuz=.040,yuk=(.05,.13),ayak=1.6,motor='son',sensor=(),yan=0xc7cccf): # plastik baklalı zincir konveyör (şişe hattı)
        P=[tuple(p) for p in P]; h=w/2; eski=s.cur; s.grup('bant_'+ad,(P[0][0],P[0][1],z),dict(hiz=hiz)); s.serit(P,-h,h,z,0xe9ebe8,'bakla'); s.cur=eski
        for sg in(-1,1):
            q=h+.006; s.perde(P,sg*q,z-.075,z-.004,yan,'celik',sg); s.perde(P,sg*(q-.004),z-.075,z-.004,yan,'celik',-sg); s.serit(P,sg*(q-.004),sg*q,z-.004,yan,'celik') if sg>0 else s.serit(P,-q,-(q-.004),z-.004,yan,'celik')
            for zz in yuk: s.boruy(P,sg*(kilavuz+.007),z+zz,.0065)
        s.serit(P,-h-.006,h+.006,z-.075,0x9aa1a5,'celik',alt=True)
        Pn,N,L=s.yolnrm(P); n=max(2,int(L[-1]/ayak)+1)
        def at(l): i=min(np.searchsorted(L,l),len(L)-1); i=max(i,1); t=(l-L[i-1])/max(L[i]-L[i-1],1e-6); return Pn[i-1]*(1-t)+Pn[i]*t,N[i]
        for k in range(n):
            p,nn=at(.25+(L[-1]-.5)*k/(n-1)); a=math.atan2(nn[1],nn[0]); s.it((*p,0),(0,0,a)); [s.sil(q,0,.05,.024,z-.13,'z','krom','celik',12) for q in(-.11,.11)]; [s.sil(q,0,0,.035,.05,'z','siyah','plastik',12,r2=.022) for q in(-.11,.11)]; s.kutu(-.13,.13,-.02,.02,z-.10,z-.075,'krom','celik',pah=.003); s.boru([(-.11,0,.28),(.11,0,.28)],.014,'krom','celik',8)
            for sg in(-1,1): s.boru([(sg*(h+.012),0,z-.04),(sg*(h+.075),0,z-.04),(sg*(h+.075),0,z+max(yuk)+.02)],.007,'krom','krom',7); [s.boru([(sg*(h+.075),0,z+zz),(sg*(kilavuz+.007),0,z+zz)],.005,'krom','krom',6) for zz in yuk]; s.k(sg*(h+.075),0,z+max(yuk)-.01,.022,.022,.03,'siyah','plastik')
            s.cek()
        for l in range(int(L[-1]/1.2)): p,nn=at(.6+l*1.2); s.kat(p[0],p[1],.35,.35,0,z+.12) if False else None
        # çarpışma: yol boyunca kutular
        m=max(1,int(L[-1]/.9))
        for k in range(m): p0,_=at(L[-1]*k/m); p1,_=at(L[-1]*(k+1)/m); s.kat((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,abs(p1[0]-p0[0])+.24,abs(p1[1]-p0[1])+.24,0,z+.1)
        for l in sensor: p,nn=at(l); a=math.atan2(nn[1],nn[0])-pi/2; s.it((*p,0),(0,0,a)); s.k(0,-h-.09,z-.06,.03,.012,.22,'krom','celik'); s.fotosel(0,-h-.065,z+.10,yon=-pi/2); s.k(0,h+.075,z+.06,.05,.008,.06,0xd8dce0,'cam2'); s.k(0,h+.085,z-.06,.03,.008,.15,'krom','celik'); s.cek()
        if motor:
            p,nn=at(L[-1]-.12 if motor=='son' else .12); a=math.atan2(nn[1],nn[0]); s.it((*p,0),(0,0,a)); s.k(-h-.09,0,z-.14,.13,.12,.13,0x1f4f8f,pah=.014); s.sil(-h-.16,0,z-.075,.052,.20,'-x' if False else 'x',0x1f4f8f,'boya',18) if False else s.sil(-h-.32,0,z-.075,.052,.18,'x',0x1f4f8f,'boya',18); s.sil(-h-.35,0,z-.075,.046,.03,'x','koyu','plastik',16); s.k(-h-.23,0,z-.03,.08,.07,.05,0x1f4f8f,pah=.006); s.kablo([(-h-.23,.03,z-.0),(-h-.25,.09,z-.2),(-h-.2,.09,.1)],.006); s.cek()
        return s
    def tank(s,x,y,r=.8,h=3.2,z0=.7,renk=0xc9cdd0,mal='krom',ad=None): # paslanmaz tank
        s.torna(x,y,z0,[(0,-.18),(r*.35,-.16),(r*.98,.08),(r,.14),(r,h-.14),(r*.98,h-.08),(r*.35,h+.16),(0,h+.18)],'z',renk,mal,40); [s.torna(x,y,z0+q*h,[(r,-.012),(r+.012,-.006),(r+.012,.006),(r,.012)],'z',renk,mal,40) for q in(.08,.5,.92)]
        for k in range(3): a=2*pi*k/3+.5; q=(x+math.cos(a)*r*.8,y+math.sin(a)*r*.8); s.sil(*q,0,.045,z0+.02,'z','krom','celik',14); s.sil(*q,0,.08,.02,'z','krom','celik',14)
        s.sil(x,y,z0+h+.12,.24,.12,'z',renk,mal,24); s.motor(x,y,z0+h+.24,.26,'x') if False else s.sil(x,y,z0+h+.24,.085,.32,'z',0x1f4f8f,'boya',20); s.manometre(x,y-r-.05,z0+h*.55); s.kutu(x-.02,x+.02,y-r-.045,y-r-.03,z0+.3,z0+h-.3,0xbfe3f0,'cam2'); s.kat(x,y,r*2,r*2,0,z0+h+.4)
        if ad is not None: s.etk(ad,x+r*.5,y-r*.88-.03,z0+h*.62,.34,yon=.5)
        return s
    def pompa(s,x,y,z=0,b=.36,yon=0,renk=0x1b5f9c): # santrifüj pompa + motor
        s.it((x,y,z),(0,0,yon)); s.kutu(-.75,.55,-.24,.24,0,.10,'koyu'); s.motor(-.30,0,.10,b,'x',renk=renk); h=.10+b*.30*1.32; s.sil(.02,0,h,.055,.16,'x','sari','boya',16); s.torna(.18,0,h,[(0,0),(.13,0),(.19,.03),(.20,.10),(.17,.15),(.09,.17),(.09,.24),(0,.24)],'x',renk,'boya',30); s.sil(.285,0,h+.10,.055,.30,'z',renk,'boya',18); s.flans(.285,0,h+.42,.05,'z',renk); s.flans(.43,0,h,.06,'x',renk); s.kat(-.1,0,1.3,.5,0,.7); s.cek(); return s
