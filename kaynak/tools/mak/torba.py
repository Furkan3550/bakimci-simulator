from ortak import *
FR = 0xe0962a  # baskılı film rengi (yığınlar için)
def _yigin(y, x, yy, z, w, d, h, renk=FR):
    y.kutu(x - w/2, x + w/2, yy - d/2, yy + d/2, z, z + h, renk, 'film_r', pah=.003); y.kutu(x - w/2 + .02, x - w/2 + .05, yy - d/2 - .001, yy + d/2 + .001, z + h*.2, z + h*.5, 0xf6f3ea, 'film_r', pah=0)
# ---------------- WICKET TORBA ----------------
def wicket(y):
    g = .96; BE = 0xe8eaeb; AK = 0x2a6a3c; f = .66; y.it((.3, 0, 0))
    P = [(-4.6, .95, .42, UST), (-3.7, 1.75, .045, UST), (-3.4, .75, .045, ALT), (-3.1, 1.75, .045, UST), (-2.75, .95, .045, ALT), (-2.35, 1.13, .045, UST), (-.50, 1.115, .06, UST), (-.16, 1.172, .002, UST)]
    for a in P[1:-2]: y.merdane(a[0], 0, a[1], a[2], g, 'aluminyum', a[3], True, .016)
    y.merdane(-.50, 0, 1.115, .06, g, 'celik', UST, False, .022); y.merdane(-.50, 0, 1.235, .058, g, 'epdm', ALT, False, .022); y.film('wicket', P, [(0, 6)], 0, .86)
    sehpa(y, -4.6, .95, .42, g, 'bobinB', -1, BE, 1, geni=.55)
    for s in (-1, 1):
        q = s * f; [y.kutu(a, b, q - .03, q + .03, c, d, BE, pah=.008) for a, b, c, d in ((-3.8, -3.64, 0, 1.9), (-3.0, -2.84, 0, 1.9), (-3.8, -2.84, 1.74, 1.9), (-3.8, -2.84, 0, .16))]
        y.lev([(-2.5, 0), (.35, 0), (.35, .82), (.12, .96), (-2.5, .96)], q - .035, q + .035, BE, pah=.01); y.kutu(-2.505, .13, s * (f + .036) - .001, s * (f + .036) + .001, .80, .90, AK, pah=0)
    y.grup('dansor', (-3.4, 0, .75), dict(tip='git', eksen='z', yol=.12)); [y.sil(-3.4, s * .58, .75, .05, .05, 'y', SARI, 'boya', 18, ort=True) for s in (-1, 1)]; y.ana()
    y.kutu(-2.45, -.60, -.52, .52, 1.135, 1.15, 0xbfc5c8, 'celik', pah=.003) if False else None; y.kutu(-2.3, -.62, -.50, .50, 1.14, 1.155, 0xc4cacd, 'celik', pah=.003); y.kutu(-2.3, -.62, -.5, .5, .96, 1.14, ANT, pah=.006)
    # fotosel köprüsü
    y.boru([(-2.05, -.58, 1.0), (-2.05, -.58, 1.45), (-2.05, .58, 1.45), (-2.05, .58, 1.0)], .016, 'krom', 'krom', 10); y.fotosel(-2.05, -.28, 1.36, 0, pi / 2); y.k(-2.05, -.28, 1.40, .05, .05, .06, GRI, pah=.004)
    # zımba (delik) ünitesi
    for s in (-1, 1): y.kutu(-1.62, -1.38, s * .56 - .04, s * .56 + .04, 1.0, 1.72, GRI, pah=.008)
    y.kutu(-1.64, -1.36, -.60, .60, 1.66, 1.80, AK, pah=.012)
    for q in (-.25, -.10): y.silindir(-1.5, q, 1.66, .026, .10, .3, '-z'); y.sil(-1.5, q, 1.16, .012, .18, 'z', 'krom', 'krom', 14); y.sil(-1.5, q, 1.145, .03, .02, 'z', 'celik', 'celik', 16)
    y.boru([(-1.5, -.1, 1.0), (-1.5, -.1, .55), (-1.5, -.9, .4)], .03, 0x3d4643, 'plastik', 10); y.k(-1.5, -1.05, 0, .36, .30, .42, KOYU, pah=.01)
    # besleme servosu
    servo(y, -.50, f + .04, 1.115, 'y', .10); [y.kutu(-.58, -.42, s * .56 - .035, s * .56 + .035, 1.0, 1.36, GRI, pah=.006) for s in (-1, 1)]; [y.silindir(-.50, s * .56, 1.56, .022, .08, .6, '-z') for s in (-1, 1)]
    # kaynak çenesi (kesme-kaynak bıçağı)
    for s in (-1, 1): y.kutu(-.24, -.02, s * .60 - .04, s * .60 + .04, .96, 1.95, GRI, pah=.008); y.sil(-.13, s * .52, 1.2, .016, .66, 'z', 'krom', 'krom', 12)
    y.kutu(-.26, .0, -.64, .64, 1.86, 2.02, AK, pah=.012); y.sil(-.16, 0, 1.115, .05, 1.0, 'y', 0x8b2a20, 'kaucuk', 22, ort=True)
    y.grup('cene', (-.13, 0, 1.30), dict(tip='git', eksen='z', yol=.11)); y.kutu(-.19, -.07, -.50, .50, 1.36, 1.50, 0xaab1b5, 'celik', pah=.005); y.kutu(-.165, -.095, -.48, .48, 1.29, 1.36, 0x9a6a3a, 'celik', pah=.004); y.lev([(-.165, 1.29), (-.095, 1.29), (-.125, 1.235), (-.135, 1.235)], -.47, .47, 0xd8c9a2, 'plastik', pah=.001); [y.sil(-.13, q, 1.50, .02, .30, 'z', 'krom', 'krom', 12) for q in (-.35, .35)]; [y.kablo([(-.13, q, 1.43), (-.13, q, 1.62), (-.05, q + .05, 1.75)], .006, 'turuncu') for q in (-.15, 0, .15)]; y.ana()
    # vakum kolları: dönen yıldız
    cx, cz = .78, 1.16; y.sil(cx, 0, cz, .05, 1.3, 'y', 'celik', 'celik', 20, ort=True); [y.kutu(cx - .09, cx + .09, s * f - .05, s * f + .05, cz - .09, cz + .09, ANT, pah=.01) for s in (-1, 1)]; [y.kutu(cx - .05, cx + .05, s * f - .03, s * f + .03, 0, cz, BE, pah=.008) for s in (-1, 1)]
    y.grup('kol', (cx, 0, cz), dict(tip='don', eksen='y', oran=1)); y.sil(cx, 0, cz, .10, .78, 'y', AK, 'boya', 24, ort=True)
    for i in range(8):
        a = i * pi / 4
        for q in (-.26, .26): c, s_ = math.cos(a), math.sin(a); y.boru([(cx + c * .09, q, cz + s_ * .09), (cx + c * .66, q, cz + s_ * .66)], .014, 'krom', 'krom', 8); [y.sil(cx + c * r - s_ * .012, q, cz + s_ * r + c * .012, .012, .01, 'y', KOYU, 'kaucuk', 8, ort=True) for r in (.35, .5, .64)]
        y.boru([(cx + math.cos(a) * .6, -.30, cz + math.sin(a) * .6), (cx + math.cos(a) * .6, .30, cz + math.sin(a) * .6)], .008, 'celik', 'celik', 6)
    y.ana(); servo(y, cx, f + .05, cz, 'y', .11); y.boru([(cx, .9, cz - .2), (cx, 1.1, .8), (.2, 1.25, .5)], .045, 0x3d4643, 'plastik', 12); kabin(y, -.5, .45, 1.05, 1.6, .08, .95, ANT, 1, 1); y.yazi('VAKUM POMPASI', 0, 1.616, .72, .42, .09, pi, 'levha')
    # wicket istif konveyörü
    for s in (-1, 1): y.kutu(1.35, 4.05, s * .34 - .03, s * .34 + .03, .58, .74, BE, pah=.006); [y.kutu(a - .035, a + .035, s * .34 - .03, s * .34 + .03, 0, .6, BE, pah=.006) for a in (1.5, 2.7, 3.9)]
    y.grup('bantY', (1.35, 0, .745), dict(tip='bant', hiz=.05)); y.kutu(1.38, 4.02, -.30, .30, .735, .745, 0x2a2e31, 'bant', pah=0); y.ana()
    for i in range(6):
        a = 1.62 + i * .44; y.kutu(a - .19, a + .19, -.26, .26, .745, .76, 0xd8dcde, 'plastik', pah=.002); [y.sil(a - .14, q, .76, .0045, .17, 'z', 'krom', 'krom', 6) for q in (-.07, .07)]
        _yigin(y, a + .02, 0, .76, .34, .46, [.03, .10, .10, .11, .10, .10][i])
    y.motor(3.95, .52, .34, .22, '-y'); y.kat(2.7, 0, 2.8, .9, 0, .9)
    korumax(y, 1.28, -f, f, .95, 1.95) if False else None; koruma(y, -.95, 1.42, -f - .07, 1.0, 1.95, n=2); koruma(y, -.95, 1.42, f + .32, 1.0, 1.95, n=2) if False else None
    y.boru([(-2.3, -.9, 0), (-2.3, -.9, 1.25)], .03, GRI, 'boya', 12); y.it((-2.3, -.92, 1.2)); y.hmi(0, 0, 0, 0, kol=False); y.ekranl('torba', 0, -.0575, .25, .36, .23); y.cek()
    kabin(y, -2.4, -.8, .95, 1.5, .08, 1.9, ACIK, 1, 2); y.yazi('TORBA PANO', -1.6, 1.518, 1.68, .5, .12, pi, 'koyu'); ikazk(y, -.13, .5, 2.02); y.sartlandirici(-2.7, -.72, .9)
    y.kat(-1.1, 0, 2.9, 1.45, 0, 2); y.kat(.78, 0, 1.0, 1.4, 0, 1.8); y.kat(-3.3, 0, 1, 1.4, 0, 1.9)
    N = y.nkt; N('acici', -4.6, -.75, .95, d=2.1, b=(.3, -1, .25)); N('dansor', -3.4, -.55, .9, d=1.5); N('fotosel', -2.05, -.35, 1.36, d=.9, b=(-.3, -1, .5)); N('zimba', -1.5, -.4, 1.35, d=1.2, b=(.1, -1, .3)); N('besleme', -.50, -.5, 1.18, d=1.1, b=(-.2, -1, .3)); N('cene', -.13, -.45, 1.33, d=1.1, b=(.15, -1, .25)); N('kol', .78, -.4, 1.4, d=1.7, b=(.25, -1, .3)); N('vakum', 0, 1.65, .6, d=1.7, b=(0, 1, .4)); N('istif', 2.3, -.3, .85, d=1.9, b=(.1, -1, .7)); N('hmi', -2.3, -1.0, 1.42, d=1.1, b=(0, -1, .1)); N('pano', -1.6, 1.55, 1.2, d=1.8, b=(0, 1, .1)); N('fan', -1.5, -1.05, .35, d=1.1, b=(.1, -1, .6))
    y.meta['boy'] = 9.4; y.cek(); return y
# ---------------- DOYPACK / POUCH ----------------
def pouch(y):
    g = 1.16; BE = 0xe9e8e3; AK = 0x6a3d8f; f = .76; y.it((.6, 0, 0)); Zm = 1.06
    P = [(-6.6, 1.0, .46, UST), (-5.6, 1.9, .045, UST), (-5.25, .85, .05, ALT), (-4.9, 1.9, .045, UST), (-4.5, 1.25, .045, ALT), (-4.05, Zm + .05, .05, UST), (-2.2, Zm + .05, .05, UST), (4.5, Zm + .052, .05, UST)]
    for a in P[1:-1]: y.merdane(a[0], 0, a[1], a[2], g, 'aluminyum', a[3], True, .016)
    y.film('pouch', P, [(0, 6)], 0, 1.02); sehpa(y, -6.6, 1.0, .46, g, 'bobinB', -1, BE, 1)
    # dip körüğü bobini (üstte)
    for s in (-1, 1): y.kutu(-3.5, -3.34, s * f - .04, s * f + .04, 0, 2.35, BE, pah=.008); y.kutu(-3.5, -2.3, s * f - .035, s * f + .035, 2.2, 2.35, BE, pah=.008); y.kutu(-2.45, -2.3, s * f - .035, s * f + .035, .9, 2.25, BE, pah=.008)
    Q = [(-3.05, 2.02, .17, UST), (-2.62, 1.75, .035, UST), (-2.55, Zm + .15, .035, ALT), (-2.1, Zm + .075, .02, UST)]; y.merdane(-3.05, 0, 2.02, .17, .22, 'bobinS', -1, False, .03); y.boru([(-3.05, -f, 2.02), (-3.05, f, 2.02)], .028, 'celik', 'celik', 14); [y.merdane(a[0], 0, a[1], a[2], .5, 'aluminyum', a[3], False, .012) for a in Q[1:3]]; y.film('korug', Q, [(0, 0)], 0, .20)
    y.lev([(-4.0, Zm + .12), (-3.3, Zm + .12), (-3.3, Zm + .14), (-4.0, Zm + .14)], -.5, .5, 0xc4cacd, 'celik', pah=.002)
    for s in (-1, 1): q = s * f; [y.kutu(a, b, q - .035, q + .035, c, d, BE, pah=.008) for a, b, c, d in ((-5.7, -5.5, 0, 2.05), (-4.98, -4.8, 0, 2.05), (-5.7, -4.8, 1.9, 2.05), (-5.7, -4.8, 0, .18))]
    y.grup('dansor', (-5.25, 0, .85), dict(tip='git', eksen='z', yol=.14)); [y.sil(-5.25, s * .66, .85, .055, .05, 'y', SARI, 'boya', 18, ort=True) for s in (-1, 1)]; y.ana()
    # uzun şase
    for s in (-1, 1): y.kutu(-4.2, 4.7, s * .66 - .05, s * .66 + .05, .72, .92, BE, pah=.01); y.kutu(-4.2, 4.7, s * .712 - .002, s * .712 + .002, .78, .86, AK, pah=0); [y.kutu(a - .05, a + .05, s * .66 - .05, s * .66 + .05, .04, .74, BE, pah=.008) for a in np.linspace(-4.1, 4.6, 8)]; y.kutu(-4.2, 4.7, s * .66 - .03, s * .66 + .03, .16, .24, BE, pah=.006)
    y.kutu(-4.0, 4.5, -.54, .54, Zm - .03, Zm - .01, 0xc4cacd, 'celik', pah=.002) if False else None
    def ist(ad, x, w, renk, kat, sicak=True):  # kaynak istasyonu: sütunlar + alt/üst çene
        for s in (-1, 1): [y.sil(x + q, s * .62, .92, .022, 1.0, 'z', 'krom', 'krom', 14) for q in (-w/2, w/2)]
        y.kutu(x - w/2 - .05, x + w/2 + .05, -.70, .70, 1.86, 1.96, AK, pah=.01); y.kutu(x - w/2 - .03, x + w/2 + .03, -.68, .68, .94, .99, GRI, pah=.006)
        y.kutu(x - w/2 + .03, x + w/2 - .03, -.55, .55, .99, Zm + .035, 0x9a6a3a if sicak else 0x9fb4c0, 'celik', pah=.004)
        y.grup(ad, (x, 0, 1.25), dict(tip='git', eksen='z', yol=.07)); y.kutu(x - w/2 - .03, x + w/2 + .03, -.68, .68, 1.46, 1.53, GRI, pah=.006); [y.sil(x, q, 1.28, .016, .18, 'z', 'krom', 'krom', 10) for q in (-.4, 0, .4)]; [y.torna(x, q, 1.34, [(.024, 0), (.030, .01), (.024, .02), (.030, .03), (.024, .04), (.030, .05), (.024, .06), (.030, .07), (.024, .08), (.030, .09), (.024, .1)], 'z', 'celik', 'celik', 12) for q in (-.4, 0, .4)]; y.kutu(x - w/2 + .03, x + w/2 - .03, -.55, .55, 1.19, 1.29, 0x9a6a3a if sicak else 0x9fb4c0, 'celik', pah=.004); y.kutu(x - w/2 + .05, x + w/2 - .05, -.54, .54, 1.178, 1.19, 0xd8c9a2, 'plastik', pah=0)
        if sicak: [y.kablo([(x + .04, q, 1.24), (x + .12, q, 1.36), (x + .12, q, 1.6)], .006, 'turuncu') for q in (-.5, .5)]
        y.ana(); [y.boru([(x + w * .2, s * .5, 1.24), (x + w * .2, s * .78, 1.3), (x + w * .2, s * .80, .5)], .012, 0x2f6fb0, 'plastik', 8) for s in ((-1, 1) if not sicak else ())]
    y.etk(6, -1.0, -.718, .5, .16); ist('c_dip1', -1.55, .34, AK, 1); ist('c_dip2', -1.0, .34, AK, 1); ist('c_sog1', -.45, .34, AK, 1, False); ist('c_yan1', .45, .26, AK, 1); ist('c_yan2', .95, .26, AK, 1); ist('c_sog2', 1.45, .26, AK, 1, False)
    # fotosel, besleme nip'leri, zımba, kesme
    y.boru([(.05, -.62, .92), (.05, -.62, 1.5), (.05, .62, 1.5), (.05, .62, .92)], .016, 'krom', 'krom', 10); y.fotosel(.05, -.2, 1.40, 0, pi / 2); y.k(.05, -.2, 1.45, .05, .05, .05, GRI, pah=.004)
    for xx in (2.1, 3.9): y.merdane(xx, 0, Zm, .05, g - .1, 'celik', UST, False, .02); y.merdane(xx, 0, Zm + .105, .048, g - .1, 'epdm', ALT, False, .02); [y.kutu(xx - .07, xx + .07, s * .62 - .035, s * .62 + .035, .92, 1.36, GRI, pah=.006) for s in (-1, 1)]; [y.silindir(xx, s * .62, 1.54, .02, .07, .6, '-z') for s in (-1, 1)]; servo(y, xx, .68, Zm, 'y', .09)
    for s in (-1, 1): y.kutu(2.75, 2.95, s * .60 - .04, s * .60 + .04, .92, 1.6, GRI, pah=.006)
    y.kutu(2.72, 2.98, -.64, .64, 1.54, 1.68, AK, pah=.01); [(y.silindir(2.85, q, 1.54, .024, .08, .3, '-z'), y.sil(2.85, q, 1.10, .014, .14, 'z', 'krom', 'krom', 14)) for q in (-.3, .3)]; y.kutu(2.75, 2.95, -.5, .5, .95, Zm + .03, GRI, 'celik', pah=.004)
    y.kutu(4.28, 4.40, -.58, .58, .95, Zm + .035, GRI, 'celik', pah=.004); y.grup('bicak', (4.34, 0, 1.3), dict(tip='git', eksen='z', yol=.09)); y.kutu(4.30, 4.38, -.58, .58, 1.34, 1.44, GRI, 'celik', pah=.004); y.lev([(4.325, 1.34), (4.355, 1.34), (4.355, 1.20), (4.325, 1.185)], -.55, .55, 'krom', 'krom', pah=.0005); y.ana(); [y.kutu(4.24, 4.44, s * .62 - .04, s * .62 + .04, .92, 1.7, GRI, pah=.006) for s in (-1, 1)]; y.kutu(4.22, 4.46, -.66, .66, 1.62, 1.74, AK, pah=.01); koruma(y, 3.98, 4.7, -.74, .95, 1.74, n=1)
    # çıkış bandı + torbalar
    y.bantk('cikis', 4.75, 6.6, 0, .92, .95, r=.04, sensor=(), kilavuz=False, ip=False, motor=1, renk=0x2f6f4a, hiz=.25)
    for i in range(4): [y.kutu(5.0 + i * .42, 5.0 + i * .42 + .16, q - .11, q + .11, .922, .930 + .004 * i, FR, 'film_r', pah=.001) for q in (-.26, .26)]
    y.it((3.1, -1.9, 0)); konsol(y, 0, 0, 0, 'torba', ACIK, 1); y.cek(); kabin(y, -1.4, 1.6, 1.25, 1.8, .08, 1.95, ACIK, 1, 4); y.yazi('DOYPACK PANO', .1, 1.818, 1.72, .6, .13, pi, 'koyu'); ikazk(y, 1.45, .55, 1.96)
    y.kat(.25, 0, 9.0, 1.5, 0, 2); y.kat(-5.25, 0, 1.0, 1.6, 0, 2)
    N = y.nkt; N('acici', -6.6, -.9, 1.0, d=2.4, b=(.3, -1, .25)); N('dansor', -5.25, -.65, .95, d=1.5); N('korug', -3.05, -.2, 2.02, d=1.6, b=(.2, -1, .1)); N('ucgen', -3.65, -.45, Zm + .15, d=1.3, b=(.1, -1, .6)); N('dip', -1.27, -.6, 1.2, d=1.5, b=(-.1, -1, .25)); N('sogutma', -.45, -.6, 1.2, d=1.3, b=(0, -1, .25)); N('fotosel', .05, -.25, 1.4, d=.9, b=(-.3, -1, .5)); N('yan', .7, -.6, 1.2, d=1.4, b=(.1, -1, .25)); N('besleme', 2.1, -.55, 1.12, d=1.1, b=(-.15, -1, .3)); N('zimba', 2.85, -.5, 1.3, d=1.2); N('kesme', 4.34, -.5, 1.2, d=1.2, b=(.25, -1, .3)); N('cikis', 5.6, -.4, .95, d=1.9, b=(.1, -1, .7)); N('hmi', 3.1, -2.1, 1.35, d=1.4, b=(0, -1, .2)); N('pano', .1, 1.9, 1.2, d=2.0, b=(0, 1, .1)); N('valf', -1.0, -.72, 1.6, d=1.5, b=(0, -1, .2))
    y.meta['boy'] = 13.5; y.cek(); return y
# ---------------- KATLAMA ----------------
def katlama(y):
    g = 1.06; BE = 0xe8eaea; AK = 0xb5651d; f = .72
    P = [(-2.9, 1.0, .46, UST), (-1.95, 1.7, .045, UST), (-1.6, 1.05, .045, ALT), (-1.25, 2.72, .05, UST)]
    for a in P[1:]: y.merdane(a[0], 0, a[1], a[2], g, 'aluminyum', a[3], True, .018)
    y.film('kat1', P + [(-1.10, 2.69, .002, UST)], [(0, 6)], 0, 1.0); sehpa(y, -2.9, 1.0, .46, g, 'bobinB', -1, BE, 1)
    # katlama üçgeni
    A, B_, U_ = np.array((-1.16, -.50, 2.74)), np.array((-1.16, .50, 2.74)), np.array((-.52, 0, 1.72)); n = np.cross(B_ - A, U_ - A); n /= np.linalg.norm(n); n = n if n[2] > 0 else -n
    for d, m, c in ((0, 'krom', 0xdfe3e5), (.006, 'film_r', FR)):
        V = [A + n * d, B_ + n * d, U_ + n * d]; F_ = [(0, 1, 2)] if np.dot(np.cross(V[1] - V[0], V[2] - V[0]), n) > 0 else [(0, 2, 1)]; y.ekle(m, V, [n] * 3, [(0, 0), (1, 0), (.5, 1)], F_, C(c)); y.ekle(m, V, [-n] * 3, [(0, 0), (1, 0), (.5, 1)], [(a, c_, b) for a, b, c_ in F_], C(c))
    for q in (A, B_): y.boru([tuple(q), tuple(U_)], .014, 'krom', 'krom', 10)
    y.sil(-.52, 0, 1.70, .022, .05, 'z', 'krom', 'krom', 14, ort=True)
    Q = [(-.505, 1.70, .004, UST), (-.47, 1.25, .05, ALT), (.35, 1.25, .05, UST), (.75, .75, .09, ALT), (1.15, 1.55, .045, UST), (1.62, 1.15, .05, ALT), (2.3, 1.0, .36, UST)]
    for i, a in enumerate(Q[1:-1], 1): y.merdane(a[0], 0, a[1], a[2], .62, 'celik' if i == 3 else 'epdm' if i == 5 else 'aluminyum', a[3], True, .016)
    y.merdane(-.47 + .102, 0, 1.25, .05, .62, 'epdm', UST, True, .016); y.merdane(.75, 0, .75 + .155, .063, .6, 'epdm', -1, False, .02); y.film('kat2', Q, [(0, 6)], 0, .50)
    sehpa(y, 2.3, 1.0, .36, .62, 'bobinB', -1, BE, 1)
    for s in (-1, 1):
        q = s * f; [y.kutu(a, b, q - .035, q + .035, c, d, BE, pah=.008) for a, b, c, d in ((-2.05, -1.87, 0, 1.85), (-1.42, -1.16, 0, 2.95), (-2.05, -.3, 0, .18), (-.55, -.33, 0, 1.45), (-1.3, -.33, 1.32, 1.45))]; q = s * .42; [y.kutu(a, b, q - .03, q + .03, c, d, BE, pah=.008) for a, b, c, d in ((.27, .45, 0, 1.4), (.66, .84, 0, 1.1), (1.06, 1.24, 0, 1.7), (.27, 1.24, 0, .16), (1.56, 1.68, .1, 1.25))]
        y.kutu(-.55, .45, s * .5 - .0, s * .5 + .0, 0, 0, BE) if False else None
    y.kutu(-1.44, -1.14, -.78, .78, 2.86, 2.98, AK, pah=.01); y.yazi('KATLAMA', -1.29, -.782, 2.92, .26, .08, stil='turuncu'); y.motor(.75, .72, .42, .28, '-y', renk=AK); y.silindir(.75, .36, 1.35, .02, .08, .5, '-z'); y.silindir(.75, -.36, 1.35, .02, .08, .5, '-z')
    for s in (-1, 1): e = s * .53; y.kutu(-1.86, -1.72, e - .03, e + .03, 1.42, 1.47, KOYU, 'plastik', pah=.004); y.kutu(-1.86, -1.72, e - .03, e + .03, 1.64, 1.69, KOYU, 'plastik', pah=.004); y.kutu(-1.74, -1.70, e - .03, e + .03, 1.42, 1.69, KOYU, 'plastik', pah=.004)
    konsol(y, .3, -1.6, 0, 'gergi', ACIK, 1); ikazk(y, -1.29, .5, 2.98); kabin(y, -1.2, .4, 1.25, 1.75, .08, 1.9, ACIK, 1, 2); y.yazi('KATLAMA PANO', -.4, 1.768, 1.68, .5, .12, pi, 'koyu'); y.kat(-1.2, 0, 1.9, 1.6, 0, 2.9); y.kat(.75, 0, 1.2, 1.0, 0, 1.7)
    N = y.nkt; N('acici', -2.9, -.85, 1.0, d=2.3, b=(.3, -1, .25)); N('kenar', -1.78, -.55, 1.55, d=1.2, b=(.2, -1, .2)); N('ucgen', -.85, -.25, 2.25, d=1.7, b=(.75, -1, .3)); N('burun', -.52, -.1, 1.72, d=1.0, b=(.7, -1, .3)); N('nip', -.42, -.3, 1.25, d=1.1, b=(.3, -1, .3)); N('cekme', .75, -.35, .82, d=1.2); N('temas', 1.62, -.35, 1.15, d=1.1, b=(-.1, -1, .25)); N('sarici', 2.3, -.6, 1.0, d=2.0, b=(-.3, -1, .25)); N('hmi', .3, -1.8, 1.35, d=1.4, b=(0, -1, .2)); N('pano', -.4, 1.8, 1.2, d=1.9, b=(0, 1, .1))
    y.meta['boy'] = 7; return y
# ---------------- SICAK İĞNELİ MİKROPERFORASYON ----------------
def mikroperf(y):
    g = 1.92; BE = 0xe6e8ea; AK = 0xa8322a; f = 1.16
    P = [(-2.9, 1.1, .50, UST), (-1.85, 1.95, .05, UST), (-1.4, 1.0, .05, ALT), (-.75, 1.62, .05, UST), (-.05, 1.275, .125, UST), (.65, 1.62, .05, UST), (1.15, 1.05, .16, ALT), (1.75, 1.75, .05, UST), (2.2, 1.35, .05, ALT), (2.95, 1.1, .42, UST)]
    for i, a in enumerate(P[1:-1], 1): y.merdane(a[0], 0, a[1], a[2], g, 'kaucuk' if i == 4 else 'krom' if i == 6 else 'epdm' if i == 8 else 'aluminyum', a[3], i != 4, .02)
    y.film('perfo', P, [(0, 6)], 0, 1.80); sehpa(y, -2.9, 1.1, .50, g, 'bobinB', -1, BE, 1, geni=.7); sehpa(y, 2.95, 1.1, .42, g, 'bobinB', -1, BE, 1, geni=.7)
    # iğneli merdane
    cz = 1.275 + .125 + .118; y.sil(-.05, 0, cz, .035, g + .3, 'y', 'celik', 'celik', 18, ort=True)
    y.grup('igne', (-.05, 0, cz), dict(tip='don', eksen='y', oran=-1)); y.sil(-.05, 0, cz, .102, g - .1, 'y', 0xb07a45, 'celik', 30, ort=True)
    for i in range(18):
        for j in range(44):
            a = 2 * pi * i / 18 + (j % 2) * pi / 18; q = -.90 + j * 1.8 / 43; c, s_ = math.cos(a), math.sin(a); r0, r1 = .101, .116; V = [(-.05 + c * r0 - s_ * .0022, q, cz + s_ * r0 + c * .0022), (-.05 + c * r0 + s_ * .0022, q - .002, cz + s_ * r0 - c * .0022), (-.05 + c * r0, q + .0025, cz + s_ * r0), (-.05 + c * r1, q, cz + s_ * r1)]; y.ekle('krom', V, [(c, 0, s_)] * 4, [(0, 0)] * 4, [(0, 1, 3), (1, 2, 3), (2, 0, 3)], C('krom'))
    y.ana()
    for s in (-1, 1):
        q = s * f; y.lev([(-.55, 0), (.45, 0), (.45, 1.9), (.25, 2.1), (-.35, 2.1), (-.55, 1.9)], q - .04, q + .04, BE, pah=.012); y.sil(-.05, q + s * .03, cz, .10, .12, 'y', AK, 'boya', 24, ort=True); [y.kutu(a, b, q - .035, q + .035, c, d, BE, pah=.008) for a, b, c, d in ((-1.95, -1.75, 0, 2.1), (-1.48, -1.32, 0, 1.15), (-1.95, 1.9, 0, .2), (1.02, 1.28, 0, 1.3), (1.66, 1.84, 0, 1.9), (2.13, 2.27, .1, 1.45))]; y.silindir(.2, s * 1.05, 1.95, .03, .12, .5, '-z')
    y.kutu(-.60, .50, -1.12, 1.12, 2.02, 2.16, AK, pah=.012); y.yazi('SICAK İĞNE 110-140 °C', -.05, -1.122, 2.09, .9, .10, stil='kirmizi'); koruma(y, -.50, .40, -f - .06, .55, 1.98, n=1); y.etk(6, .9, -f - .04, .7, .16)
    y.sil(-.05, f + .16, cz, .055, .14, 'y', 'pirinc', 'celik', 18); y.kablo([(-.05, f + .25, cz), (-.05, f + .40, cz + .2), (-.05, f + .30, 2.2)], .014, 'turuncu')
    boruh(y, [(1.15, f - .1, 1.05), (1.15, f + .15, 1.05), (1.15, f + .15, .3)], .025, 0x2f6fb0); y.motor(.62, f + .25, .55, .30, '-y', renk=AK); y.k(-.05, .2, 2.16, .5, .5, .32, 0xc6cbcd, pah=.02); y.boru([(-.05, .2, 2.48), (-.05, .2, 3.2), (-.05, 1.6, 3.2)], .11, 'galvaniz', 'galvaniz', 16)
    konsol(y, .9, -2.2, 0, 'sicaklik', ACIK, 1); ikazk(y, -.4, -1.0, 2.16); kabin(y, -1.4, .2, 1.75, 2.25, .08, 1.9, ACIK, 1, 2); y.yazi('PERFORASYON PANO', -.6, 2.268, 1.68, .6, .12, pi, 'koyu'); y.kat(-.05, 0, 1.1, 2.5, 0, 2.1); y.kat(-1.6, 0, .7, 2.5, 0, 2.1); y.kat(1.5, 0, 1.3, 2.5, 0, 1.9)
    N = y.nkt; N('acici', -2.9, -1.25, 1.1, d=2.7, b=(.3, -1, .25)); N('igne', -.05, -.7, cz, d=1.4, b=(.25, -1, .35)); N('firca', -.05, -.7, 1.22, d=1.3, b=(.3, -1, -.05)); N('isitici', -.05, f + .25, cz, d=1.4, b=(.3, 1, .2)); N('sogutma', 1.15, -.95, 1.05, d=1.5, b=(.2, -1, .25)); N('baski', .2, -1.05, 1.9, d=1.3, b=(.2, -1, .1)); N('davlumbaz', -.05, .2, 2.4, d=2.2, b=(.2, -1, .3)); N('sarici', 2.95, -1.2, 1.1, d=2.6, b=(-.3, -1, .25)); N('hmi', .9, -2.4, 1.35, d=1.4, b=(0, -1, .2)); N('pano', -.6, 2.3, 1.2, d=2.0, b=(0, 1, .1))
    y.meta['boy'] = 7.5; return y
