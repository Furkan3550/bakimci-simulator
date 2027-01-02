from ortak import *
# ---------------- TİFDRUK (eski ayrıntılı model, bütün üniteler gerçek geometri) ----------------
def _eski():
    s = open('/home/claude/assets/work/hol_ambalaj.py').read(); i = s.index('def bobinaci'); j = s.index('def mil(')
    s = s[i:j].replace("    if i==0: y.grup('unite',(xu,yc,0))\n", '').replace("def BB(q): y.bos=bool(q) and i>0; y.cur='unite' if q else 'sabit'", "def BB(q): pass")
    import re
    s = re.sub(r"P0=y\.pivot\['unite'\];.*\n", "pass\n", s); s = s.replace("y.grup('dansor_ac'", "y.grup('dansor'")
    g = dict(globals()); g.update(GOV=0xd8dad6, KIR=0xa81c24, FUM=0x26292d, NU=TN, MUR=[0xf2f2ee, 0xf0b010, 0xe8690c, 0xae1016, 0x6a3a18, 0x101012, 0xcfd3cc, 0xe6dfc2, 0xcfd3cc, 0xe6dfc2, 0xcfd3cc]); exec(s, g); return g
TN = 8
def tifdruk(y, n=8):
    global TN; TN = n; g = _eski(); xe = 6.9 + 2.4 * n; L = xe + 5.2; y.it((-L / 2, 0, 0)); g['tifdruk'](y, 0, 0)
    U = lambda q, i=2: 6.9 + 2.4 * i + q
    y.nkt('acici', 1.9, -.9, 1.35, d=3.0, b=(.35, -1, .25)); y.nkt('ekleme', 3.16, -.55, 1.55, d=1.5, b=(-.3, -1, .45)); y.nkt('dansor', 4.95, -.72, 1.55, d=1.9); y.nkt('kenar', 4.62, -.56, 1.68, d=1.2, b=(.3, -1, .25)); y.nkt('yukhucre', 5.65, -.84, 1.72, d=1.0)
    y.nkt('silindir', U(1.0), -.45, .82, d=1.35, b=(.05, -1, .25)); y.nkt('tekne', U(1.15), -.55, .58, d=1.2, b=(.1, -1, .55)); y.nkt('rakle', U(.84), -.55, .90, d=1.0, b=(-.25, -1, .45)); y.nkt('presor', U(1.0), -.5, 1.06, d=1.1, b=(.1, -1, .3)); y.nkt('esa', U(.85), -.5, 1.17, d=1.0, b=(-.2, -1, .4))
    y.nkt('register', U(.08), -.34, 1.18, d=1.1, b=(-.5, -1, .5)); y.nkt('kompansator', U(.22), .9, 1.62, d=1.4, b=(.2, 1, .3)); y.nkt('kurutma', U(1.64), -.75, 2.62, d=2.2, b=(.2, -1, .05)); y.nkt('fan', U(1.05), 0, 4.45, d=2.4, b=(.3, -1, .35)); y.nkt('sogutma', U(1.66), -.8, 3.72, d=1.6, b=(.3, -1, .1))
    y.nkt('kazan', U(.62), -1.45, .5, d=1.3, b=(.25, -1, .7)); y.nkt('viskozite', U(1.10), -1.48, 1.0, d=1.0); y.nkt('panel', U(1.95), -1.15, 1.45, d=1.0); y.nkt('kamera', xe + .85, -.12, 2.0, d=1.6, b=(.2, -1, .05)); y.nkt('kursu', xe + 1.0, -3.2, 1.15, d=2.2, b=(0, -1, .35)); y.nkt('sarici', xe + 3.95, -.9, 1.35, d=3.0, b=(-.35, -1, .25))
    y.nkt('hmi', xe + 1.0, -3.3, 1.35, d=1.6, b=(0, -1, .2)); y.meta['boy'] = L
    # gaz (LEL) algılayıcı + egzoz
    for i in range(1, n, 3): a = U(1.9, i); y.k(a, -.86, 3.30, .10, .09, .14, 0xd8dcde, pah=.008); y.sil(a, -.86, 3.25, .022, .05, 'z', 'celik', 'celik', 14); y.yazi('LEL', a, -.907, 3.40, .08, .03, stil='kirmizi'); y.kablo([(a, -.82, 3.44), (a, -.80, 3.7), (a + .2, -.72, 3.85)], .005)
    y.nkt('lel', U(1.9, 1), -.9, 3.34, d=1.0, b=(.2, -1, .1)); panosira(y, 8.0, 3.45, 9, pi * 0 + pi, (1, 4), 'TP'); y.cek(); return y
def tifdruk6(y): return tifdruk(y, 6)

# ---------------- FLEKSO (merkezi tamburlu, 8 renk) ----------------
def flekso(y):
    g = 1.30; f = .88; R = 1.10; Z = 2.05; BE = 0xeceded; AK = 0x24508f
    y.it((-1.4, 0, 0))
    # film yolu
    P = [(-7.6, 1.05, .48, UST), (-6.55, 1.95, .05, UST), (-6.0, 1.05, .05, ALT), (-5.45, 2.15, .05, UST), (-4.75, 2.15, .05, UST), (-4.45, 1.15, .10, ALT), (-3.75, .36, .05, ALT), (-.80, .36, .06, ALT), (-.34, .80, .085, ALT), (0, Z, R, UST), (.36, .78, .07, ALT), (3.15, .55, .07, ALT), (3.15, 4.72, .07, UST)]
    T = [(3.9, 4.80, .045, UST), (4.7, 4.84, .045, UST), (5.5, 4.86, .045, UST), (6.3, 4.84, .045, UST), (7.1, 4.80, .045, UST), (7.85, 4.66, .07, UST), (7.75, 3.55, .15, ALT), (8.25, 3.15, .15, UST), (8.0, 2.15, .05, ALT), (9.15, 2.05, .05, UST), (9.55, 1.15, .10, ALT), (10.1, 1.75, .05, UST), (10.55, 1.5, .05, ALT), (11.3, 1.05, .40, UST)]
    tur = {0: None, 9: None, 5: 'celik', 8: 'epdm', 10: 'krom'}
    for i, a in enumerate(P):
        if i == 9: y.merdane(a[0], 0, a[1], R, g + .06, 'krom', UST, False, .10)
        elif i: y.merdane(a[0], 0, a[1], a[2], g, tur.get(i, 'aluminyum'), a[3], True, .018)
    for i, a in enumerate(T[:-1]): y.merdane(a[0], 0, a[1], a[2], g, 'krom' if i in (6, 7) else 'celik' if i == 10 else 'aluminyum', a[3], True, .02)
    y.merdane(-4.45, 0, 1.15 + .175, .075, g - .02, 'epdm', -1, False, .02); y.merdane(9.55, 0, 1.15 + .175, .075, g - .02, 'epdm', -1, False, .02)
    # aşamalar: tambur üstünde renkler birikir
    kes = [(0, 0), (9, 1), (10, 6)]; R_ = P + T; y.film('flekso', R_, kes, 0, 1.22)
    sehpa(y, -7.6, 1.05, .48, g, 'bobinS', -1, BE, 1); sehpa(y, 11.3, 1.05, .40, g, 'bobinB', -1, BE, 1)
    # giriş grubu çerçevesi (kenar kılavuz, korona, çekme)
    for s in (-1, 1):
        q = s * .80; [y.kutu(a, b, q - .035, q + .035, c, d, BE, pah=.008) for a, b, c, d in ((-6.7, -6.5, 0, 2.1), (-4.72, -4.25, 0, 1.55), (-6.7, -4.25, 0, .22), (-5.55, -4.6, 2.05, 2.25), (-4.72, -4.6, 1.5, 2.25), (-5.55, -5.43, .2, 2.25))]
    y.kutu(-5.35, -4.85, -.70, .70, 2.34, 2.62, 0x8d9497, 'celik', pah=.01); [y.kutu(-5.25 + k * .1, -5.22 + k * .1, -.62, .62, 2.245, 2.345, 'krom', 'celik', pah=0) for k in range(4)]; y.boru([(-5.1, .4, 2.62), (-5.1, .4, 3.0), (-5.1, 1.5, 3.0)], .07, 'galvaniz', 'galvaniz', 14); y.yazi('YÜKSEK GERİLİM|KORONA', -5.1, -.705, 2.48, .30, .16, stil='uyari')
    for s in (-1, 1): e = s * .62; y.kutu(-5.0, -4.84, e - .035, e + .035, 1.98, 2.03, KOYU, 'plastik', pah=.004); y.kutu(-5.0, -4.84, e - .035, e + .035, 2.27, 2.32, KOYU, 'plastik', pah=.004); y.kutu(-4.86, -4.82, e - .035, e + .035, 1.98, 2.32, KOYU, 'plastik', pah=.004)
    y.motor(-4.45, 1.05, .8, .30, '-y', renk=AK); y.kat(-5.5, 0, 2.6, 1.9, 0, 2.3)
    # ana gövde: tahrik tarafı dolu levha, operatör tarafı açık çerçeve
    y.lev([(-2.75, 0), (2.75, 0), (2.75, 3.55), (2.45, 3.9), (-2.45, 3.9), (-2.75, 3.55)], f - .05, f + .05, BE, pah=.014)
    for a, b, c, d in ((-2.75, -2.45, 0, 3.7), (2.45, 2.75, 0, 3.7), (-2.75, 2.75, 3.55, 3.9), (-2.75, 2.75, 0, .22)): y.kutu(a, b, -f - .05, -f + .05, c, d, BE, pah=.012)
    y.kutu(-2.756, 2.756, -f - .056, -f - .05, 3.60, 3.76, AK, pah=0); y.yazi('FLEKSO 8 RENK', 0, -f - .058, 3.68, 1.5, .14, stil='mavi')
    y.lev([(-.42, .22), (.42, .22), (.30, Z - .3), (.30, Z + .3), (.20, 3.6), (-.20, 3.6), (-.30, Z + .3), (-.30, Z - .3)], -f - .04, -f + .04, BE, pah=.012); y.sil(0, -f - .0, Z, .26, .20, 'y', ANT, 'boya', 36, ort=True); y.sil(0, -f - .10, Z, .11, .16, 'y', 'celik', 'celik', 24, ort=True); [y.civata(math.cos(a) * .2, -f - .105, Z + math.sin(a) * .2, .013, 'y') for a in np.arange(.3, 6.4, pi / 4)]
    for s in (-1, 1): y.kutu(-2.7, 2.7, s * (f - .07) - .0, s * (f - .07) + .0, 0, 0, BE) if False else None
    # renk grupları
    rp, ra = .085, .075
    for i in range(8):
        sg = -1 if i < 4 else 1; k = i if i < 4 else 7 - i; dz = (-.72, -.24, .24, .72)[k]; x = math.sqrt((R + rp) ** 2 - dz * dz) * sg; z = Z + dz; c = MUREKKEP[[0, 1, 2, 3, 4, 5, 6, 7][i]]
        xa = x + sg * (rp + ra); y.merdane(x, 0, z, rp, 1.24, 'klise%d' % i, ALT, True, .03); y.merdane(xa, 0, z, ra, 1.26, 'aniloks', UST, True, .03)
        xh = xa + sg * (ra + .055); y.lev([(xh - sg * .055, z - .055), (xh + sg * .05, z - .075), (xh + sg * .07, z), (xh + sg * .05, z + .075), (xh - sg * .055, z + .055)], -.63, .63, 0xb9c4cc, 'celik', pah=.004)
        for s in (-1, 1): y.kutu(xh - .06, xh + .06, s * .645 - .012, s * .645 + .012, z - .08, z + .08, KOYU, 'kaucuk', pah=.003)
        for zz in (z - .055, z + .055): y.kutu(xh - sg * .062 - .004, xh - sg * .05 + .004, -.62, .62, zz - .002, zz + .002, 'krom', 'krom', pah=0)
        # kızak ve yataklar
        for s in (-1, 1):
            q = s * (f - .02) if s < 0 else s * (f - .10); a, b = sorted((sg * .98 if abs(dz) > .5 else sg * 1.16, sg * 2.45)); y.kutu(a, b, q - .03, q + .03, z - .145, z - .105, ANT, pah=.004)
            for xx, w in ((x, .075), (xa, .07)): y.kutu(xx - w, xx + w, s * .70 - .035, s * .70 + .035, z - .10, z + .075, 0x6b7378, 'boya', pah=.008)
            y.sil(min(xh, xh + sg * .30) + .0, s * .70, z - .085, .02, .32, 'x', 'krom', 'krom', 12)
        servo(y, xa, f + .05, z, 'y', .085); servo(y, x, f + .05, z + .0, 'y', .075) if False else None
        # hortumlar + mürekkep
        y.boru([(xh + sg * .06, -.50, z - .05), (xh + sg * .22, -.60, z - .16), (sg * 2.36, -.72, z - .30), (sg * 2.36, -1.05, .9), (sg * (1.0 + k * .42), -1.40, .75)], .016, c if i not in (4,) else 0x222426, 'plastik', 8)
        bx = sg * (1.0 + k * .42); y.torna(bx, -1.50, .10, [(0, 0), (.165, 0), (.18, .01), (.185, .30), (.195, .305), (.195, .32), (.175, .32), (.17, .03), (0, .03)], 'z', 0xc9ced0, 'krom', 26); y.sil(bx, -1.50, .36, .168, .004, 'z', c, 'murekkep', 24); y.k(bx, -1.50, .42, .10, .10, .05, GRI, pah=.006); y.sil(bx, -1.50, .47, .05, .17, 'z', AK, 'boya', 18); y.sil(bx, -1.5, .15, .009, .32, 'z', 'krom', 'krom', 8); [y.sil(bx + math.cos(t) * .15, -1.5 + math.sin(t) * .15, .03, .03, .025, 'x', KOYU, 'plastik', 10, ort=True) for t in (.7, 2.3, 3.9, 5.5)]; y.kat(bx, -1.5, .4, .4, 0, .7)
    # renk arası kurutucular
    for sg in (-1, 1):
        for dz in (-.48, 0, .48, .98):
            a = math.asin(dz / (R + .16)); cx, cz = sg * math.cos(a) * (R + .15), Z + dz; nx, nz = sg * math.cos(a), math.sin(a); tx, tz = -nz, nx; Q = [(cx - nx * .11 + tx * .07 * q, cz - nz * .11 + tz * .07 * q) for q in (-1, 1)] + [(cx + nx * .13 + tx * .045 * q, cz + nz * .13 + tz * .045 * q) for q in (1, -1)]; y.lev(Q, -.64, .64, 0xa9b0b4, 'celik', pah=.003)
    for sg in (-1, 1): y.boru([(sg * 1.9, f + .25, 1.1), (sg * 1.9, f + .25, 3.6), (sg * 1.9, f + .25, 4.2), (sg * .8, f + .5, 4.5)], .12, 'galvaniz', 'galvaniz', 18)
    # uç koruma kapakları
    for sg in (-1, 1): korumax(y, sg * 2.80, -f, f, .25, 1.85); korumax(y, sg * 2.80, -f, f, 1.90, 3.5)
    koruma(y, -2.44, -.45, -f - .02, .25, 3.5, n=1); koruma(y, .45, 2.44, -f - .02, .25, 3.5, n=1)
    y.kat(0, 0, 5.6, 1.9, 0, 3.9)
    # tambur su sıcaklık ünitesi
    kabin(y, -1.9, -.9, 1.55, 2.25, .08, 1.35, ACIK, 1, 1); y.yazi('TAMBUR SICAKLIK|ÜNİTESİ', -1.4, 2.268, 1.05, .5, .16, pi, 'mavi'); boruh(y, [(-1.2, 1.55, .9), (-1.2, 1.15, .9), (-1.2, 1.15, Z), (0, 1.15, Z), (0, 1.0, Z)], .035, 0x2f6fb0); boruh(y, [(-1.6, 1.55, .7), (-1.6, 1.25, .7), (-1.6, 1.25, Z + .1), (0, 1.25, Z + .1), (0, 1.1, Z + .05)], .035, 0xb03428)
    # köprü + kurutma tüneli
    for xx in (2.98, 3.32): [y.kutu(xx - .05, xx + .05, s * f - .05, s * f + .05, 0, 4.95, BE, pah=.008) for s in (-1, 1)]
    for s in (-1, 1): y.kutu(2.9, 8.5, s * f - .05, s * f + .05, 4.38, 4.52, BE, pah=.01); [y.kutu(a - .06, a + .06, s * f - .05, s * f + .05, 0, 4.4, BE, pah=.01) for a in (7.55, 8.45)]
    y.kutu(3.55, 7.45, -f + .07, f - .07, 4.93, 5.45, 0xd9dcdd, 'boya', pah=.02); y.kutu(3.55, 7.45, -f + .07, f - .07, 4.55, 4.76, 0xb4babd, 'celik', pah=.01); [y.kutu(3.7 + k * .95, 4.5 + k * .95, -f + .05, -f + .072, 4.98, 5.40, 0xc6cbcd, pah=.006) for k in range(4)]; y.kutu(3.55, 7.45, -f + .066, -f + .07, 5.12, 5.22, AK, pah=0)
    for a in (4.3, 6.4): y.k(a, .2, 5.45, .7, .7, .45, 0xc6cbcd, pah=.02); y.motor(a, -.35, 5.47, .28, 'y', renk=AK); y.boru([(a, .2, 5.9), (a, .2, 6.5), (a, 1.6, 6.5)], .15, 'galvaniz', 'galvaniz', 18)
    y.kat(8.0, 0, 1.1, 1.9, 0, 4.4); y.kat(3.15, 0, .5, 1.9, 0, 4.9)
    # soğutma merdaneleri hortumu, kamera, çekme, sarıcı gergi
    for z, x in ((3.55, 7.75), (3.15, 8.25)): boruh(y, [(x, f - .02, z), (x, f + .18, z), (x, f + .18, 1.0)], .022, 0x2f6fb0)
    y.kutu(8.5, 8.8, -.7, .7, 2.42, 2.50, GRI); y.kutu(8.55, 8.75, -.20, .04, 2.26, 2.44, KOYU, 'plastik', pah=.01); y.sil(8.65, -.08, 2.19, .034, .07, 'z', KOYU, 'plastik', 20); [y.kutu(8.65 + s * .15 - .02, 8.65 + s * .15 + .02, -.25, .1, 2.2, 2.24, 0xfff6e0, 'isikli') for s in (-1, 1)]; [y.kutu(8.5, 8.58, s * .76 - .03, s * .76 + .03, 2.0, 2.5, GRI) for s in (-1, 1)]
    for s in (-1, 1): q = s * .80; [y.kutu(a, b, q - .035, q + .035, c, d, BE, pah=.008) for a, b, c, d in ((9.38, 9.72, 0, 1.55), (10.0, 10.2, 0, 1.95), (9.05, 9.25, 0, 2.2), (9.05, 10.65, 0, .22), (10.45, 10.65, 0, 1.6))]; y.kutu(10.02, 10.18, q - .05, q + .05, 1.64, 1.70, 0xd8b020, 'boya', pah=.006)
    y.motor(9.55, 1.05, .8, .30, '-y', renk=AK); y.kat(9.85, 0, 1.7, 1.9, 0, 2.1)
    konsol(y, 6.0, -2.35, 0, 'kamera', ACIK, 3); ikazk(y, 2.6, -f + .2, 3.9); panosira(y, 2.2, 3.1, 8, pi, (1, 5), 'FP'); y.sartlandirici(-3.2, -.95, 1.0); y.kat(-3.2, -.95, .2, .2, 0, 1.1)
    N = y.nkt; N('acici', -7.6, -.95, 1.05, d=2.8, b=(.3, -1, .25)); N('korona', -5.1, -.75, 2.45, d=1.5, b=(.1, -1, .1)); N('kenar', -4.9, -.62, 2.15, d=1.3, b=(.2, -1, .0)); N('tambur', 0, -.6, Z + .55, d=3.0, b=(.0, -1, .1)); N('presmerdane', -.34, -.6, .80, d=1.6, b=(-.1, -1, .1)); N('klise', -1.165, -.55, Z + .24, d=1.5, b=(-.15, -1, .15)); N('aniloks', -1.33, -.55, Z + .24, d=1.3, b=(-.3, -1, .2)); N('hazne', -1.47, -.6, Z + .24, d=1.2, b=(-.45, -1, .25)); N('arakurutma', -1.24, -.6, Z + 0, d=1.5, b=(-.2, -1, .1)); N('tambursu', -1.4, 2.3, 1.0, d=2.2, b=(-.2, 1, .3)); N('murekkep', -1.42, -1.55, .5, d=1.4, b=(-.2, -1, .8)); N('tunel', 5.5, -.85, 5.0, d=4.0, b=(.1, -1, -.05)); N('sogutma', 8.0, -.75, 3.35, d=1.9, b=(.2, -1, .0)); N('kamera', 8.65, -.15, 2.3, d=1.6, b=(.1, -1, -.05)); N('sarici', 11.3, -.95, 1.05, d=2.8, b=(-.3, -1, .25)); N('servo', -1.33, f + .2, Z + .24, d=1.5, b=(-.2, 1, .2)); N('hmi', 6.0, -2.55, 1.35, d=1.7, b=(0, -1, .2)); N('pano', 0, 2.85, 1.3, d=2.4, b=(0, -1, .1))
    y.meta['boy'] = 21; y.cek(); return y
