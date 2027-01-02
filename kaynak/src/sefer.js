// Tır seferleri: veri + adım sırası. Yeni sefer için SEFER'e bir kayıt eklemek yeter; hol ve dış dünya buradan okur.
import { S, kaydet, yay, xpEkle } from './cekirdek/durum.js'; import { HOLAD } from './icerik/makineler.js'; import { bildir } from './arayuz/ui.js'; import { M } from './cekirdek/motor.js';
/* yuk: palet modeli, adet: toplam palet, oyuncu: oyuncunun transpaletle taşıdığı son sıra, kg: palet başına brüt */
export const SEFER = { yukle1: { ad: 'Film bobini seferi', yuk: 'yuk1', mal: 'BOPP film, bobin', birim: '66 bobin', adet: 33, oyuncu: 3, kg: 690, al: 'film', ver: 'amb1', puan: 180, no: 'FLM 2027 0118' } };
export const sefer = () => (S.gv && S.gv.v !== 2 && (S.gv.a = ESKI[S.gv.a] ?? 0, S.gv.v = 2), S.gv) && SEFER[S.gv.id] ? { ...SEFER[S.gv.id], g: S.gv } : null;
const T = () => S.tir || { b: 0 }, dok = () => T().dok?.[0];
const ADLAR = k => HOLAD[k];
const yanas = k => T().b !== 5 ? 'Tıra bin, dorsenin önüne geri geri yanaş. Dorse kendiliğinden takılır.' : S.gvYakin ? `${ADLAR(k)} rampasına geri geri yanaş. Hizalamaya oyun yardım eder.` : `${ADLAR(k)} avlusuna sür. Mavi çizgiyi izle.`;
export const ADIM = [
  ['Dorseyi tak', () => T().b === 5, () => 'Tıra bin, dorseye geri geri yanaş. Kendiliğinden takılır.'],
  ['Yükleme rampasına yanaş', s => dok() === s.al, s => yanas(s.al)],
  ['Yükle', (s, g) => g.n >= s.adet, (s, g) => !g.fk ? 'Tırdan in, rampa kapısından gir, Selim ile konuş. Forklift yüklemeye başlasın.' : `Son sırayı transpaletle sen diz. Kalan palet: ${s.adet - g.n}.`],
  ['Teslimata git', s => dok() === s.ver, s => dok() === s.al ? `Yük tamam. Tıra bin, ${ADLAR(s.ver)} fabrikasına sür.`.replace(' fabrikasına', '’e') : yanas(s.ver)],
  ['Boşalt', (s, g) => g.n <= 0, (s, g) => g.n > s.adet - s.oyuncu ? `İçeri gir, arkadaki sırayı transpaletle indir. Kalan: ${g.n - (s.adet - s.oyuncu)}.` : 'Selim’e haber ver, kalanı forklift indirsin.'],
  ['Dorseyi bırak', () => !T().b && !T().ac, () => T().ac ? 'İleri çık, dorse yerinde kalsın.' : 'Dorseyi parka çek, dur, ' + (M.telefon ? 'Dorse düğmesine dokun.' : 'B’ye bas.')] ];
/* eski kayıttaki 13 adımlı sefer yeni 6 adıma çevrilir */
const ESKI = [0, 1, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5, 5];
export function seferBasla(id = 'yukle1') { S.gv = { id, v: 2, a: 0, n: 0, fk: 0, t: Date.now() }; if (S.tir) S.tir.yuk = 0; kaydet(); yay('sefer'); }
export function seferMetin() { const s = sefer(); if (!s) return null; const a = ADIM[s.g.a]; return a ? [`${s.g.a + 1}/${ADIM.length} ${a[0]}`, a[2](s, s.g)] : null; }
/** koşulu sağlanan adımları geç; bitince puan ver */
export function seferAdim() { const s = sefer(); if (!s) return false; const g = s.g; let d = false; while (ADIM[g.a] && ADIM[g.a][1](s, g)) { g.a++; d = true; if (ADIM[g.a]) bildir(`${ADIM[g.a - 1][0]}: tamam`, 'y', 2.2); } if (!ADIM[g.a]) { S.gv = null; const ilk = !S.sv[g.id]; S.sv[g.id] = 1; S.sefer = (S.sefer || 0) + 1; xpEkle(ilk ? s.puan : 50); bildir(ilk ? `Sefer tamam. +${s.puan}` : 'Sefer tamam. +50', 'y', 4); S.defter.unshift({ t: Date.now(), m: 'Tır', i: s.ad, h: 0 }); kaydet(); yay('tirgorev'); yay('sefer'); return true; } if (d) { kaydet(); yay('sefer'); } return d; }
/** şu an gidilecek fabrika */
export const seferHedef = () => { const s = sefer(); if (!s) return null; return s.g.a <= 2 ? s.al : s.ver; };
