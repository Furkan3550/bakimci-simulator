# Yer adları: modellerde anahtar olarak eski ad durur, çizilen ve haritada görünen ad buradan gelir
import re
AD = [('M. KEMAL ATATÜRK BULVARI', 'ATATÜRK BULVARI'), ('ESKİ HAVAALANI CADDESİ', 'SANAYİ CADDESİ'), ('ALİAĞA OSB YOLU', 'SAHİL YOLU'), ('ÇİĞLİ OSB|MERKEZ', 'SANAYİ BÖLGESİ|MERKEZ'), ('ALİAĞA|', 'SAHİL YOLU|'), ('koyu|ÇİĞLİ|', 'koyu|SANAYİ|'), ('10000 SOKAK', '6. SOKAK')]
def takma(t):
    for a, b in AD: t = t.replace(a, b)
    return re.sub(r'100(\d\d) SOKAK', lambda m: f'{int(m[1])}. SOKAK', t)
