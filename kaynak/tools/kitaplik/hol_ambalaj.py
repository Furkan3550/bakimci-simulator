# AMBALAJ FABRİKASI: tifdruk baskı hattı, dilimleme, laminasyon, bakım atölyesi, bobin deposu
import sys; sys.path.insert(0,'/home/claude/assets/work'); from hol import *
MUR=[0xf2f2ee,0xf0b010,0xe8690c,0xae1016,0x6a3a18,0x101012] # mürekkepler: beyaz, sarı, turuncu, kırmızı, kahve, siyah
W,D,H,HM=64,38,8.0,9.7
GOV=0xd4d5d0; KIR=0xb21d1d; FUM=0x26292d; NU=8
MUR=MUR+[0xcfd3cc,0xe6dfc2]
def bobinaci(y,x,yc,z=1.35,kol=.85,g=1.1,sar=False,ad='ac',calisan=1,bekleyen=.46,tur='bobinS',r=.43,isikperde=-1):
    """çift istasyonlu taret (açıcı/sarıcı); calisan=+1 sağdaki istasyon"""
    f=g/2+.24
    for s in(-1,1):
        q=yc+s*(f+.16); y.lev([(x-.62,0),(x+.62,0),(x+.62,.12),(x+.30,z-.25),(x+.30,z+.28),(x+.18,z+.40),(x-.18,z+.40),(x-.30,z+.28),(x-.30,z-.25),(x-.62,.12)],q-.06,q+.06,GOV,pah=.012); y.kutu(x-.7,x+.7,q-.12,q+.12,0,.05,'koyu'); y.sil(x,q,z,.24,.16,'y','mavi','boya',30,ort=True); [y.civata(x+math.cos(a)*.19,q-.085*1,z+math.sin(a)*.19,.012,'y') for a in np.arange(0,6.2,pi/4)]
    y.boru([(x-.0,yc-f-.1,.3),(x,yc+f+.1,.3)],.06,GOV,'boya',12)
    y.motor(x-.1,yc+f+.52,.02,.36,'-y'); y.k(x,yc+f+.36,.35,.5,.22,z-.1,'gri',pah=.02); y.reduktor(x-.1,yc+f+.30,.02,.30,'-y')
    y.grup('taret_'+ad,(x,yc,z),dict(tip='taret'))
    for s in(-1,1):
        q=yc+s*f; y.sil(x,q,z,kol+.24,.07,'y',0xc6c9c8,'boya',56,ort=True); y.sil(x,q+s*.045,z,.30,.03,'y','gri','boya',36,ort=True); y.torna(x,q-s*.036,z,[(kol+.20,-.004),(kol+.245,-.004),(kol+.245,.004),(kol+.20,.004)],'y','gri','boya',56)
        for t in np.arange(0,2*pi,pi/8): y.civata(x+math.cos(t)*(kol+.17),q-.037-.008,z+math.sin(t)*(kol+.17),.010,'y'); y.civata(x+math.cos(t)*(kol+.17),q+.037,z+math.sin(t)*(kol+.17),.010,'y')
        for e in(-1,1): y.sil(x+e*kol,q,z,.115,.15,'y','koyu','boya',26,ort=True); y.torna(x+e*kol,q-s*.075,z,[(0,-.0),(.075,0),(.075,.03),(.05,.09),(.02,.12),(0,.12)] if s<0 else [(0,-.12),(.02,-.12),(.05,-.09),(.075,-.03),(.075,0),(0,0)],'y','celik','celik',22); [y.civata(x+e*kol+math.cos(t)*.095,q-.078-.008,z+math.sin(t)*.095,.007,'y') for t in np.arange(0,6.2,pi/3)]
    y.boru([(x,yc-f,z),(x,yc+f,z)],.085,'celik','celik',18); y.ana()
    y.merdane(x+calisan*kol,yc,z,r,g,tur,-1 if not sar else -1,False,.03)
    if bekleyen: y.merdane(x-calisan*kol,yc,z,bekleyen,g,'bobinS' if not sar else 'karton',0,False,.03)
    if isikperde: # ışık perdesi direkleri
        q=yc+isikperde*(f+.85); 
        for xx in(x-1.35,x+1.35): y.kutu(xx-.03,xx+.03,q-.035,q+.035,.12,1.75,'sari',pah=.006); y.kutu(xx-.032 if xx>x else xx+.028,xx-.028 if xx>x else xx+.032,q-.012,q+.012,.2,1.7,0x3a0d0d,'cam2',pah=0); y.k(xx,q,0,.16,.16,.012,'koyu'); y.sil(xx,q,1.75,.012,.02,'z',0x30ff60,'isikli',10)
    y.kat(x,yc,2.2,2*f+.5,0,z+.4)
def unite(y,xu,yc,i): # tek baskı ünitesi; geometri yalnız ilkinde, veri her birinde
    U=lambda q:xu+q; g=1.12; fr=.80
    if i==0: y.grup('unite',(xu,yc,0))
    def BB(q): y.bos=bool(q) and i>0; y.cur='unite' if q else 'sabit' # 1: ortak parça (yalnız ilkinde), 0: üniteye özel
    BB(1)
    # --- gövde ---
    for s in(-1,1):
        q=yc+s*fr
        if s>0: y.lev([(U(.12),0),(U(2.2),0),(U(2.2),.2),(U(1.75),.32),(U(1.75),1.9),(U(1.55),2.05),(U(.25),2.05),(U(.12),1.9)],q-.045,q+.045,GOV,pah=.012)
        else: # operatör tarafı açık çerçeve
            y.lev([(U(.12),0),(U(1.75),0),(U(1.75),.30),(U(.12),.30)],q-.045,q+.045,GOV,pah=.012); y.lev([(U(.12),1.62),(U(1.75),1.62),(U(1.75),1.9),(U(1.55),2.05),(U(.25),2.05),(U(.12),1.9)],q-.045,q+.045,GOV,pah=.012); y.kutu(U(.12),U(.36),q-.045,q+.045,.29,1.63,GOV,pah=.01); y.kutu(U(1.48),U(1.75),q-.045,q+.045,.29,1.63,GOV,pah=.01)
        y.kutu(U(1.18),U(1.30),q-.05,q+.05,2.04,3.95,GOV,pah=.01); y.kutu(U(2.06),U(2.18),q-.05,q+.05,.0,3.95,GOV,pah=.01); y.kutu(U(1.18),U(2.18),q-.05,q+.05,3.86,3.98,GOV,pah=.01); y.kutu(U(.05),U(2.25),q-.09,q+.09,0,.04,'koyu')
    for xx,z in((.24,.16),(1.62,.16),(.24,1.94),(1.62,1.94),(1.24,3.92),(2.12,3.92),(2.12,2.05)): y.kutu(U(xx)-.05,U(xx)+.05,yc-fr,yc+fr,z-.06,z+.06,GOV,pah=.008)
    # --- gravür silindiri, tekne, rakle, baskı merdanesi ---
    cx,cz,rg,rb=U(1.0),.80,.16,.08; y.merdane(cx,yc,cz,rg,1.24,'gravur%d'%i,-1,False,.04); y.merdane(cx,yc,cz+rg+rb+.001,rb,g+.02,'epdm',1,False,.03)
    for s in(-1,1):
        y.torna(cx,yc+s*.62,cz,[(0,0),(.155,0),(.10,.05),(.055,.07),(.055,.17),(0,.17)] if s>0 else [(0,-.17),(.055,-.17),(.055,-.07),(.10,-.05),(.155,0),(0,0)],'y','celik','celik',28); q=yc+s*fr; y.kutu(cx-.13,cx+.13,q-.075,q+.075,cz-.14,cz+.14,'koyu',pah=.02); y.sil(cx,q-s*0,cz,.10,.17,'y','gri','boya',26,ort=True); [y.civata(cx+math.cos(a)*.082,q-.088,cz+math.sin(a)*.082,.008,'y') for a in np.arange(.4,6.5,pi/3)]
        # baskı merdanesi askı kolu + pnömatik silindir
        zz=cz+rg+rb; q=yc+s*.66; y.lev([(cx-.07,zz-.07),(cx+.07,zz-.07),(U(1.40),1.18),(U(1.44),1.30),(U(1.34),1.36),(cx+.02,zz+.09),(cx-.06,zz+.07)],q-.02,q+.02,'mavi',pah=.006); y.sil(U(1.39),q,1.27,.035,.09,'y','koyu','boya',16,ort=True); y.silindir(cx,q,1.80,.028,.16,.55,'-z')
    y.boru([(U(1.39),yc-.72,1.27),(U(1.39),yc+.72,1.27)],.028,'celik','celik',14)
    y.lev([(cx-.27,cz-.03),(cx-.25,cz-.03),(cx-.20,cz-.22),(cx-.08,cz-.28),(cx+.08,cz-.28),(cx+.20,cz-.22),(cx+.25,cz-.03),(cx+.27,cz-.03),(cx+.215,cz-.235),(cx+.09,cz-.30),(cx-.09,cz-.30),(cx-.215,cz-.235)],yc-.66,yc+.66,'krom','celik',pah=.001)
    for s in(-1,1): y.lev([(cx-.26,cz-.03),(cx-.21,cz-.23),(cx-.085,cz-.295),(cx+.085,cz-.295),(cx+.21,cz-.23),(cx+.26,cz-.03),(cx+.14,cz-.03),(cx+.05,cz-.10),(cx-.05,cz-.10),(cx-.14,cz-.03)],yc+s*.665-.004,yc+s*.665+.004,'krom','celik',pah=.001)
    y.kutu(cx-.30,cx+.30,yc-.70,yc+.70,.30,.335,'gri'); [y.kutu(cx+a-.02,cx+a+.02,yc+b-.02,yc+b+.02,.335,cz-.29,'gri') for a in(-.15,.15) for b in(-.5,.5)]; [y.sil(cx+a,yc+b,.30,.035,.03,'y','koyu','plastik',14,ort=True) for a in(-.24,.24) for b in(-.6,.6)]
    # rakle: çelik bıçak + tutucu + mil + ayar volanları
    A=math.radians(150); bx,bz=cx+rg*math.cos(A),cz+rg*math.sin(A); y.lev([(bx,bz),(bx+.002,bz+.004),(bx-.095,bz+.062),(bx-.098,bz+.058)],yc-.64,yc+.64,'krom','krom',pah=.0003); y.lev([(bx-.075,bz+.04),(bx-.20,bz+.115),(bx-.215,bz+.09),(bx-.09,bz+.02)],yc-.65,yc+.65,0x9aa1a5,'celik',pah=.004); y.lev([(bx-.085,bz+.055),(bx-.195,bz+.122),(bx-.185,bz+.14),(bx-.075,bz+.072)],yc-.65,yc+.65,'mavi','boya',pah=.004); [y.civata(bx-.135,yc+q,bz+.105,.007,'z') for q in np.linspace(-.58,.58,9)]
    y.boru([(bx-.205,yc-.76,bz+.10),(bx-.205,yc+.76,bz+.10)],.022,'celik','celik',14); y.sil(bx-.205,yc-.90,bz+.10,.015,.14,'y','celik','celik',10); T=[(bx-.205+math.cos(t)*.07,yc-.90,bz+.10+math.sin(t)*.07) for t in np.linspace(0,2*pi,21)]; y.boru(T,.008,'siyah','plastik',7,don=.002,kap=False); [y.boru([(bx-.205,yc-.90,bz+.10),(bx-.205+math.cos(t)*.07,yc-.90,bz+.10+math.sin(t)*.07)],.005,'siyah','plastik',6) for t in(0,2.1,4.2)]; y.silindir(bx-.26,yc+.70,bz-.32,.02,.1,.5,'z')
    # ESA (elektrostatik) çubuğu
    y.kutu(cx-.17,cx-.13,yc-.56,yc+.56,cz+rg+rb+.12,cz+rg+rb+.16,0xe7e2cf,'plastik'); y.kablo([(cx-.15,yc+.56,cz+rg+rb+.14),(cx-.15,yc+.74,cz+rg+rb+.2),(cx-.2,yc+.80,1.7)],.005,'turuncu')
    # --- rulolar ---
    R=[(.0,1.30,.045,1),(.22,1.75,.045,-1),(.45,1.32,.045,1),(1.0,1.041,.08,1),(1.50,1.72,.04,1),(1.60,2.12,.035,1),(1.62,2.55,.035,1),(1.57,2.98,.035,1),(1.45,3.38,.035,1),(1.66,3.72,.12,-1),(2.16,3.55,.045,-1)]
    for k,(a,b,r,s) in enumerate(R):
        if k!=3: y.merdane(U(a),yc,b,r,g,'krom' if k==9 else 'aluminyum',s,True,.016)
    BB(1)
    y.kutu(U(-.03),U(.14),yc-fr-.02,yc-fr+.06,1.24,1.36,'gri'); y.kutu(U(-.03),U(.14),yc+fr-.06,yc+fr+.02,1.24,1.36,'gri')
    for s in(-1,1): q=yc+s*(fr-.02); y.kutu(U(.19),U(.25),q-.02,q+.02,1.45,2.0,'celik','celik'); y.sil(U(.22),q+s*.0,1.47,.012,.5,'z','krom','krom',10); y.kutu(U(1.45),U(1.72),q-.02,q+.02,1.66,1.76,'gri'); y.kutu(U(1.40),U(1.70),q-.02,q+.02,3.33,3.43,'gri'); y.kutu(U(2.08),U(2.24),q-.02,q+.02,3.49,3.60,'gri'); y.sil(U(1.66),q,3.72,.07,.09,'y','koyu','boya',20,ort=True)
    y.k(U(.22),yc+fr+.09,1.55,.11,.12,.14,'siyah',pah=.01); y.sil(U(.22),yc+fr+.09,1.69,.045,.16,'z','siyah','boya',18) # kompansatör servosu
    y.boru([(U(1.66),yc+.86,3.72),(U(1.66),yc+.98,3.72),(U(1.80),yc+.98,3.55),(U(1.80),yc+.98,2.3)],.02,0x1f5a9a,'boya',10); y.boru([(U(1.66),yc+.90,3.76),(U(1.60),yc+1.04,3.76),(U(1.72),yc+1.04,3.5),(U(1.72),yc+1.04,2.3)],.02,0xa02a20,'boya',10)
    # --- kurutma tüneli ---
    y.lev([(U(1.12),1.86),(U(1.40),1.70),(U(1.53),2.12),(U(1.55),2.55),(U(1.50),2.98),(U(1.38),3.42),(U(1.05),3.36),(U(1.02),2.4)],yc-.70,yc+.70,0xb9bfc2,'celik',pah=.012)
    y.lev([(U(1.70),1.72),(U(2.02),1.66),(U(2.055),2.5),(U(2.0),3.32),(U(1.64),3.40),(U(1.70),2.98),(U(1.745),2.55),(U(1.725),2.12)],yc-.70,yc+.70,0xb9bfc2,'celik',pah=.012)
    y.lev([(U(1.30),1.98),(U(1.95),1.93),(U(1.99),2.5),(U(1.93),3.18),(U(1.32),3.22),(U(1.30),2.5)],yc-.735,yc-.71,0xd8dcde,'boya',pah=.006); y.kutu(U(1.44),U(1.84),yc-.739,yc-.734,2.25,2.92,'koyu','plastik',pah=.004); y.yuzey((U(1.47),yc-.7395,2.28),(.34,0,0),(0,0,.61),0x9fb4bc,'cam2'); [y.boru([(U(1.36),yc-.74,z),(U(1.36),yc-.79,z),(U(1.36),yc-.79,z+.13),(U(1.36),yc-.74,z+.13)],.008,'siyah','plastik',7) for z in(2.12,2.88)]
    y.kutu(U(1.98),U(2.05),yc-.55,yc+.55,1.9,3.2,'gri','celik',pah=.01); y.sil(U(1.90),yc-.80,3.05,.007,.08,'y','celik','celik',8); y.k(U(1.90),yc-.83,3.02,.05,.05,.06,'mavi',pah=.006); y.kablo([(U(1.90),yc-.83,3.02),(U(2.0),yc-.86,2.8),(U(2.12),yc-.86,2.0)],.004); y.etk(6,U(1.64),yc-.742,3.06,.16)
    # fan, ısıtıcı, kanallar
    y.k(U(1.05),yc+.25,3.98,.86,.95,.12,'gri'); y.k(U(1.05),yc+.20,4.10,.62,.75,.55,0xc6cbcd,'boya',pah=.02); y.sil(U(1.05),yc-.20,4.40,.24,.16,'y','mavi','boya',30); y.motor(U(1.05),yc-.38,4.16,.26,'y') ; y.boru([(U(1.55),yc+.35,3.38),(U(1.55),yc+.45,3.95),(U(1.38),yc+.45,4.30)],.13,'galvaniz','galvaniz',20); y.boru([(U(1.05),yc+.35,4.62),(U(1.05),yc+.35,5.0),(U(1.05),yc+.95,5.25)],.14,'galvaniz','galvaniz',20); y.boru([(U(2.0),yc+.60,2.4),(U(2.02),yc+1.1,2.4),(U(1.9),yc+1.12,3.6),(U(1.4),yc+.62,4.3)],.11,'galvaniz','galvaniz',18); y.sil(U(1.55),yc+.40,3.62,.145,.05,'z','galvaniz','galvaniz',20)
    # tahrik: servo + koruma
    y.k(cx,yc+fr+.18,cz-.17,.36,.26,.34,'gri',pah=.02); y.sil(cx,yc+fr+.31,cz,.105,.34,'y','siyah','boya',26); y.k(cx,yc+fr+.55,cz+.10,.12,.14,.07,'siyah',pah=.01); y.boru([(cx,yc+fr+.55,cz+.17),(cx,yc+fr+.55,1.5),(cx,yc+fr+.4,2.1)],.011,'turuncu','plastik',8); y.boru([(cx+.03,yc+fr+.50,cz+.17),(cx+.05,yc+fr+.5,1.5),(cx+.05,yc+fr+.4,2.1)],.007,'yesil','plastik',8)
    # operatör kolonu: kırmızı panel, HMI, butonlar, numara
    f0=yc-fr-.34; y.kutu(U(1.77),U(2.13),f0,yc-fr-.05,.0,2.04,GOV,pah=.012); y.kutu(U(1.75),U(2.15),f0-.015,yc-fr-.05,0,.05,'koyu'); y.kutu(U(1.79),U(2.11),f0-.012,f0,.56,1.16,KIR,pah=.006); [y.boru([(U(q),f0-.012,.78),(U(q),f0-.05,.78),(U(q),f0-.05,.96),(U(q),f0-.012,.96)],.008,'siyah','plastik',8) for q in(1.835,)]; y.kutu(U(1.79),U(2.11),f0-.006,f0,.12,.52,'gri',pah=.004); [y.kutu(U(1.83),U(2.07),f0-.010,f0-.006,.18+k*.05,.20+k*.05,'koyu','plastik',pah=0) for k in range(6)]
    y.kutu(U(1.82),U(2.08),f0-.010,f0,1.36,1.60,'siyah','plastik',pah=.004); y.yuzey((U(1.84),f0-.0115,1.39),(.22,0,0),(0,0,.17),0xffffff,'ekran',(0,.25,.5,0)); [y.buton(U(1.83+.06*k),f0,1.27,c,k%2==0) for k,c in enumerate((0x1f9a3c,0xe8e8e4,0x1a4fa8,0xe0a010,0xc01a14))]; y.acil(U(1.95),f0,1.72); [y.sil(U(1.84+.055*k),f0-.008,1.85,.009,.008,'y',c,'isikli',12) for k,c in enumerate((0x30ff60,0xffb020,0xff3020))]
    y.kutu(U(.30),U(1.52),yc-fr-.075,yc-fr-.05,1.0,1.04,'sari'); y.kutu(U(.30),U(1.52),yc-fr-.075,yc-fr-.05,1.56,1.60,'sari'); [y.kutu(U(a)-.02,U(a)+.02,yc-fr-.075,yc-fr-.05,1.0,1.6,'sari') for a in(.32,1.50)]; y.yuzey((U(.34),yc-fr-.062,1.04),(1.14,0,0),(0,0,.52),0xdfe9ee,'cam',cift=True); y.boru([(U(1.36),yc-fr-.075,1.2),(U(1.36),yc-fr-.12,1.2),(U(1.36),yc-fr-.12,1.38),(U(1.36),yc-fr-.075,1.38)],.009,'siyah','plastik',8); y.kutu(U(1.53),U(1.60),yc-fr-.085,yc-fr-.05,1.24,1.40,0xe0b010,'plastik',pah=.005); y.kablo([(U(1.565),yc-fr-.07,1.24),(U(1.6),yc-fr-.07,1.0),(U(1.7),yc-fr-.06,.4)],.004)
    BB(0)
    if i<6: y.etk(12+i,U(.72),yc-fr-.05,1.84,.24)
    y.etk(5,U(1.30),yc-fr-.05,1.84,.20) 
    # register fotoseli + CCD
    BB(1); y.kutu(U(.02),U(.10),yc-.62,yc+.62,1.12,1.16,'celik','celik'); y.kutu(U(.04),U(.13),yc-.36,yc-.26,1.12,1.22,'siyah','plastik',pah=.006); y.sil(U(.085),yc-.31,1.225,.018,.012,'z',0x103050,'cam2',14); y.kablo([(U(.06),yc-.26,1.17),(U(.06),yc-.1,1.1),(U(.06),yc+.7,1.1)],.004,'yesil')
    BB(0)
    # mürekkep istasyonu (renk üniteye göre)
    c=MUR[i]; bx=U(.62); by=yc-fr-.62; y.ekle('murekkep',[(cx-.232,yc-.655,.68),(cx+.232,yc-.655,.68),(cx+.232,yc+.655,.68),(cx-.232,yc+.655,.68)],[(0,0,1)]*4,[(0,0),(.5,0),(.5,1.3),(0,1.3)],[(0,1,2),(0,2,3)],C(c))
    BB(1); y.torna(bx,by,.13,[(0,0),(.25,0),(.265,.015),(.27,.36),(.285,.365),(.285,.38),(.262,.38),(.255,.03),(0,.03)],'z',0xc9ced0,'krom',36); [y.torna(bx,by,.13+q,[(.268,0),(.276,.006),(.268,.012)],'z',0xc9ced0,'krom',36) for q in(.10,.26)]; y.boru([(bx+math.cos(t)*.24,by+math.sin(t)*.24,.12) for t in np.linspace(0,2*pi,25)],.014,'krom','krom',8,don=.002,kap=False)
    for t in(.6,2.2,3.7,5.3): px,py=bx+math.cos(t)*.24,by+math.sin(t)*.24; y.sil(px,py,.035,.034,.025,'x','siyah','plastik',14,ort=True); y.kutu(px-.02,px+.02,py-.02,py+.02,.06,.125,'gri')
    y.lev([(bx-.27,.512),(bx+.06,.512),(bx+.06,.522),(bx-.27,.522)],by-.17,by+.17,0xc9ced0,'krom',pah=.002); y.kutu(bx-.05,bx+.05,by-.05,by+.05,.52,.56,'gri'); y.sil(bx,by,.56,.068,.20,'z',0x1c4f9c,'boya',22); y.sil(bx,by,.76,.060,.035,'z','koyu','plastik',22); [y.it((bx,by,0),(0,0,2*pi*q/12)).kutu(.062,.076,-.002,.002,.575,.75,0x1c4f9c,pah=0).cek() for q in range(12)]; y.k(bx+.09,by,.62,.06,.08,.09,0x1c4f9c,pah=.008); y.sil(bx,by,.17,.012,.4,'z','krom','krom',10); BB(0)
    y.sil(bx,by,.44,.254,.002,'z',c,'murekkep',30); y.boru([(bx+.12,by+.06,.50),(bx+.14,by+.10,.75),(bx+.18,yc-.80,.95),(bx+.2,yc-.62,.80),(cx-.1,yc-.55,.70)],.016,c if 0<i<6 else 0xd8dcdc,'plastik',9); y.boru([(cx+.1,yc-.6,.52),(cx+.05,yc-.9,.40),(bx+.2,by+.16,.62),(bx+.14,by+.04,.50)],.020,c if 0<i<6 else 0xd8dcdc,'plastik',9)
    BB(1); bx+=.12; y.kutu(bx+.27,bx+.45,by-.09,by+.09,.0,.02,'koyu'); y.kutu(bx+.34,bx+.38,by-.02,by+.02,.02,.85,'celik','celik'); y.kutu(bx+.26,bx+.46,by-.06,by+.06,.85,1.12,0xe8eae8,'plastik',pah=.008); y.kutu(bx+.30,bx+.42,by-.062,by-.06,.99,1.08,0x0c2f1a,'isikli2',pah=0); [y.buton2(bx+.31+k*.05,by-.06,.93,q,.008) for k,q in enumerate((0x1f9a3c,0xb3241c,0x1a4fa8))]; y.boru([(bx+.36,by+.06,.9),(bx+.2,by+.2,.8),(bx-.06,by+.06,.50)],.006,0x1b5fb0,'plastik',7); BB(0); bx-=.12
    y.kat(U(1.2),yc-.08,2.2,2.12,0,4.2); y.kat(bx+.1,by,.75,.55,0,1.0); y.nokta('unite%d'%(i+1),U(.9),yc-1.95,0,0); y.nokta('rakle%d'%(i+1),bx,yc-.9,.95)
    y.bos=False; y.ana(); return [(U(a),b,r,s) for a,b,r,s in R]
def tifdruk(y,X0,Y0):
    y.it((X0,Y0,0)); g=1.12; bobinaci(y,1.9,0,ad='ac')
    B=[(2.75,1.35,.43,-1),(3.55,1.60,.05,1),(3.72,2.35,.055,-1),(4.42,2.35,.055,-1),(4.55,1.15,.05,1),(4.95,1.95,.06,-1),(5.35,1.15,.05,1),(5.65,1.85,.05,-1),(6.05,1.05,.11,1),(6.55,1.95,.05,-1)]
    for k,(a,b,r,s) in enumerate(B):
        if k: y.merdane(a,0,b,r,g,'celik' if k==8 else 'aluminyum',s,True,.018)
    y.merdane(6.05,0,.87,.07,g-.02,'epdm',-1,False,.02)
    # giriş gergi grubu gövdesi
    for s in(-1,1):
        q=s*.80; y.lev([(3.3,0),(6.45,0),(6.45,.35),(6.35,1.35),(6.1,1.5),(5.95,2.2),(3.6,2.62),(3.35,2.5)],q-.035,q+.035,GOV,pah=.01) if s>0 else [y.kutu(a,b,q-.035,q+.035,c,d,GOV,pah=.008) for a,b,c,d in((3.3,3.5,0,2.55),(4.68,4.84,0,2.45),(6.2,6.45,0,2.0),(3.3,6.45,0,.28),(3.3,6.3,2.40,2.58))]
        y.kutu(5.55,5.75,q-.06,q+.06,1.74,1.80,'koyu'); y.kutu(5.57,5.73,q-.05,q+.05,1.68,1.74,0xd8b020,'boya',pah=.006); y.kablo([(5.65,q+s*.05,1.71),(5.66,q+s*.12,1.5),(5.7,q+s*.10,.6)],.0035,'yesil') # yük hücreleri
        y.silindir(6.05,q*.88,.52,.025,.12,.5,'z')
    y.grup('dansor_ac',(4.95,0,.85),dict(tip='dansor'))
    for s in(-1,1): y.lev([(4.90,.80),(5.0,.80),(5.0,1.90),(4.98,2.02),(4.92,2.02),(4.90,1.90)],s*.70-.018,s*.70+.018,'sari',pah=.006); y.sil(4.95,s*.70,.85,.05,.07,'y','koyu','boya',18,ort=True)
    y.ana(); y.silindir(4.72,.78,1.0,.022,.18,.5,'x'); y.boru([(4.95,-.8,.85),(4.95,.8,.85)],.03,'celik','celik',12); y.k(4.95,.90,.79,.08,.08,.12,'koyu',pah=.006) # dansör açı ölçer
    # kenar kılavuz çerçevesi (pivot) + ultrasonik kenar sensörleri
    for s in(-1,1): y.kutu(3.62,4.52,s*.66-.025,s*.66+.025,2.30,2.40,'mavi',pah=.008)
    y.kutu(3.98,4.12,-.70,.70,2.42,2.50,'mavi',pah=.01); y.sil(4.05,.60,2.50,.03,.05,'z','celik','celik',12); y.k(4.05,.86,2.42,.10,.24,.09,'siyah',pah=.01); y.sil(4.05,.98,2.465,.035,.22,'y','siyah','boya',16)
    for s in(-1,1): q=s*.56; y.kutu(4.52,4.72,q-.035,q+.035,1.55,1.60,0x2a2f33,'plastik',pah=.005); y.kutu(4.52,4.72,q-.035,q+.035,1.72,1.77,0x2a2f33,'plastik',pah=.005); y.kutu(4.70,4.75,q-.035,q+.035,1.55,1.77,0x2a2f33,'plastik',pah=.005); y.sil(4.735,q-.0355,1.74,.004,.003,'y',0x30ff60,'isikli',8); y.kablo([(4.74,q,1.6),(4.80,q+s*.1,1.4),(4.78,q+s*.2,.6)],.004)
    y.nokta('kenar',4.6,-1.7,0,0); y.nokta('dansor',5.1,-1.7,0,0); y.nokta('acici',1.9,-2.2,0,0)
    # ekleme (splice) masası
    y.kutu(3.02,3.30,-.62,.62,1.50,1.54,'krom','celik'); y.kutu(3.02,3.06,-.66,.66,1.2,1.54,'gri'); y.kutu(3.14,3.17,-.6,.6,1.60,1.66,'kirmizi','boya',pah=.004); y.silindir(3.16,.74,1.42,.018,.12,.5,'z')
    y.kat(4.9,0,3.3,1.9,0,2.7); y.motor(6.05,1.02,.62,.30,'-y'); y.k(6.05,.92,.95,.22,.1,.22,'gri',pah=.02)
    F=list(B); kes=[(0,0)]
    for i in range(NU):
        n=len(F); F+=unite(y,6.9+2.4*i,0,i); kes.append((n+3,min(i+1,6)))
    P0=y.pivot['unite']; y.kopya('unite',[[P0[0]+2.4*i,P0[1],0,0] for i in range(NU)])
    # çıkış: kamera masası, çıkış nip, yük hücresi, sarıcı
    xe=6.9+2.4*NU; O=[(xe+.05,1.30,.045,1),(xe+.40,1.75,.045,-1),(xe+1.30,1.75,.045,-1),(xe+1.70,1.05,.11,1),(xe+2.10,1.95,.05,-1),(xe+2.70,1.62,.06,1),(xe+3.10,1.35,.42,-1)]
    for k,(a,b,r,s) in enumerate(O[:-1]): y.merdane(a,0,b,r,g,'celik' if k==3 else 'epdm' if k==5 else 'aluminyum',s,True,.018)
    y.merdane(xe+1.70,0,.87,.07,g-.02,'epdm',-1,False,.02); F+=O; y.film('tifdruk',F,kes,0,1.06)
    for s in(-1,1):
        q=s*.80; [y.kutu(a,b,q-.035,q+.035,c,d,GOV,pah=.008) for a,b,c,d in((xe-.05,xe+.13,0,1.95),(xe+1.42,xe+1.98,0,1.2),(xe+2.02,xe+2.20,0,2.15),(xe-.05,xe+2.2,0,.25),(xe-.05,xe+2.2,1.82,1.98))]; y.lev([(xe+2.10,1.35),(xe+2.20,1.35),(xe+2.74,1.55),(xe+2.76,1.68),(xe+2.66,1.70),(xe+2.10,1.52)],s*.70-.02,s*.70+.02,'mavi',pah=.006); y.silindir(xe+2.3,s*.70,1.05,.025,.16,.6,'z'); y.kutu(xe+2.03,xe+2.18,q-.05,q+.05,1.80,1.87,0xd8b020,'boya',pah=.006)
    y.motor(xe+1.70,1.02,.62,.30,'-y'); y.k(xe+1.70,.92,.95,.22,.1,.22,'gri',pah=.02)
    y.kutu(xe+.72,xe+.98,-.66,.66,2.20,2.28,'gri'); [y.kutu(xe+.80,xe+.90,s*.72-.04,s*.72+.04,1.9,2.28,'gri') for s in(-1,1)]; y.kutu(xe+.75,xe+.95,-.22,.02,2.0,2.20,'siyah','plastik',pah=.01); y.sil(xe+.85,-.10,1.93,.035,.07,'z','siyah','plastik',20); y.sil(xe+.85,-.10,1.927,.028,.004,'z',0x24486a,'cam2',18); [y.kutu(xe+.85+s*.15-.02,xe+.85+s*.15+.02,-.25,.05,1.96,2.0,0xfff6e0,'isikli') for s in(-1,1)]; y.kutu(xe+.42,xe+1.28,-.60,.60,1.62,1.64,0xf4f4f0,'isikli3')
    y.kat(xe+1.1,0,2.4,1.9,0,2.3); bobinaci(y,xe+3.95,0,ad='sar',sar=True,calisan=-1,bekleyen=.09,tur='bobinB',r=.42)
    y.nokta('kamera',xe+.85,-1.75,0,0); y.nokta('sarici',xe+3.95,-2.2,0,0)
    # ana kumanda masası: kırmızı eğik ön panel, manometreler, 5 ekran
    kx=xe+1.0; ky=-3.05; y.it((kx,ky,0)); y.kutu(-1.25,1.25,-.26,.32,0,.04,'koyu')
    y.kutu(-1.25,1.25,-.22,.30,.04,.62,0x9a9fa2,pah=.012); [y.kutu(-1.22+.62*k,-.64+.62*k,-.232,-.22,.08,.58,0xa6abae,pah=.006) for k in range(4)]; [y.kutu(-.72+.62*k,-.68+.62*k,-.244,-.232,.44,.54,'koyu','plastik',pah=.004) for k in range(4)]
    y.it((0,0,0),(0,0,pi/2)); y.lev([(-.26,.62),(.30,.62),(.30,1.02),(-.06,1.02),(-.26,.70)],-1.25,1.25,KIR,pah=.012); y.cek()
    eg=math.atan2(.20,.32); y.it((0,-.16,.86),(-eg,0,0)); cs=(0x1f9a3c,0xc01a14,0xe8e8e4,0x1a4fa8,0xe0a010)
    for k in range(4): y.sil(-1.10+k*.13,-.012,.05,.048,.014,'y','krom','krom',24); y.yuzey((-1.10+k*.13-.04,-.0135,.01),(.08,0,0),(0,0,.08),0xffffff,'kadran')
    for r_ in range(3): [y.buton(-.52+k*.055,0,-.10+r_*.07,cs[(k*2+r_)%5],(k+r_)%2==0) for k in range(9)]
    y.kutu(.08,.42,-.012,0,-.12,.14,'siyah','plastik',pah=.005); y.ekr(1,.25,-.0135,.01,.30,.21); y.acil(.62,-.0,.0); [y.sil(.80+k*.11,-.006,-.05,.022,.02,'y','koyu','plastik',18) for k in range(4)]; [y.sil(-1.10+k*.09,-.006,-.08,.018,.018,'y','koyu','plastik',16) for k in range(5)]; y.cek()
    for k,(q,z,e,a_) in enumerate(((-.98,1.30,0,.25),(-.50,1.30,2,.1),(.0,1.62,3,0),(.02,1.24,0,-.05),(.52,1.26,1,-.2))): y.it((q,.06,z),(0,0,a_)); y.kutu(-.25,.25,-.02,.03,-.17,.17,'siyah','plastik',pah=.008); y.ekr(e,0,-.021,0,.47,.30); y.cek(); y.sil(q,.10,1.0,.018,max(z-1.1,.1),'z','gri','boya',10)
    y.cek(); y.kat(kx,ky,2.5,.62,0,1.7); y.nokta('kursu',kx,ky-.85,0,0); y.ikaz(kx-.3,ky+.24,1.45); y.kutu(kx-.31,kx-.29,ky+.22,ky+.26,.9,1.45,'gri')
    # üst toplayıcı kanal
    y.boru([(7.2,.95,5.35),(xe+.5,.95,5.35),(xe+1.5,1.6,5.35),(xe+1.5,8.2,5.35)],.30,'galvaniz','galvaniz',28); [y.sil(8.0+1.55*k,.95,5.35,.315,.04,'x','galvaniz','galvaniz',28,ort=True) for k in range(12)]; [y.boru([(9+4.4*k,.95,5.6),(9+4.4*k,.95,8.7)],.008,'galvaniz','celik',6) for k in range(5)]
    # operatör tarafı yürüme platformu (alt kat gezilebilir) ve üst kat: füme panel + kırmızı küpeşte
    px0,px1=6.35,xe+.15; py0,py1,pz=-2.12,-1.0,2.16; y.kutu(px0,px1,py0,py1,pz-.03,pz,0x70767a,'izgara',pah=0); [y.kutu(px0,px1,q-.03,q+.03,pz-.16,pz-.03,'gri') for q in(py0+.05,py1-.05)]
    PR=[(py0-.05,pz+.98),(py0-.05,pz+.34),(py0-.02,pz+.12),(py0+.08,pz-.05),(py0+.24,pz-.16),(py0+.46,pz-.20)]
    def fascia(PR,x0,x1,ad='fume',adim=1.2):
        n=round((x1-x0)/adim); d=(x1-x0)/n
        for i in range(len(PR)-1):
            (a0,b0),(a1,b1)=PR[i],PR[i+1]; y.yuzey((x0,a0,b0),(x1-x0,0,0),(0,a1-a0,b1-b0),FUM,ad,(0,0,(x1-x0)*2,1),True)
        for k in range(n+1): y.boru([(x0+k*d,a-.012,b) for a,b in [(PR[0][0],PR[0][1]+.10)]+PR],.017,0xb9bdbd,'boya',8,don=.1)
        y.kutu(x0-.03,x1+.03,PR[0][0]-.035,PR[0][0]+.025,PR[0][1]+.09,PR[0][1]+.17,KIR,pah=.012)
    fascia(PR,px0,px1); y.kutu(px1-.03,px1+.0,py0-.05,py1,pz+.95,pz+1.10,KIR,pah=.01); y.kutu(px1-.02,px1,py0,py1,pz,pz+.95,FUM,'fume',pah=0)
    for k in range(NU):
        a=6.9+2.4*k; y.kutu(a+1.94,a+2.06,py0+.1,-.8,pz-.18,pz-.04,'gri'); y.kutu(a+.35,a+1.65,-1.50,-1.40,pz-.235,pz-.17,'gri'); y.yuzey((a+.38,-1.49,pz-.237),(0,.08,0),(1.24,0,0),0xffffff,'lamba'); y.isiklar.append((*[float(q) for q in y.dunya((a+1.0,-1.45,pz-.25))],1.24,.08,30))
    # merdiven
    n=10; [y.kutu(px0-.27*(k+1),px0-.27*k+.03,py0+.02,py1-.10,pz-pz/(n+1)*(k+1)-.03,pz-pz/(n+1)*(k+1),0x33373b,'izgara',pah=0) for k in range(n)]
    for q in(py0-.01,py1-.07): y.lev([(px0,pz+.02),(px0,pz-.24),(px0-.27*(n+1)+.0,0),(px0-.27*(n+1)-.30,0)],q-.02,q+.02,0x33373b,pah=.003); y.boru([(px0-.27*(n+1)-.02,q,.05),(px0-.27*(n+1)-.02,q,1.0),(px0-.05,q,pz+1.05)],.022,KIR,'boya',10); [y.boru([(px0-.27*(k*3+1.5),q,pz-pz/(n+1)*(k*3+1.5)),(px0-.27*(k*3+1.5),q,pz-pz/(n+1)*(k*3+1.5)+.98)],.016,0xb9bdbd,'boya',8) for k in range(4)]
    z2=4.28; y.kutu(6.9,xe-.1,-1.95,-1.0,z2-.03,z2,0x70767a,'izgara',pah=0); fascia([(-2.0,z2+.80),(-2.0,z2-.05),(-1.9,z2-.12)],6.9,xe-.1); [y.boru([(6.9+2.4*k+2.12,-.8,3.9),(6.9+2.4*k+2.12,-1.9,z2-.06)],.03,0xb9bdbd,'boya',8) for k in range(NU)]
    q0=y.dunya((px0,py0,0)); q1=y.dunya((px1,py1,0)); y.meta['platform']=[[round(float(v),3) for v in(q0[0],q0[1],q1[0],q1[1])]+[pz]]; q=y.dunya((px0-.27*(n+1)-.15,py0,0)); y.meta['rampa']=[[round(float(v),3) for v in(q[0],q[1],q0[0],q1[1])]+[0,pz]]
    y.kat((px0+px1)/2,py0-.05,px1-px0,.06,pz-.2,pz+1.1); y.kat(px1,(py0+py1)/2,.06,1.1,pz-.1,pz+1.1); y.nokta('platform',px0+3,-1.55,pz,0)
    # yerdeki kablo kanalı kapağı ve hava hattı
    y.boru([(1.0,2.95,4.2),(24,2.95,4.2)],.045,0x2f6fb0,'boya',14); [y.boru([(8+4.8*k,2.95,4.2),(8+4.8*k,2.95,3.0),(8+4.8*k,2.80,2.6)],.018,0x2f6fb0,'boya',9) for k in range(4)]; y.sartlandirici(5.9,-.92,1.0); y.manometre(5.98,-.98,1.12); y.valfada(5.2,-.90,.60,8)
    y.cek()
def mil(y,x,z,y0,y1,sari=False,r=.035): # diferansiyel sarım mili: sürtünme bilezikleri
    y.sil(x,y0,z,r,y1-y0,'y','celik','celik',18); n=int((y1-y0-.10)/.052)
    for k in range(n): y.sil(x,y0+.06+k*.052,z,r+.012,.034,'y',0xe8e8e2 if k%2 else 0x3a3f43,'plastik',16,pah=.003)
    y.sil(x,y1-.02,z,r*.8,.05,'y','koyu','celik',14); y.torna(x,y0-.02,z,[(0,0),(.105,0),(.105,.03),(.06,.045),(0,.045)],'y','sari' if sari else 'gri','boya',28)
def dilimleme(y,X0,Y0,no=0):
    """4 milli taretli dilme makinesi; sarım tarafı +x, tahrik gövdesi -y"""
    y.it((X0,Y0,0)); g=1.06; KG=0x565b60; BE=0xe6e7e4; SER=0x1d4596
    R=[(.80,.98,.46,-1),(1.52,1.35,.045,1),(1.66,2.32,.05,-1),(2.70,2.42,.05,-1),(3.02,1.42,.05,1),(3.30,2.02,.055,-1),(3.72,1.32,.13,1),(4.14,1.86,.07,-1)]
    for k,(a,b,r,t) in enumerate(R[1:],1): y.merdane(a,0,b,r,g,'celik' if k in(6,7) else 'aluminyum',t,True,.018)
    y.merdane(.80,0,.98,.46,g+.02,'bobinB',-1,False,.03); y.merdane(3.545,0,1.16,.07,g-.02,'epdm',-1,False,.02)
    TU=((5.34,1.60),(5.34,.72)); so=.30; gen=.196; ust=[(4.735,1.60,.06,1),(5.04,1.60,.235,-1)]; alt=[(4.735,.72,.06,1),(5.04,.72,.235,-1)]
    for k,yy in enumerate(np.linspace(-.42,.42,5)): S=ust if k%2==0 else alt; y.film('dil%d%d'%(no,k),R[7:]+S,[(0,6)],yy,gen-.004); y.merdane(5.04,yy,S[1][1],.235,gen,'bobinB',-1,False,.02); y.merdane(5.64,yy,S[1][1],.24 if no==0 else .055,gen,'bobinB' if no==0 else 'karton',0,False,.02)
    y.film('dilana%d'%no,R,[(0,6)],0,g-.02)
    for S in(ust,alt): y.merdane(4.735,0,S[0][1],.06,g,'epdm',1,False,.018)
    # arka açıcı gövdesi (koyu gri, mavi şeritli)
    y.kutu(.05,1.75,-1.45,-.68,0,1.72,KG,pah=.03); y.kutu(.045,1.755,-1.455,-.675,1.36,1.50,SER,pah=.004); y.lev([(.30,0),(1.30,0),(1.30,.14),(1.0,.72),(.96,1.18),(.64,1.18),(.60,.72),(.30,.14)],.66,.76,KG,pah=.012); [y.sil(.80,q,.98,.11,.12,'y','koyu','boya',24,ort=True) for q in(-.63,.64)]; y.kutu(0,1.8,-1.5,.82,0,.05,'koyu')
    # üst köprü ve ana gövde
    for q in(-.70,.70): y.kutu(1.55,1.72,q-.05,q+.05,0,2.42,BE,pah=.01); y.kutu(1.55,4.35,q-.045,q+.045,2.20,2.40,BE,pah=.012) if q>0 else y.kutu(1.55,3.4,q-.045,q+.045,2.28,2.48,BE,pah=.012)
    y.kutu(1.55,1.70,-.70,.70,.10,.22,BE); y.kutu(1.55,1.66,-.70,.70,2.46,2.52,BE)
    y.kutu(3.30,6.10,-1.52,-.66,.04,2.16,BE,pah=.03); y.kutu(3.295,6.105,-1.525,-.655,1.96,2.10,SER,pah=.004); y.kutu(3.32,6.08,-1.50,-.68,0,.05,'koyu'); y.kutu(3.30,4.45,.66,.74,0,.35,BE,pah=.01); y.lev([(2.95,.35),(3.12,.35),(3.35,1.0),(3.95,1.0),(4.05,.35),(4.45,.35),(4.45,1.65),(4.32,2.40),(2.60,2.40),(2.60,2.24),(2.95,2.10)],.66,.74,BE,pah=.012)
    for a,z in((3.4,.18),(4.36,.18),(4.36,1.28),(3.05,2.28)): y.kutu(a-.05,a+.05,-.68,.68,z-.05,z+.05,BE)
    for z in(1.42,.90,.40): y.k(4.62,-1.0,.0,.0001,.0001,.0001,BE) if False else None
    # taretler: disk + numara + 4 mil + sağda açılır kollar
    for t,(tx,tz) in enumerate(TU):
        y.sil(tx,-.665,tz,.42,.05,'y',0xf0f1ee,'boya',48); [y.civata(tx+math.cos(q)*.385,-.615-.0,tz+math.sin(q)*.385,.009,'y') for q in np.arange(0,2*pi,pi/8)]; [y.sil(tx+q,-.63,tz,.075,.05,'y','koyu','boya',22) for q in(-so,so)]
        mil(y,tx-so,tz,-.60,.66); mil(y,tx+so,tz,-.60,.66,True)
        for q,n_ in((-.12,12+t*2+1),(.12,12+t*2)): y.it((tx+q,-.612,tz+.22),(0,0,pi)); y.yuzey((-.05,0,-.05),(.10,0,0),(0,0,.10),0xffffff,'etiket',E(n_)); y.cek()
        y.lev([(tx+so-.05,tz-.06),(tx+so+.05,tz-.06),(tx+.86,tz-.10),(tx+.86,tz+.10),(tx+so+.05,tz+.06),(tx+so-.05,tz+.06)],.70,.76,BE,pah=.008); y.sil(tx+so,.73,tz,.06,.10,'y','koyu','boya',20,ort=True); y.sil(tx-so,.72,tz,.07,.10,'y','koyu','boya',20,ort=True)
    y.kutu(6.02,6.30,.62,.92,0,2.02,BE,pah=.02); y.kutu(6.02,6.305,.615,.70,.02,1.9,'sari','ikaz',pah=.004); y.lev([(4.86,0),(5.2,0),(5.2,2.1),(4.86,2.1)],.80,.88,BE,pah=.012); y.kutu(4.86,6.3,.70,.86,2.04,2.16,BE,pah=.01)
    y.kutu(5.80,5.88,-1.4,1.0,2.24,2.32,0xb9bdc0,'celik'); y.kutu(5.74,5.80,-.75,.2,2.23,2.31,'siyah','plastik',pah=.008); y.sil(5.74,.17,2.27,.016,.02,'-x' if False else 'x',0xff3020,'isikli',12) # lazer/aydınlatma profili
    # bıçaklar + fire emişi (fan, bez hortum, kafes)
    y.kutu(4.09,4.19,-.66,.66,2.06,2.14,'celik','celik'); y.boru([(4.14,-.64,2.02),(4.14,.64,2.02)],.014,'krom','krom',10)
    for q in np.linspace(-.525,.525,6): y.kutu(4.11,4.17,q-.016,q+.016,1.97,2.08,'koyu','boya',pah=.004); y.lev([(4.13,1.985),(4.15,1.985),(4.16,1.915),(4.145,1.905)],q-.0008,q+.0008,'krom','krom',pah=.0001); y.sil(4.14,q-.03,2.05,.012,.02,'y','kirmizi','plastik',12)
    y.boru([(4.28,.545,1.80),(4.34,.60,1.95),(4.0,.60,2.55),(3.0,-.4,2.62),(2.6,-1.05,2.80)],.036,0x3d4643,'plastik',12); y.boru([(4.28,-.545,1.80),(4.34,-.60,2.0),(4.0,-.64,2.6),(3.0,-.85,2.66),(2.6,-1.10,2.80)],.036,0x3d4643,'plastik',12)
    y.sil(2.28,-1.08,2.86,.22,.62,'x',0x8d9497,'boya',30); y.sil(2.90,-1.08,2.86,.10,.10,'x','koyu','boya',20); y.motor(2.12,-1.08,2.78,.22,'x',renk='gri'); [y.boru([(2.40+k*.4,-1.08+q*.17,2.70),(2.40+k*.4,-1.08+q*.17,1.9 if k else 0.02)],.024,SER,'boya',10) for k in(0,1) for q in(-1,1)]; y.boru([(2.18,-1.08,2.86),(2.02,-1.08,2.86),(1.95,-1.3,2.4),(1.95,-2.2,1.65)],.09,0x4a5350,'plastik',14)
    y.kutu(1.25,2.65,-2.85,-1.85,0,.10,'kirmizi'); [y.kutu(a-.025,a+.025,b-.025,b+.025,.1,1.62,'kirmizi') for a in(1.28,2.62) for b in(-2.82,-1.88)]; [y.yuzey(p,u,(0,0,1.45),0xb02018,'tel',(0,0,abs(u[0])+abs(u[1]),1.45),True) for p,u in(((1.28,-2.82,.12),(1.34,0,0)),((1.28,-1.88,.12),(1.34,0,0)),((1.28,-2.82,.12),(0,.94,0)),((2.62,-2.82,.12),(0,.94,0)))]; y.kutu(1.25,2.65,-2.85,-1.85,1.58,1.64,'kirmizi'); y.kat(1.95,-2.35,1.4,1.0,0,1.7)
    # kenar kontrol, yük hücresi, dansör
    for q in(-1,1): e=q*.54; y.kutu(1.58,1.76,e-.03,e+.03,1.72,1.77,0x2a2f33,'plastik',pah=.004); y.kutu(1.58,1.76,e-.03,e+.03,1.88,1.93,0x2a2f33,'plastik',pah=.004); y.kutu(1.74,1.78,e-.03,e+.03,1.72,1.93,0x2a2f33,'plastik',pah=.004); y.sil(1.76,e-.031,1.90,.004,.003,'y',0x30ff60,'isikli',8); y.kutu(2.62,2.78,q*.61-.03,q*.61+.03,2.29,2.35,0xd8b020,'boya',pah=.005)
    y.grup('dansor_dil%d'%no,(3.30,0,1.10),dict(tip='dansor')); [y.lev([(3.26,1.06),(3.34,1.06),(3.33,2.06),(3.27,2.06)],q*.60-.014,q*.60+.014,'sari',pah=.005) for q in(-1,1)]; y.ana(); y.boru([(3.30,-.66,1.10),(3.30,.66,1.10)],.026,'celik','celik',12)
    # operatör: gövde üstü ekran kolu, bant dağıtıcı, spiral hortum, paslanmaz masa
    y.it((6.35,-1.10,1.02),(0,0,pi/2)); y.kutu(-.26,.26,-.05,.03,.0,.62,GOV,pah=.012); y.kutu(-.22,.22,-.056,-.05,.22,.58,'siyah','plastik',pah=.004); y.ekr(1,0,-.0575,.40,.40,.31); [y.buton(-.18+.075*k,-.05,.12,c,k!=1) for k,c in enumerate((0x1f9a3c,0xc01a14,0xe8e8e4,0x1a4fa8))]; y.acil(.19,-.05,.12); y.cek(); y.kutu(6.08,6.35,-1.13,-1.07,1.42,1.48,'gri')
    y.k(6.115,-.86,1.30,.03,.16,.10,'krom','krom'); y.sil(6.14,-.86,1.36,.05,.05,'x',0xe8dca0,'plastik',20); y.kutu(6.10,6.22,-.98,-.72,.92,1.02,0x1d56b0,'plastik',pah=.01); H_=[(6.16+math.cos(t*2.2)*.035,-.72+math.sin(t*2.2)*.035,1.9-t*.055) for t in np.arange(0,18,.35)]; y.boru([(6.12,-.72,2.0)]+H_+[(6.16,-.70,.88)],.0055,0x1f7f8a,'plastik',6,don=.01); y.kutu(6.13,6.19,-.72,-.66,.74,.88,'koyu','plastik',pah=.008)
    y.it((7.55,-1.55,0),(0,0,pi/2)); y.kutu(-.45,.45,-.28,.28,.06,.92,0xb9bfc1,'celik',pah=.008); y.kutu(-.43,.43,-.26,.26,0,.06,'koyu'); y.kutu(-.47,.47,-.30,.30,.92,.95,0xc4c9cb,'celik'); [y.kutu(q-.20,q+.20,-.292,-.28,.12,.88,0xc4c9cb,'celik',pah=.004) for q in(-.215,.215)]; y.kutu(-.40,.10,-.10,.20,.95,1.45,0xb9bfc1,'celik',pah=.008); y.ekr(1,-.15,-.103,1.22,.40,.32); y.kutu(.16,.42,-.12,.2,.95,1.12,'siyah','plastik',pah=.02); y.kutu(.20,.38,-.16,-.10,.96,.965,'beyaz','plastik'); y.cek(); y.kat(7.55,-1.55,.65,1.0,0,1.5)
    y.kat(.9,-.35,1.8,2.3,0,1.8); y.kat(3.1,0,2.9,1.6,0,2.5); y.kat(4.95,-.35,2.9,2.4,0,2.2) if False else (y.kat(4.70,-1.09,2.85,.90,0,2.2),y.kat(4.9,0,1.15,1.4,0,2.2),y.kat(5.65,0,.55,1.4,0,2.0),y.kat(5.6,.80,1.45,.22,0,2.2)); ek='' if no==0 else '1'; y.nokta('dilim'+ek,6.9,0,0,pi/2); y.nokta('dilimpanel'+ek,7.0,-.75,0,pi/2); y.nokta('dilimdansor'+ek,3.2,1.45,0,pi); y.ikaz(3.6,-1.1,2.16); y.etk(5,5.0,-1.527,1.2,.24); y.it((3.4,.745,1.9),(0,0,pi)); y.etk(5,0,0,0,.18); y.cek(); y.sartlandirici(3.5,.80,.9) if False else None; y.cek()
def tabela(y,i,x,yy,h=3.1,yon=0): # asma makine tabelası
    y.kutu(x-.03,x+.03,yy-.03,yy+.03,0,h+.45,'galvaniz','celik'); y.k(x,yy,0,.18,.18,.012,'koyu'); y.etk2(i,x,yy-.05,h,1.15,yon); y.kat(x,yy,.12,.12,0,3.5)
def bayrak(y,i,x,yy,z=6.6,yon=0): # TPM bayrağı (kırlangıç kuyruk)
    a,b,c,d_=E(i); b2=((i//8)+2)/8-.002; w,h=1.0,2.0; y.it((x,yy,z),(0,0,yon)); y.boru([(-w/2-.05,0,0),(w/2+.05,0,0)],.015,'krom','krom',8); [y.boru([(q,0,0),(q,0,1.2)],.004,'galvaniz','celik',5) for q in(-.45,.45)]
    V=[(-w/2,0,0),(w/2,0,0),(w/2,0,-h),(0,0,-h*.86),(-w/2,0,-h)]; U=[((v[0]+w/2)/w*(c-a)+a,d_+(-v[2]/h)*(b2-d_)) for v in V]
    for sg in(-1,1): V2=[(v[0],sg*.002,v[2]) for v in V]; U2=U if sg<0 else [(c+a-u[0],u[1]) for u in U]; y.ekle('etiket',V2,[(0,sg,0)]*5,U2,[(0,3,1),(0,4,3),(1,3,2)] if sg<0 else [(0,1,3),(0,3,4),(1,2,3)],C(0xffffff))
    y.cek()
def masurarafi(y,x,yy,n=(9,7)): # kırmızı arabada karton masuralar
    y.kutu(x-.62,x+.62,yy-.55,yy+.55,.14,.20,'kirmizi'); [y.sil(x+a,yy+b,.07,.07,.04,'y','siyah','plastik',14,ort=True) for a in(-.5,.5) for b in(-.45,.45)]; [y.kutu(x+a-.02,x+a+.02,yy+b-.02,yy+b+.02,.2,1.25,'kirmizi') for a in(-.6,.6) for b in(-.52,.52)]
    for r_ in range(n[1]):
        for c in range(n[0]-(r_%2)): y.meta['merdane'].append([*[round(float(v),3) for v in y.dunya((x-.52+c*.13+(r_%2)*.065,yy,.265+r_*.113))],.062,1.05,'karton',0])
    y.kat(x,yy,1.25,1.1,0,1.3)
def bitmispalet(y,x,yy,kat=3,r=.115,h=.20,n=(5,4),tur='bobinB'): # paletli bitmiş bobinler
    y.palet(x,yy,0)
    for k in range(kat):
        for a in range(n[0]):
            for b in range(n[1]):
                if k==kat-1 and n[0]>2 and (a+b)%3==0: continue
                y.meta['merdane'].append([*[round(float(v),3) for v in y.dunya((x-.48+a*.24,yy-.35+b*.235,.145+h/2+k*(h+.004)))],r,h,tur,0,1])
    y.kat(x,yy,1.2,.8,0,.15+kat*h)
def laminasyon(y,X0,Y0): # solventsiz laminasyon
    y.it((X0+11.1,Y0,0),(0,0,pi)); g=1.06; BE=0xdfe1de; KOY=0x9aa0a3
    for x,t,s_,r in((.8,'bobinB',-1,.45),(8.3,'bobinS',1,.42),(10.3,'bobinB',-1,.40)):
        y.merdane(x,0,1.05,r,g+.02,t,s_,False,.03)
        for s in(-1,1): q=s*.72; y.lev([(x-.5,0),(x+.5,0),(x+.5,.14),(x+.22,.75),(x+.15,1.18),(x-.15,1.18),(x-.22,.75),(x-.5,.14)],q-.05,q+.05,BE,pah=.012); y.sil(x,q,1.05,.10,.16,'y','koyu','boya',24,ort=True)
        y.kutu(x-.55,x+.55,-.8,.8,0,.05,'koyu'); y.motor(x-.05,.98,.74,.30,'-y'); y.kat(x,0,1.1,1.7,0,1.5)
    A=[(.8,1.05,.45,-1),(1.65,1.40,.045,1),(1.78,2.10,.05,-1),(2.55,2.10,.05,-1),(2.70,1.20,.045,1),(3.10,1.62,.12,1),(4.05,2.15,.05,-1),(5.10,1.30,.15,1)]
    # kaplama başlığı: dozaj (2 çelik) + transfer + aplikatör + baskı
    M=[(4.02,.92,.10,'krom',1),(3.80,.92,.10,'krom',-1),(3.56,.98,.13,'kaucuk',1),(3.30,1.16,.175,'krom',-1)]
    for a,b,r,t,s in M: y.merdane(a,0,b,r,g,t,s,True,.03)
    A2=[(8.3,1.05,.42,1),(7.55,1.75,.05,-1),(6.9,1.95,.05,1),(5.9,1.75,.05,1)]
    A[5]=(3.12,1.475,.14,1)
    for a,b,r,s in A[1:]: y.merdane(a,0,b,r,g,'epdm' if r==.14 else 'krom' if r==.15 else 'aluminyum',s,True,.02)
    y.merdane(5.10,0,1.30+.15+.09,.09,g,'epdm',-1,True,.02)
    C_=[(5.10,1.30,.15,1),(6.3,.55,.05,1),(9.0,.55,.05,1),(9.45,1.55,.05,-1),(9.83,1.32,.06,1),(10.3,1.05,.40,-1)]
    for a,b,r,s in C_[1:-1]: y.merdane(a,0,b,r,g,'krom' if r>.055 else 'aluminyum',s,True,.02)
    y.film('lam1',A,[(0,6)],0,1.02); y.film('lam3',C_,[(0,6)],0,1.02)
    for s in(-1,1):
        q=s*.74; [y.kutu(a,b,q-.04,q+.04,c,d,BE,pah=.01) for a,b,c,d in((1.55,1.80,0,2.25),(2.45,2.80,0,2.25),(4.10,4.30,0,2.3),(1.55,4.30,2.18,2.32),(1.55,4.30,0,.3))]; y.lev([(2.85,.3),(4.2,.3),(4.2,1.15),(3.45,1.75),(2.95,1.75),(2.85,1.6)],q-.04,q+.04,BE,pah=.01) if s>0 else y.lev([(2.85,.3),(4.2,.3),(4.2,.62),(2.85,.62)],q-.04,q+.04,BE,pah=.01)
        y.lev([(4.75,0),(5.45,0),(5.45,1.9),(5.30,2.05),(4.90,2.05),(4.75,1.9)],q-.04,q+.04,BE,pah=.012); y.silindir(5.10,s*.62,2.35,.04,.14,.5,'-z'); [y.kutu(a,b,q-.035,q+.035,c,d,BE,pah=.008) for a,b,c,d in((5.45,9.5,.40,.68),(9.3,9.55,0,1.65),(5.82,5.98,.6,1.9),(6.82,6.98,.6,2.1),(7.47,7.63,.6,1.9))]
    y.boru([(3.2,-.74,.45),(3.2,.74,.45)],.05,BE,'boya',12); y.ekle('murekkep',[(3.83,-.5,1.0),(3.99,-.5,1.0),(3.99,.5,1.0),(3.83,.5,1.0)],[(0,0,1)]*4,[(0,0)]*4,[(0,1,2),(0,2,3)],C(0xd8c070)); y.motor(3.3,1.0,.85,.32,'-y'); y.motor(5.10,1.0,.95,.34,'-y')
    # dozajlama ünitesi (A/B bileşenli yapıştırıcı)
    y.kutu(3.0,4.1,1.75,2.55,0,.1,'koyu'); y.kutu(3.0,4.1,1.75,2.55,.1,1.0,GOV,pah=.015); [y.torna(3.3+q*.5,2.15,1.0,[(0,0),(.20,0),(.21,.02),(.21,.62),(.17,.70),(0,.72)],'z',c,'boya',28) for q,c in((0,0xb9bdbf),(1,0x7f8a90))]; y.ekr(1,3.55,1.745,.72,.4,.24); y.boru([(3.55,2.15,1.5),(3.7,2.0,2.5),(3.85,.6,2.5),(3.91,.0,1.9),(3.91,0,1.1)],.022,'siyah','plastik',10); y.kat(3.55,2.15,1.1,.8,0,1.7)
    # kapaklar: basamaklı ön kutular, üst köprü kirişi, cam kapılı kaplama kafası
    for a,b,h in((.15,1.45,1.12),(7.65,8.95,1.08),(9.65,10.95,1.08)):
        y.kutu(a,b,-1.22,-.80,.06,h,BE,pah=.03); y.kutu(a+.02,b-.02,-1.20,-.82,0,.06,'koyu'); y.kutu(a-.004,b+.004,-1.224,-.80,h*.62,h*.72,KOY,pah=.003); y.kutu(a+.1,b-.3,-1.10,-.82,h,h+.16,BE,pah=.04); [y.buton(b-.28+.07*q,-1.22,h*.86,c,True) for q,c in enumerate((0x1f9a3c,0xc01a14))]; y.kat((a+b)/2,-1.0,b-a,.45,0,h)
    for q in(-.98,.98): y.kutu(1.5,9.75,q-.05,q+.05,2.42,2.86,BE,pah=.015)
    y.kutu(1.5,1.6,-.98,.98,2.42,2.86,BE,pah=.01); y.kutu(9.65,9.75,-.98,.98,2.42,2.86,BE,pah=.01); [y.kutu(a-.07,a+.07,q-.06,q+.06,0,2.44,BE,pah=.01) for a in(1.62,5.62,9.62) for q in(-.96,.96)]; y.kutu(1.6,9.65,-1.034,-1.03,2.56,2.62,0x1d4596,pah=0)
    y.kutu(2.72,4.45,-1.06,-1.02,.55,2.30,'gri','celik',pah=.004) if False else None; [y.kutu(a-.03,a+.03,-1.06,-1.0,.35,2.42,'gri','celik',pah=.004) for a in(2.75,3.60,4.45)]; [y.kutu(2.72,4.48,-1.06,-1.0,z-.03,z+.03,'gri','celik',pah=.004) for z in(.38,2.36)]; y.yuzey((2.78,-1.03,.41),(.80,0,0),(0,0,1.92),0xdfe9ee,'cam',cift=True); y.yuzey((3.63,-1.03,.41),(.80,0,0),(0,0,1.92),0xdfe9ee,'cam',cift=True); y.kutu(2.8,4.4,-.60,.60,2.38,2.40,'gri'); y.yuzey((2.9,-.5,2.375),(0,1.0,0),(1.4,0,0),0xffffff,'lamba'); y.isiklar.append((*[float(v) for v in y.dunya((3.6,0,2.35))],1.4,1.0,34))
    y.kutu(4.62,5.50,-1.24,-.82,.06,2.10,BE,pah=.03); y.kutu(4.70,5.42,-1.25,-1.24,1.30,1.78,'siyah','plastik',pah=.004); y.ekr(3,5.06,-1.2515,1.54,.62,.40); [y.buton(4.76+.075*q,-1.24,1.18,c,q!=1) for q,c in enumerate((0x1f9a3c,0xc01a14,0xe8e8e4,0x1a4fa8,0xe0a010,0xe8e8e4,0x1a4fa8))]; y.acil(5.38,-1.24,1.18); y.kat(5.06,-1.02,.9,.45,0,2.1)
    for a in(.8,8.3): y.kutu(a-.55,a+.55,-1.72,-1.36,.20,.24,'gri','izgara',pah=.004); [y.kutu(a+q-.02,a+q+.02,-1.54+w-.02,-1.54+w+.02,0,.21,'gri') for q in(-.5,.5) for w in(-.15,.15)]
    y.boru([(3.6,.2,2.86),(3.6,.2,3.3),(3.6,.9,3.6),(3.6,.9,8.4)],.16,'galvaniz','galvaniz',22); y.k(3.6,.2,2.86,.9,.7,.22,0x3a3230,pah=.03); y.sil(3.6,.2,3.08,.10,.14,'z',0x2c7a78,'boya',20)
    y.kat(3.3,0,3.6,2.0,0,2.3); y.kat(7.4,0,4.3,1.6,0,.9); y.nokta('lamin',5.0,-2.1,0,0); y.ikaz(1.62,-.96,2.86); y.etk(5,2.2,-1.035,2.72,.2); y.cek()
def raf(y,x0,x1,yy,kat=3,derin=1.1,h=1.75,bay=2.7):
    n=round((x1-x0)/bay)
    for i in range(n+1):
        xx=x0+(x1-x0)*i/n
        for s in(-1,1): y.kutu(xx-.05,xx+.05,yy+s*derin/2-.04,yy+s*derin/2+.04,0,kat*h+.3,'mavi','boya',pah=.004); y.k(xx,yy+s*derin/2,0,.14,.14,.01,'koyu')
        [y.boru([(xx,yy-derin/2,.2+k*.8),(xx,yy+derin/2,.7+k*.8)],.012,'mavi','boya',6) for k in range(int(kat*h/.8))]
    for k in range(1,kat):
        for s in(-1,1): y.kutu(x0,x1,yy+s*derin/2-.03,yy+s*derin/2+.03,k*h-.12,k*h,'turuncu',pah=.004)
    rng=np.random.default_rng(int(abs(x0*7+yy*3))+5)
    for i in range(n):
        for k in range(kat):
            if rng.random()<.16: continue
            xm=x0+(x1-x0)*(i+.5)/n; z=k*h; y.palet(xm,yy,z); r=rng.uniform(.34,.52); t=['bobinS','bobinB','bobinS','karton2'][rng.integers(0,4)]
            for q in((-.33,),(.33,)) if r<.0 else ((0,),): y.meta['merdane'].append([round(xm,3),round(yy,3),round(z+.145+.45,3),round(r,3),.9,t,0,1]) # dik bobin
    y.kat((x0+x1)/2,yy,x1-x0+.1,derin+.1,0,kat*h)
def mcc(y,x0,yy,n,yon=0,ek=(2,0,3)): # pano sırası
    for i in range(n): y.pano(x0+.8*i+.4,yy,0,.8,2.0,.5,yon,ekran=EK(ek[(i//3)%len(ek)]) if i%3==1 else None)
    y.kablotava([(x0,yy),(x0+.8*n,yy)],.4,2.5)
def atolye(y,x0,x1,y0,y1):
    h=3.4; t=.1; cam=lambda a,b,c,d,e,f:(y.kutu(a,b,c,d,e,f,0xdfe9ee,'cam',pah=0))
    # duvarlar: alt dolu, üst cam; kapı batı duvarında
    kap=(y1-2.0,y1-.9)
    for a,b in((x0,x1),): y.kutu(a,b,y1-t,y1,0,1.05,0xe4e6e2,'panel',pah=0); cam(a+.05,b-.05,y1-.06,y1-.04,1.05,2.5); y.kutu(a,b,y1-t,y1,2.5,h,0xe4e6e2,'panel',pah=0); [y.kutu(xx-.03,xx+.03,y1-t-.005,y1+.005,1.05,2.5,'koyu',pah=.003) for xx in np.linspace(a+.03,b-.03,8)]; y.kutu(a,b,y1-t-.005,y1+.005,1.04,1.09,'koyu',pah=.003); y.kutu(a,b,y1-t-.005,y1+.005,2.47,2.52,'koyu',pah=.003)
    for a,b in((y0,kap[0]),(kap[1],y1-t)): 
        y.kutu(x0,x0+t,a,b,0,1.05,0xe4e6e2,'panel',pah=0); y.kutu(x0,x0+t,a,b,2.5,h,0xe4e6e2,'panel',pah=0)
        if b-a>1: cam(x0+.04,x0+.06,a+.05,b-.05,1.05,2.5); [y.kutu(x0-.005,x0+t+.005,q-.03,q+.03,1.05,2.5,'koyu',pah=.003) for q in np.linspace(a+.03,b-.03,6)]; y.kutu(x0-.005,x0+t+.005,a,b,1.04,1.09,'koyu',pah=.003); y.kutu(x0-.005,x0+t+.005,a,b,2.47,2.52,'koyu',pah=.003)
        else: y.kutu(x0,x0+t,a,b,1.05,2.5,0xe4e6e2,'panel',pah=0)
    y.kutu(x0,x0+t,*kap,2.2,h,0xe4e6e2,'panel',pah=0); [y.kutu(x0-.02,x0+t+.02,q-.035,q+.035,0,2.24,'koyu') for q in kap]; y.kutu(x0-.02,x0+t+.02,*kap,2.19,2.26,'koyu'); y.kutu(x0-.95,x0-.05,kap[1]-.0,kap[1]+.045,.02,2.18,'mavi',pah=.005); y.boru([(x0-.85,kap[1]-.03,1.0),(x0-.85,kap[1]-.06,1.0),(x0-.75,kap[1]-.06,1.0)],.01,'krom','krom',8)
    y.kutu(x0,x1,y0,y1,h,h+.06,0xf2f2ee,'tavan',pah=0); y.kat((x0+x1)/2,y1-t/2,x1-x0,t,0,h); y.kat(x0+t/2,(y0+kap[0])/2,t,kap[0]-y0,0,h); y.kat(x0+t/2,(kap[1]+y1)/2,t,y1-kap[1],0,h); y.etk(20,x0-.03,kap[0]-.7,1.95,.6,yon=-pi/2); y.nokta('atkapi',x0-1.2,sum(kap)/2,0,0)
    for lx in np.linspace(x0+2.2,x1-2.2,4):
        for ly in(y0+2.6,y1-2.8): z=h-.04; y.kutu(lx-.62,lx+.62,ly-.32,ly+.32,z-.01,z+.03,'beyaz',pah=.004); y.yuzey((lx-.59,ly-.29,z-.012),(0,.58,0),(1.18,0,0),0xffffff,'lamba'); y.isiklar.append((lx,ly,z-.02,1.18,.5))
    # --- eğitim tezgâhları (yüzleri -y), arka arkaya değil yan yana ---
    def ayaklik(bx,by,w=1.7):
        for a in(-w/2+.04,w/2-.04):
            for b in(-.36,.36): y.kutu(bx+a-.02,bx+a+.02,by+b-.02,by+b+.02,.09,.84,0xc3c7c9,'celik'); y.sil(bx+a,by+b,.0,.035,.075,'z','siyah','plastik',14)
            y.kutu(bx+a-.02,bx+a+.02,by+.10,by+.14,.84,2.02,0xc3c7c9,'celik'); y.kutu(bx+a-.018,bx+a+.018,by-.36,by+.36,.18,.22,0xc3c7c9,'celik')
        y.kutu(bx-w/2,bx+w/2,by-.40,by+.40,.84,.875,0xd9d6cc,'ahsap2',pah=.006); y.kutu(bx-w/2+.04,bx+w/2-.04,by-.36,by+.36,.24,.26,'gri'); y.kutu(bx-w/2+.12,bx-w/2+.62,by-.38,by+.3,.44,.82,'mavi',pah=.006); [y.kutu(bx-w/2+.14,bx-w/2+.60,by-.392,by-.38,.455+k*.12,.565+k*.12,'gri',pah=.004) for k in range(3)]; [y.kutu(bx-w/2+.30,bx-w/2+.44,by-.402,by-.392,.53+k*.12,.545+k*.12,'koyu') for k in range(3)]; y.kat(bx,by,w,.8,0,.9)
        y.kutu(bx-w/2-.005,bx+w/2+.005,by+.09,by+.15,2.02,2.06,0xc3c7c9,'celik')
    # A) pnömatik
    TZ=lambda bx,by:y.it((bx,by,0),(0,0,pi)).it((-bx,-by,0))
    bx,by=x0+3.6,y0+5.2; TZ(bx,by); ayaklik(bx,by); py=by+.10
    for k in range(18): y.kutu(bx-.81,bx+.81,py-.018,py,.93+k*.058,.93+k*.058+.052,0xc9cdcf,'celik',pah=.003)
    y.sartlandirici(bx-.68,py-.06,1.15); y.manometre(bx-.68,py-.10,1.28); y.kutu(bx-.46,bx-.34,py-.05,py-.018,1.10,1.22,'koyu','plastik'); 
    for k,(zz,ad) in enumerate(((1.80,'A'),(1.58,'B'))):
        y.it((bx-.30,py-.055,zz)); y.kutu(0,.26,-.024,.024,-.024,.024,0xc3c7c9,'celik',pah=.005); [y.kutu(a,a+.022,-.027,.027,-.027,.027,0x3b3f43,'boya') for a in(-.002,.24)]; [(y.sil(a,0,.027,.006,.014,'z','pirinc','celik',8),y.sil(a,0,.041,.007,.012,'z',0x1b4f9b,'plastik',10)) for a in(.01,.25)]; [y.kutu(a-.012,a+.012,-.034,-.024,-.007,.007,'siyah','plastik') for a in(.05,.21)]; [y.sil(a+.008,-.0345,.0,.0015,.002,'y',0xffb020,'isikli',6) for a in(.05,)]; y.cek()
        y.grup('pn_'+ad,(bx-.04,py-.055,zz),dict(tip='mil',strok=.2)); y.sil(bx-.05,py-.055,zz,.008,.24,'x','krom','krom',12); y.k(bx+.20,py-.055,zz-.018,.03,.036,.036,'galvaniz','celik'); y.kutu(bx+.213,bx+.222,py-.085,py-.025,zz-.05,zz+.03,'sari','boya'); y.ana()
        y.m18(bx+.40,py-.055,zz-.075,'z',L=.05,r=.006); y.kutu(bx+.36,bx+.44,py-.07,py-.018,zz-.05,zz-.044,'galvaniz','celik')
    for k in range(2): zz=1.30; a=bx-.12+k*.30; y.kutu(a-.04,a+.10,py-.06,py-.02,zz-.022,zz+.022,0x9aa2a6,'celik'); y.kutu(a-.085,a-.04,py-.056,py-.024,zz-.018,zz+.018,'siyah','plastik'); y.kutu(a+.10,a+.145,py-.056,py-.024,zz-.018,zz+.018,'siyah','plastik'); y.sil(a-.063,py-.057,zz,.003,.002,'y',0x30ff60 if k==0 else 0x24402c,'isikli',8); y.boru([(a+.0,py-.04,zz+.022),(a+.0,py-.045,zz+.12),(bx-.33,py-.09,zz+.20),(bx-.29,py-.06,1.86-.22*k)],.003,0x1b5fb0,'plastik',6,don=.05); y.boru([(a+.06,py-.04,zz+.022),(a+.06,py-.045,zz+.10),(bx+.02,py-.10,zz+.16),(bx-.05,py-.06,1.86-.22*k)],.003,0x1b5fb0,'plastik',6,don=.05); y.boru([(a+.03,py-.04,zz-.022),(a+.03,py-.05,zz-.09),(bx-.40,py-.09,1.12),(bx-.40,py-.05,1.13)],.003,0x111214,'plastik',6,don=.05)
    y.kutu(bx+.30,bx+.78,py-.06,py-.018,.96,1.14,GOV); [y.buton(bx+.36+k*.07,py-.06,1.05,c,True) for k,c in enumerate((0x1f9a3c,0xc01a14,0xe8e8e4,0x1a4fa8))]; y.acil(bx+.70,py-.06,1.05); y.etk(30,bx+.62,py-.022,1.82,.17); y.nokta('pno',bx,by-.95,0,0); y.nokta('pnoY',bx,py,1.45)
    # B) kumanda
    y.cek().cek(); bx=x0+7.4; TZ(bx,by); ayaklik(bx,by); y.kutu(bx-.80,bx+.80,py-.004,py+.012,.94,1.98,0xf0f0ec,'boya',pah=.003); Zr=(1.78,1.50,1.20)
    for z in Zr[:2]: y.ray(bx-.74,bx+.74,py-.004,z)
    for z in(1.92,1.64,1.36): y.kanal(bx-.76,bx+.76,py-.004,z)
    y.sig(bx-.70,py-.004,1.78,3,ad='k_ana'); y.sig(bx-.60,py-.004,1.78,1,ad='k_sig'); y.kont(bx-.50,py-.004,1.78,'K1'); y.kont(bx-.42,py-.004,1.78,'K2'); y.kont(bx-.34,py-.004,1.78,'K3'); y.termik(bx-.24,py-.004,1.78,'F2'); y.zaman(bx-.14,py-.004,1.78,'KT'); [y.role(bx-.06+k*.018,py-.004,1.78) for k in range(4)]; y.guckay(bx+.10,py-.004,1.78,'k_psu'); y.klemens(bx+.22,py-.004,1.78,60,[0x9aa3a8,0x9aa3a8,0x9aa3a8,0x2c6eb5,0x4a9a3a],'k_klm')
    y.klemens(bx-.70,py-.004,1.50,40,[0x9aa3a8,0x9aa3a8,0x2c6eb5]); y.surucu(bx+.30,py-.004,1.10,ad='k_vfd'); y.kutu(bx-.72,bx+.10,py-.05,py-.004,1.02,1.24,GOV)
    for k,(c,l) in enumerate(((0xc01a14,0),(0x1f9a3c,0),(0x1f9a3c,0),(0x1f9a3c,1),(0xc01a14,1),(0xe0a010,1))): y.buton(bx-.64+k*.09,py-.05,1.13,c,l==1); y.nokta('kb%d'%k,bx-.64+k*.09,py-.065,1.13)
    y.acil(bx-.04,py-.05,1.13); rng=np.random.default_rng(3)
    for k in range(26): a=bx-.70+rng.uniform(0,1.2); b=a+rng.uniform(-.1,.1); z=1.822; y.tel([(a,py-.04,z),(a,py-.055,z+.05),(a,py-.03,1.905)],[0x1a1a1c,0xb3241c,0x1b4f9b][k%3]); y.tel([(b,py-.04,1.738),(b,py-.055,1.70),(b,py-.03,1.655)],[0x1a1a1c,0x1b4f9b,0xb3241c][k%3])
    y.motor(bx+.45,by-.12,.875,.30,'-x',renk='mavi'); y.grup('kum_kasnak',(bx+.20,by-.12,.994),dict(tip='don',eksen='x')); y.torna(bx+.155,by-.12,.994,[(0,0),(.05,0),(.05,.006),(.042,.012),(.05,.018),(.05,.024),(0,.024)],'x','kirmizi','boya',24); y.kutu(bx+.150,bx+.156,by-.128,by-.112,.994+.012,.994+.045,'beyaz','boya'); y.ana(); y.nokta('kum',bx,by-.95,0,0); y.nokta('kumY',bx,py,1.55)
    # C) PLC
    y.cek().cek(); bx=x0+11.2; TZ(bx,by); ayaklik(bx,by); y.kutu(bx-.80,bx+.80,py-.004,py+.012,1.16,1.98,0xf0f0ec,'boya',pah=.003); y.ray(bx-.74,bx+.74,py-.004,1.72); y.kanal(bx-.76,bx+.76,py-.004,1.90); y.kanal(bx-.76,bx+.76,py-.004,1.56); y.sig(bx-.70,py-.004,1.72,2); y.guckay(bx-.64,py-.004,1.72); y.plc(bx-.55,py-.004,1.72,4,'plc'); y.klemens(bx-.20,py-.004,1.72,48,[0x9aa3a8,0x9aa3a8,0xb3241c,0x2c6eb5]); [y.role(bx+.12+k*.018,py-.004,1.72) for k in range(6)]
    y.kutu(bx+.32,bx+.76,py-.05,py-.004,1.30,1.86,GOV); y.kutu(bx+.35,bx+.73,py-.056,py-.05,1.56,1.83,'siyah','plastik'); y.ekr(1,bx+.54,py-.0565,1.695,.34,.23); [y.buton(bx+.38+k*.08,py-.05,1.44,c,l) for k,(c,l) in enumerate(((0x1f9a3c,1),(0xc01a14,0),(0xe8e8e4,1),(0x1a4fa8,1)))]; y.kutu(bx-.72,bx+.24,py-.04,py-.004,1.24,1.44,GOV); [(y.sil(bx-.66+k*.105,py-.052,1.36,.006,.012,'y','krom','krom',10),y.sil(bx-.66+k*.105,py-.044,1.29,.005,.004,'y',0x2cff62 if k in(0,3) else 0x24402c,'isikli',10)) for k in range(9)]
    y.bantk('mini',bx-.75,bx+.60,by-.14,1.0,.16,r=.028,sensor=(),kilavuz=False,ayak=False,motor=0,ip=False,hiz=.18); [y.kutu(a-.012,a+.012,by-.14+s*.10-.012,by-.14+s*.10+.012,.875,.96,0xc3c7c9,'celik') for a in(bx-.6,bx+.45) for s in(-1,1)]; y.m18(bx-.32,by-.02,1.045,'-y',L=.05,r=.006); y.m18(bx+.12,by-.02,1.045,'-y',renk='krom',uc=0x2356a8,L=.05,r=.009); y.k(bx-.32,by-.02,.96,.02,.02,.09,'galvaniz','celik'); y.k(bx+.12,by-.02,.96,.02,.02,.09,'galvaniz','celik'); y.sil(bx-.75,by-.23,.98,.022,.07,'y','siyah','boya',16,ort=True); y.k(bx+.35,by+.02,.94,.05,.14,.05,0xc3c7c9,'celik'); y.grup('plc_itici',(bx+.35,by-.04,1.005),dict(tip='mil',strok=.1,eksen='y')); y.sil(bx+.35,by-.06,1.005,.005,.1,'y','krom','krom',8); y.kutu(bx+.32,bx+.38,by-.066,by-.058,.985,1.03,'mavi','plastik'); y.ana(); y.nokta('plcT',bx,by-.95,0,0); y.nokta('plcY',bx,py,1.6); y.nokta('mini',bx,by-.14,1.0)
    y.cek().cek()
    # iş emri panosu, TPM panosu (batı duvarı iç yüz yerine güney duvar)
    ym=y0+.03
    y.kutu(x0+.9,x0+3.3,ym,ym+.04,.95,2.25,0x8d5a34,'boya',pah=.006); y.yuzey((x0+3.25,ym+.041,1.0),(-2.3,0,0),(0,0,1.2),0xf4f4f0,'isemri',(0,1,1,0)); y.nokta('isemri',x0+2.1,ym+1.25,0,pi); y.nokta('isemriY',x0+2.1,ym,1.6)
    # dolaplar (yedek parça rafı atolye2'de)
    for k in range(4): a=x0+7.7+k*.45; y.kutu(a,a+.44,ym,ym+.48,.08,1.9,'mavi' if k%2 else 'gri',pah=.006); y.kutu(a+.02,a+.42,ym+.48,ym+.492,.1,1.88,'gri' if k%2 else 'mavi',pah=.004); [y.kutu(a+.10,a+.34,ym+.492,ym+.496,1.55+q*.05,1.565+q*.05,'koyu',pah=0) for q in range(5)]; y.k(a+.37,ym+.50,.95,.02,.02,.08,'krom','krom')
    y.kat(x0+8.6,ym+.25,1.85,.5,0,1.9)
    # doğu duvarı: takım panosu + tezgâh
    ex=x1-.03; y.kutu(ex-.03,ex,y0+1.2,y0+5.6,1.05,2.25,0x2f5f8f,'boya',pah=.004); rng=np.random.default_rng(9)
    for k in range(9): q=y0+1.5+k*.22; l=.14+.02*k; y.kutu(ex-.044,ex-.03,q-.012,q+.012,2.12-l,2.12,'krom','krom',pah=.002); y.sil(ex-.044,q,2.12,.022,.014,'x','krom','krom',12); y.sil(ex-.044,q,2.12-l,.018,.014,'x','krom','krom',12) # anahtar takımı
    for k in range(8): q=y0+1.5+k*.17; y.sil(ex-.045,q,1.62,.016,.11,'z',[0xb3241c,0xe0a81c][k%2],'plastik',10); y.sil(ex-.045,q,1.46,.004,.17,'z','krom','krom',8) # tornavidalar
    for k in range(5): q=y0+3.2+k*.24; y.kutu(ex-.05,ex-.03,q-.016,q+.002,1.70,1.86,[0xb3241c,0x1b4f9b][k%2],'plastik',pah=.004); y.kutu(ex-.05,ex-.03,q+.012,q+.030,1.70,1.86,[0xb3241c,0x1b4f9b][k%2],'plastik',pah=.004); y.kutu(ex-.05,ex-.03,q-.006,q+.020,1.85,1.94,'koyu','celik',pah=.004) # penseler
    y.kutu(ex-.055,ex-.03,y0+4.6,y0+4.66,1.35,1.75,'ahsap','ahsap'); y.kutu(ex-.07,ex-.02,y0+4.53,y0+4.73,1.73,1.79,'koyu','celik'); y.kutu(ex-.75,ex,y0+1.0,y0+5.8,.84,.90,'ahsap','ahsap',pah=.008); [y.kutu(ex-.72,ex-.66,q-.03,q+.03,0,.84,'gri') for q in(y0+1.1,y0+3.4,y0+5.7)]; y.kutu(ex-.70,ex-.05,y0+1.2,y0+2.6,.10,.82,'kirmizi',pah=.008); [y.kutu(ex-.712,ex-.70,y0+1.24+j*.68,y0+1.88+j*.68,.13+k*.17,.28+k*.17,0xc4362a,'boya') for j in range(2) for k in range(4)]; y.kat(ex-.37,y0+3.4,.78,4.9,0,.9); y.nokta('tezgah',ex-1.3,y0+3.4,0,-pi/2)
    # LOTO istasyonu + yangın + çıkış levhaları
    y.kutu(ex-.03,ex,y0+6.4,y0+7.1,1.2,1.9,'sari','boya',pah=.006); y.etk(21,ex-.032,y0+6.75,1.72,.30,yon=pi/2) if False else None; [y.kutu(ex-.055,ex-.03,y0+6.5+k*.13,y0+6.57+k*.13,1.42,1.50,'kirmizi','plastik',pah=.004) for k in range(5)]; [y.boru([(ex-.042,y0+6.51+k*.13,1.50),(ex-.042,y0+6.51+k*.13,1.55),(ex-.042,y0+6.56+k*.13,1.55),(ex-.042,y0+6.56+k*.13,1.50)],.004,'krom','krom',7) for k in range(5)]; y.nokta('loto',ex-1.0,y0+6.75,0,-pi/2)
def yap():
    y=Yapi4(); bos=[('g',2.0,6.2,0,4.4),('g',10.2,12.2,0,2.4),('d',9.0,12.6,0,4.2)]
    kabuk(y,W,D,H,HM,6.4,bos,dis=0xe9eae6,altrenk=0xd9dbd8,yuzrenk={'b':0xa81d1b},kiris=0x1f3c96,kolon=0xe6e7e3,asik=0xdfe1de,cati=0xc9cdcc,serit='lacivert',lam=(np.linspace(-28,28,10),np.linspace(-15,15,6),7.25))
    tifdruk(y,-30.6,10.6); dilimleme(y,-29.6,-8.6,0); dilimleme(y,-29.6,-14.4,1); laminasyon(y,-17.0,-8.0); mcc(y,-25.5,18.35,20); atolye(y,14.0,31.9,-18.95,-8.2); import atolye2; atolye2.ekle(y); import bakimalani; bakimalani.ekle(y)
    raf(y,6.0,30.3,17.6); raf(y,6.0,27.6,13.6); raf(y,8.6,30.2,1.6,kat=3)
    TUR=0xe0521c; zemincizgi(y,[(-31,5.4,31,5.4),(-31,2.9,31,2.9),(-31,2.65,31,2.65)],TUR,.09); zemincizgi(y,[(1.9,-18.6,1.9,2.6),(6.3,-18.6,6.3,2.6)],TUR,.09); [zemincizgi(y,[(a,c,b,c),(a,d,b,d),(a,c,a,d),(b,c,b,d)],'sari',.06) for a,b,c,d in((-21.0,-18.8,-9.4,-7.6),(-21.0,-18.8,-15.2,-13.4),(-5.4,-.4,-16.5,-13.0),(-5.4,-.4,-11.0,-5.5))]
    tabela(y,32,2.2,6.6); tabela(y,34,-21.6,-6.2); tabela(y,36,-5.6,-4.9); tabela(y,40,5.0,11.2); tabela(y,38,13.2,-7.4)
    for i,(xx,yy) in enumerate(((-22,4.2),(-8,4.2),(7,4.2),(20,-3.0),(-16,-15.5))): bayrak(y,48+i%2,xx,yy,6.9,pi/2 if i<3 else 0)
    masurarafi(y,-19.9,-11.6); masurarafi(y,-18.3,-11.6); bitmispalet(y,-19.9,-8.5); bitmispalet(y,-19.9,-14.3,2,.16,.24,(4,3)); bitmispalet(y,-4.4,-14.0,3); bitmispalet(y,-2.6,-14.0,2,.17,.3,(3,2),'bobinS'); bitmispalet(y,-1.4,-9.4,1,.40,.85,(1,1),'bobinS'); bitmispalet(y,-3.4,-9.4,1,.38,.85,(1,1),'bobinB'); bitmispalet(y,-3.4,-7.0,1,.41,.85,(1,1),'bobinB')
    # merdane/manşon rafı (yeşil, gri) ve baskül
    for k in range(6): [y.sil(-13.2,-17.6+q*.0,.35+k*.27,.06,1.6,'x',(0x15805a if k%2 else 0x8d9497),'plastik',18) for q in(0,)]; [y.kutu(-13.35+q*1.9-.03,-13.35+q*1.9+.03,-17.9,-17.4,.28+k*.27,.31+k*.27,'beyaz') for q in(0,1)]
    [y.kutu(-13.35+q*1.9-.03,-13.35+q*1.9+.03,-17.95,-17.89,0,2.0,'beyaz') for q in(0,1)]; y.kat(-12.4,-17.65,2.1,.6,0,2.0); y.k(-8.6,-16.6,0,1.2,1.0,.14,'koyu','boya',pah=.02); y.kutu(-9.15,-9.05,-16.2,-16.1,.14,1.15,'lacivert'); y.kutu(-9.25,-8.95,-16.25,-16.05,1.15,1.38,GOV,pah=.02); y.kat(-8.6,-16.6,1.2,1.0,0,.14)
    # duvar levhaları, yangın dolabı, saat
    ys=-D/2+.03
    for i,e in enumerate((0,1,2,3,5,7,8)): y.it((-14+i*.62,ys,1.75),(0,0,pi)); y.etk(e,0,0,0,.5); y.cek()
    y.it((12.9,ys,2.35),(0,0,pi)); y.etk(10,0,0,0,.4); y.cek(); y.it((0.9,ys,1.9),(0,0,pi)); y.etk(7,0,0,0,.5); y.cek(); y.it((-8.6,ys,1.75),(0,0,pi)); y.etk(26,0,0,0,.42); y.cek(); y.it((-8.0,ys,1.75),(0,0,pi)); y.etk(27,0,0,0,.42); y.cek(); y.kutu(-6.6,-5.8,ys-.02,ys+.22,.9,1.7,'kirmizi',pah=.01); y.it((-6.2,ys+.225,1.3),(0,0,pi)); y.etk(19,0,0,0,.4); y.cek()
    # kompresör hattı, tavan boruları, yangın hattı
    y.boru([(-31.5,-18.4,6.4),(31.5,-18.4,6.4)],.06,'kirmizi','boya',14); [y.boru([(xx,-18.4,6.4),(xx,-12,6.75),(xx,12,6.75)],.03,'kirmizi','boya',10) for xx in(-24,-12,0,12,24)]; [y.sil(xx,yy,6.62,.02,.10,'z','pirinc','celik',8) for xx in(-24,-12,0,12,24) for yy in(-10,-5,0,5,10)]; y.kablotava([(-31,6.9),(31,6.9)],.4,5.9); y.kablotava([(9,-18),(9,18)],.4,5.6)
    # forklift + transpalet yeri, bobin arabası
    y.nokta('forklift',9.5,-2.0); y.nokta('usta',-2.0,.6); y.nokta('giris',11.2,-17,0); y.nokta('atMerkez',22.5,-12,0); y.nokta('mcc',-17,16.9,0,pi)
    y.meta['kapi']=[dict(ad='hizli',k='g',a=2.0,b=6.2,h=4.4,tip='rulo'),dict(ad='personel',k='g',a=10.2,b=12.2,h=2.4,tip='cam'),dict(ad='rampa',k='d',a=9.0,b=12.6,h=4.2,tip='rulo2')]; return y
if __name__=='__main__':
    y=yap(); m=sys.argv[1] if len(sys.argv)>1 else 'on'
    print('ucgen',sum(len(q) for g in y.g.values() for v in g.m.values() for q in v[4]),{k:sum(len(q) for v in g.m.values() for q in v[4]) for k,g in y.g.items()},'merdane',len(y.meta['merdane']))
    if m=='on':
        import onizle as o; o.sahne(y); o.isikla(1.0); 
        import bpy
        for ob in bpy.data.objects:
            if any(q in ob.name for q in('|catid','|catii')): ob.hide_render=True
        K=eval(sys.argv[2]) if len(sys.argv)>2 else [((-12,-3,6),(-18,10.6,1.6),24),((-19.4,6.6,1.7),(-20.9,10.6,1.3),24)]; o.cek('/tmp/on.jpg',K,W=int(sys.argv[3]) if len(sys.argv)>3 else 760,H=int(sys.argv[4]) if len(sys.argv)>4 else 500,spp=10)
    else: pisir(y,'ambalaj',W,D,H,zemin=(.34,.56,.70),izg=(40,8,24),yalniz='ao' if m=='ao' else None,spp=int(sys.argv[2]) if len(sys.argv)>2 else 96,px=16,pano=(-2,4,2.4))
