# atlas.json kayıtlarından yazı/ekran dokusunu üretir -> public/veri/doku/yazi.webp
import json, math, random, sys, re
from PIL import Image, ImageDraw, ImageFont
K = '/home/claude/bs2/'; D = json.load(open(K + 'tools/atlas.json')); B = 2048
import glob
FB = [f for f in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) if 'LiberationSans-Bold' in f][0]; FR = [f for f in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) if 'LiberationSans-Regular' in f][0]; FN = [f for f in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) if 'LiberationSansNarrow-Bold' in f][0]
def F(s, b=1): return ImageFont.truetype({0: FR, 1: FB, 2: FN}[b], max(5, int(s)))
A = Image.new('RGB', (B, B), (225, 226, 222)); d = ImageDraw.Draw(A)
STIL = dict(levha=((247, 247, 244), (20, 24, 28)), koyu=((32, 38, 44), (245, 246, 246)), bordo=((122, 31, 43), (255, 255, 255)), sari=((245, 180, 0), (18, 18, 18)), mavi=((24, 72, 140), (255, 255, 255)), yesil=((20, 122, 72), (255, 255, 255)), kirmizi=((190, 24, 24), (255, 255, 255)), turuncu=((217, 96, 26), (255, 255, 255)))
def sigdir(t, w, h, b=1):
    L = t.split('|'); s = h / len(L) * .78
    while s > 6 and (max(d.textlength(l, font=F(s, b)) for l in L) > w or s * 1.12 * len(L) > h): s *= .95
    return L, s
def yaz(x, y, w, h, t, c, b=1):
    L, s = sigdir(t, w, h, b); f = F(s, b); y0 = y + h / 2 - s * 1.12 * (len(L) - 1) / 2
    for i, l in enumerate(L): d.text((x + w / 2, y0 + i * s * 1.12), l, font=f, fill=c, anchor='mm')
def simge(k, cx, cy, r, c):
    if k == 'simsek': d.polygon([(cx + r * .15, cy - r * .9), (cx - r * .42, cy + r * .12), (cx - r * .05, cy + r * .12), (cx - r * .22, cy + r * .85), (cx + r * .44, cy - r * .2), (cx + r * .06, cy - r * .2)], fill=c)
    elif k == 'rulo': d.ellipse((cx - r * .7, cy - r * .7, cx + r * .05, cy + r * .05), outline=c, width=max(1, int(r * .16))); d.ellipse((cx - r * .05, cy - r * .05, cx + r * .7, cy + r * .7), outline=c, width=max(1, int(r * .16)))
    elif k == 'isi': [d.line([(cx + q * r + r * .12 * math.sin(t / 2.), cy - r * .6 + t * r * .1) for t in range(13)], fill=c, width=max(1, int(r * .14))) for q in (-.45, 0, .45)]
    elif k == 'unlem': d.polygon([(cx - r * .14, cy - r * .75), (cx + r * .14, cy - r * .75), (cx + r * .08, cy + r * .25), (cx - r * .08, cy + r * .25)], fill=c); d.ellipse((cx - r * .12, cy + r * .42, cx + r * .12, cy + r * .68), fill=c)
def ekran(x, y, w, h, ad):
    random.seed(ad); d.rectangle((x, y, x + w, y + h), fill=(214, 219, 222)); d.rectangle((x, y, x + w, y + h * .11), fill=(24, 46, 78)); BAS = dict(hat='HAT GENEL', gergi='GERGİ KONTROL', motor='MOTORLAR', kurutma='KURUTMA TÜNELLERİ', kompresor='KOMPRESÖR', kazan='KIZGIN YAĞ', pompa='POMPA', scada='SCADA - TESİS', vakum='VAKUM', sicaklik='SICAKLIK BÖLGELERİ', profil='KALINLIK PROFİLİ', kamera='BASKI KAMERASI', torba='TORBA MAKİNESİ', galvanik='GALVANİK HAT', ayirma='OPTİK AYIRMA', lazer='LAZER', kapali='')
    d.text((x + w * .02, y + h * .055), BAS.get(ad, ad.upper()), font=F(h * .07), fill=(255, 255, 255), anchor='lm'); d.text((x + w * .98, y + h * .055), '09:42', font=F(h * .06, 0), fill=(200, 215, 230), anchor='rm'); ic = (x + w * .02, y + h * .14, x + w * .98, y + h * .86)
    def graf(x0, y0, x1, y1, n=3, koyu=True):
        d.rectangle((x0, y0, x1, y1), fill=(18, 26, 34) if koyu else (246, 248, 249)); [d.line((x0, y0 + (y1 - y0) * k / 4, x1, y0 + (y1 - y0) * k / 4), fill=(44, 58, 70) if koyu else (215, 221, 225)) for k in (1, 2, 3)]
        for c, b in zip([(70, 210, 130), (250, 190, 50), (90, 170, 250), (240, 90, 70)][:n], [.35, .6, .8, .2]): d.line([(x0 + q, y0 + (y1 - y0) * (b - .05 * math.sin(q * .07 + b * 9) - .03 * random.random())) for q in range(0, int(x1 - x0), 3)], fill=c, width=2)
    def kut(x0, y0, x1, y1, t, v, c=(16, 110, 62)): d.rounded_rectangle((x0, y0, x1, y1), 4, fill=(248, 250, 251), outline=(160, 168, 174)); d.text((x0 + 6, y0 + (y1 - y0) * .26), t, font=F((y1 - y0) * .26, 0), fill=(70, 80, 88), anchor='lm'); d.text((x1 - 6, y0 + (y1 - y0) * .68), v, font=F((y1 - y0) * .42), fill=c, anchor='rm')
    X0, Y0, X1, Y1 = ic; W, H = X1 - X0, Y1 - Y0
    if ad == 'motor':
        for k in range(8): cx, cy = X0 + W * (.125 + .25 * (k % 4)), Y0 + H * (.25 + .5 * (k // 4)); d.ellipse((cx - H * .15, cy - H * .15, cx + H * .15, cy + H * .15), fill=(30, 160, 80) if k != 5 else (150, 158, 164), outline=(20, 30, 36), width=2); d.text((cx, cy), 'M', font=F(H * .15), fill=(255, 255, 255), anchor='mm'); d.text((cx, cy + H * .21), f'M{k+1}', font=F(H * .08, 0), fill=(40, 50, 58), anchor='mm')
    elif ad in ('kurutma', 'sicaklik'):
        for k in range(7): a = X0 + W * (k + .15) / 7; b = a + W * .7 / 7; v = [62, 64, 66, 68, 68, 70, 70][k] if ad == 'kurutma' else [185, 205, 220, 230, 235, 235, 240][k]; d.rectangle((a, Y0, b, Y1 - H * .14), fill=(246, 248, 249), outline=(160, 168, 174)); q = Y1 - H * .14; d.rectangle((a + W * .02, q - H * (.35 + .05 * k), b - W * .02, q), fill=(228, 104, 40)); d.text(((a + b) / 2, Y0 + H * .08), str(v), font=F(H * .09), fill=(150, 40, 10), anchor='mm'); d.text(((a + b) / 2, Y1 - H * .05), str(k + 1), font=F(H * .09), fill=(40, 50, 58), anchor='mm')
    elif ad == 'profil': graf(X0, Y0, X1, Y0 + H * .6, 2, False); [d.rectangle((X0 + W * k / 24 + 1, Y1 - H * (.12 + .18 * random.random()), X0 + W * (k + 1) / 24 - 1, Y1), fill=(40, 120, 190)) for k in range(24)]
    elif ad == 'kamera': d.rectangle((X0, Y0, X0 + W * .66, Y1), fill=(250, 246, 236)); [d.ellipse((X0 + W * (.06 + .2 * i), Y0 + H * (.08 + .45 * j), X0 + W * (.20 + .2 * i), Y0 + H * (.08 + .45 * j) + W * .14), fill=(226, 140 - 60 * j, 20)) for i in range(3) for j in range(2)]; [kut(X0 + W * .70, Y0 + H * (.02 + .25 * k), X1, Y0 + H * (.22 + .25 * k), t, v) for k, (t, v) in enumerate((('Register X', '+0,04'), ('Register Y', '-0,02'), ('Hız', '320'), ('Hata', '0')))]
    elif ad == 'scada':
        for k in range(6): cx, cy = X0 + W * (.17 + .33 * (k % 3)), Y0 + H * (.25 + .48 * (k // 3)); d.rounded_rectangle((cx - W * .14, cy - H * .18, cx + W * .14, cy + H * .18), 5, fill=(248, 250, 251), outline=(40, 150, 90) if k != 4 else (200, 40, 30), width=3); d.text((cx, cy - H * .07), ['TİFDRUK 1', 'TİFDRUK 2', 'LAMİNASYON', 'AKTARMA', 'KOMPRESÖR', 'GERİ KAZ.'][k], font=F(H * .07), fill=(30, 40, 48), anchor='mm'); d.text((cx, cy + H * .06), ['320 m/dk', '305 m/dk', '280 m/dk', '410 m/dk', 'ARIZA', '%96'][k], font=F(H * .09), fill=(16, 110, 62) if k != 4 else (200, 40, 30), anchor='mm')
    elif ad == 'kapali': d.rectangle((x, y, x + w, y + h), fill=(14, 18, 22))
    else:
        V = dict(hat=[('Hız', '320 m/dk'), ('Açıcı gergi', '142 N'), ('Sarıcı gergi', '118 N'), ('Metraj', '18.420 m')], gergi=[('Gergi set', '90 N'), ('Gergi', '91 N'), ('Hız', '450 m/dk'), ('Çap', '612 mm')], kompresor=[('Basınç', '7,1 bar'), ('Çıkış', '82 °C'), ('Yük', '%68'), ('Servis', '410 sa')], kazan=[('Gidiş', '240 °C'), ('Dönüş', '218 °C'), ('Baca', '262 °C'), ('O2', '%4,1')], pompa=[('Basınç', '4,2 bar'), ('Debi', '186 m³/h'), ('Seviye', '%72'), ('Akım', '24 A')], vakum=[('Kazan', '4e-4 mbar'), ('Sarım', '2e-2 mbar'), ('OD', '2,2'), ('Hız', '640 m/dk')], torba=[('Hız', '220 vur/dk'), ('Çene', '148 °C'), ('Boy', '320 mm'), ('Fire', '%0,8')], galvanik=[('Cu banyo', '28 °C'), ('Akım', '4.200 A'), ('Cr banyo', '55 °C'), ('Kalınlık', '95 µm')], ayirma=[('Bant', '4,5 m/sn'), ('PE-LD', '%94'), ('Hava', '7 bar'), ('Saflık', '%96')], lazer=[('Güç', '420 W'), ('Derinlik', '%55'), ('Hız', '300 m/dk'), ('Su', '21 °C')]).get(ad, [('Hız', '100'), ('Sıcaklık', '60 °C'), ('Basınç', '6 bar'), ('Sayaç', '1.240')])
        for k, (t, v) in enumerate(V): kut(X0 + W * .5 * (k % 2) + 2, Y0 + H * .2 * (k // 2) + 2, X0 + W * .5 * (k % 2) + W * .5 - 4, Y0 + H * .2 * (k // 2) + H * .2 - 3, t, v)
        graf(X0, Y0 + H * .44, X1, Y1)
    for k, t in enumerate(['Ana', 'Reçete', 'Trend', 'Alarm', 'Bakım']): a = x + w * (.02 + .196 * k); d.rounded_rectangle((a, y + h * .89, a + w * .18, y + h * .98), 4, fill=(244, 246, 247), outline=(150, 158, 164)); d.text((a + w * .09, y + h * .935), t, font=F(h * .055), fill=(30, 40, 48), anchor='mm')
from takma import takma
for a, v in D['k'].items():
    a = a.replace('AÇIK  0|KAPALI  I', 'I  AÇIK|0  KAPALI')
    a = takma(a)
    x, y, w, h = v['r']; st, rest = a.split('|', 1); t = rest.rsplit('|', 1)[0]
    if st in STIL: z, c = STIL[st]; d.rectangle((x, y, x + w, y + h), fill=z); d.rectangle((x + 1, y + 1, x + w - 2, y + h - 2), outline=tuple(int(q * .8 + c[i] * .2) for i, q in enumerate(z)), width=max(1, int(h * .02))); yaz(x + w * .05, y + h * .08, w * .9, h * .84, t, c)
    elif st == 'tabela':
        p, q = (t.split('|') + [''])[:2]; d.rectangle((x, y, x + w, y + h), fill=(250, 250, 248)); d.rectangle((x, y, x + w, y + h * .62), fill=(150, 28, 40)); yaz(x + w * .03, y + h * .06, w * .94, h * .5, p, (255, 255, 255)); yaz(x + w * .03, y + h * .66, w * .94, h * .28, q, (30, 34, 40), 0)
    elif st == 'dev': d.rectangle((x, y, x + w, y + h), fill=(238, 240, 240)); yaz(x + w * .02, y + h * .04, w * .96, h * .92, t, (122, 31, 43))
    elif st == 'no': d.rectangle((x, y, x + w, y + h), fill=(24, 62, 122)); yaz(x, y, w, h, t, (255, 255, 255))
    elif st == 'cip': d.rectangle((x, y, x + w, y + h), fill=(18, 22, 26)); yaz(x + 1, y + 1, w - 2, h - 2, t, (240, 244, 246))
    elif st in ('uyari', 'elektrik'):
        d.rectangle((x, y, x + w, y + h), fill=(250, 250, 248)); m = min(w, h * .72) * .94; cx = x + w / 2; y0 = y + h * .03; uz = (w > h * 1.3); k = 'simsek' if 'ELEKTR' in t or '400' in t else 'isi' if 'SICAK' in t else 'rulo' if 'DÖNEN' in t else 'unlem'
        d.polygon([(cx, y0), (cx + m / 2, y0 + m * .87), (cx - m / 2, y0 + m * .87)], fill=(20, 20, 20)); d.polygon([(cx, y0 + m * .12), (cx + m * .40, y0 + m * .81), (cx - m * .40, y0 + m * .81)], fill=(250, 196, 0)); simge(k, cx, y0 + m * .57, m * .25, (16, 16, 16)); yaz(x + 2, y + h * .74, w - 4, h * .24, t, (16, 16, 16), 2)
    elif st == 'zorunlu': d.rectangle((x, y, x + w, y + h), fill=(250, 250, 248)); m = min(w, h * .74); cx = x + w / 2; d.ellipse((cx - m / 2 + 2, y + 2, cx + m / 2 - 2, y + m - 2), fill=(0, 84, 166)); simge('unlem', cx, y + m / 2, m * .42, (255, 255, 255)); yaz(x + 2, y + h * .76, w - 4, h * .22, t, (10, 10, 10), 2)
    elif st == 'yasak': d.rectangle((x, y, x + w, y + h), fill=(250, 250, 248)); m = min(w, h * .74); cx = x + w / 2; q = max(2, int(m * .1)); d.ellipse((cx - m / 2 + 2, y + 2, cx + m / 2 - 2, y + m - 2), outline=(196, 20, 20), width=q); d.line((cx - m * .3, y + m * .2, cx + m * .3, y + m * .8), fill=(196, 20, 20), width=q); yaz(x + 2, y + h * .76, w - 4, h * .22, t, (10, 10, 10), 2)
    elif st == 'kadran':
        d.rectangle((x, y, x + w, y + h), fill=(30, 32, 34)); d.ellipse((x + 1, y + 1, x + w - 2, y + h - 2), fill=(250, 250, 246), outline=(30, 30, 30), width=2); cx, cy, r = x + w / 2, y + h / 2, w / 2
        for i in range(11): g = math.radians(225 - i * 27); d.line((cx + r * .72 * math.cos(g), cy - r * .72 * math.sin(g), cx + r * .88 * math.cos(g), cy - r * .88 * math.sin(g)), fill=(20, 20, 20), width=max(1, int(r * .04)))
        g = math.radians(225 - 6 * 27); d.line((cx, cy, cx + r * .68 * math.cos(g), cy - r * .68 * math.sin(g)), fill=(200, 20, 20), width=max(2, int(r * .06))); d.ellipse((cx - r * .09, cy - r * .09, cx + r * .09, cy + r * .09), fill=(20, 20, 20)); yaz(x + w * .3, y + h * .66, w * .4, h * .16, t, (20, 20, 20))
    elif st == 'plaka': d.rectangle((x, y, x + w, y + h), fill=(196, 200, 202)); [d.line((x + w * .06, y + h * (.2 + .14 * i), x + w * (.94 - .1 * (i % 3)), y + h * (.2 + .14 * i)), fill=(60, 66, 70), width=max(1, int(h * .05))) for i in range(5)]
    elif st == 'ekran': ekran(x, y, w, h, t)
    else: print('stil?', st); d.rectangle((x, y, x + w, y + h), fill=(255, 0, 255))
A.save(K + 'public/veri/doku/yazi.webp', quality=90, method=6); print('atlas', len(D['k']), 'levha, dolu %', round(D['y'] / B * 100))
