# Seslendirme üretimi: Supertonic 3 (OpenRAIL-M) + sherpa-onnx. Girdi /tmp/tts/metin.json (ses_metin.mjs), çıktı public/v/ses/<id>.mp3 + dizin.json
import json, re, os, sys, subprocess, time, numpy as np, sherpa_onnx as s
M = '/tmp/tts/model/'; H = '/home/claude/bs2/public/v/ses/'; os.makedirs(H, exist_ok=True)
B = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']; O = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']
def sayi(n):
    n = int(n)
    if n == 0: return 'sıfır'
    r = []
    if n >= 1000: k = n // 1000; r += ([] if k == 1 else [sayi(k)]) + ['bin']; n %= 1000
    if n >= 100: k = n // 100; r += ([] if k == 1 else [B[k]]) + ['yüz']; n %= 100
    if n >= 10: r.append(O[n // 10]); n %= 10
    if n: r.append(B[n])
    return ' '.join(r)
def ond(a, b): return sayi(a) + ' virgül ' + ('sıfır ' * (len(b) - len(b.lstrip('0')))) + (sayi(b) if b.strip('0') else '')
BR = [(r'°C', 'derece'), (r'°', ' derece'), (r'm/dk', 'metre bölü dakika'), (r'd/dk', 'devir bölü dakika'), (r'm/sn', 'metre bölü saniye'), (r'g/m²', 'gram bölü metrekare'), (r'\bmm\b', 'milimetre'), (r'\bcm\b', 'santimetre'), (r'\bµm\b', 'mikron'), (r'\bkg\b', 'kilogram'), (r'\bNm\b', 'nevton metre'), (r'(?<=\d )N\b', 'nevton'), (r'(?<=\d )V\b', 'volt'), (r'(?<=\d )A\b', 'amper'), (r'(?<=\d )W\b', 'vat'), (r'\bmbar\b', 'milibar'), (r'\bPa\b', 'paskal'), (r'CO₂', 'karbondioksit'), (r'\bUV\b', 'u ve'), (r'\bAGV\b', 'a ge ve'), (r'\bISO VG\b', 'izo ve ge'), (r'\bPET\b', 'pet'), (r'\bLEL\b', 'lel'), (r'\bPLC\b', 'pe le ce'), (r'\(\+\)', 'artı uç'), (r'=', ' eşittir '), (r'×', ' çarpı '), (r'−(?=\d)', 'eksi '), (r'\(([^)]*)\)', r', \1,')]
def duz(t):
    for a, b in BR: t = re.sub(a, b, t)
    t = re.sub(r'(\d+),(\d+)', lambda m: ond(m[1], m[2]), t); t = re.sub(r'(\d{1,3})\.(\d{3})\b', r'\1\2', t); t = re.sub(r'\d+', lambda m: sayi(m[0]), t)
    t = re.sub(r"(?<=\w)[’'](?=\w)", '', t); t = re.sub(r'"', '', t); t = re.sub(r'\s+([,.])', r'\1', t); t = re.sub(r',\s*([,.])', r'\1', t); return re.sub(r'\s+', ' ', t).strip()
SES = {'k': (6, 1.06), 's': (7, 1.05), 'a': (8, 1.05), 'b': (9, 1.05), 'c': (5, 1.05)}
if __name__ == '__main__':
    L = json.load(open('/tmp/tts/metin.json')); sira = {'s': 0, 'a': 1, 'b': 1, 'c': 1, 'k': 2}; hk = open('/home/claude/bs2/src/hikaye.js').read(); L.sort(key=lambda q: (sira[q['k']], q['t'] not in hk))
    c = s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(M + 'duration_predictor.onnx', M + 'text_encoder.onnx', M + 'vector_estimator.onnx', M + 'vocoder.onnx', M + 'tts.json', M + 'unicode_indexer.bin', M + 'voice.bin'), num_threads=int(os.environ.get('IP', 1)))); T = s.OfflineTts(c); t0 = time.time(); top = 0; sup = []
    for i, q in enumerate(L):
        y = H + q['id'] + '.mp3'
        if os.path.exists(y): continue
        t = duz(q['t']); sid, hz = SES[q['k']]; en = None
        for d in range(3):
            g = s.GenerationConfig(); g.sid = sid; g.speed = hz; g.num_steps = 8 + d * 2; g.silence_scale = .6; g.extra = {'lang': 'tr'}; a = T.generate(t, g); x = np.array(a.samples, np.float32); sr = a.sample_rate; r = len(t) / (len(x) / sr)
            if en is None or abs(r - 15) < abs(en[1] - 15): en = (x, r)
            if 10.5 < r < 20.5: break
        x, r = en; e = np.sqrt(np.convolve(x ** 2, np.ones(1024) / 1024, 'same')); ak = np.where(e > .008)[0]; x = x[max(0, ak[0] - 1500): ak[-1] + 5000] if len(ak) else x; e = e[e > .02]; x = x * (.105 / max(.02, float(np.sqrt((e ** 2).mean())) if len(e) else .1)); x = np.tanh(x * 1.1) / 1.1
        if not 10.5 < r < 20.5: sup.append((q['id'], round(r, 1), t[:80]))
        p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'highpass=f=70', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '32k', y], input=x.tobytes(), capture_output=True)
        if p.returncode: print('ffmpeg', p.stderr.decode()[:200]); sys.exit(1)
        top += len(x) / sr
        if i % 20 == 0: json.dump([f[:-4] for f in sorted(os.listdir(H)) if f.endswith('.mp3')], open(H + 'dizin.json', 'w')); print(i, len(L), f'{top/60:.1f} dk ses, {time.time()-t0:.0f} sn', flush=True)
    json.dump([f[:-4] for f in sorted(os.listdir(H)) if f.endswith('.mp3')], open(H + 'dizin.json', 'w')); print('BİTTİ', len(os.listdir(H)) - 1, f'{top/60:.1f} dk', sum(os.path.getsize(H + f) for f in os.listdir(H)) >> 20, 'MB şüpheli', len(sup)); [print(q) for q in sup]
