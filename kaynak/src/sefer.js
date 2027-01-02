// Tır seferleri: veri + adım sırası. Yeni sefer için SEFER'e bir kayıt eklemek yeter; hol ve dış dünya buradan okur.
import { S, kaydet, yay, xpEkle } from './cekirdek/durum.js'; import { HOLAD } from './icerik/makineler.js'; import { bildir } from './arayuz/ui.js';
/* yuk: palet modeli, adet: toplam palet, oyuncu: oyuncunun transpaletle taşıdığı son sıra, kg: palet başına brüt */
export const SEFER = { yukle1: { ad: 'Film bobini seferi', yuk: 'yuk1', mal: 'BOPP film, bobin', birim: '66 bobin', adet: 33, oyuncu: 3, kg: 690, al: 'film', ver: 'amb1', puan: 180, no: 'FLM 2027 0118' } };
export const sefer = () => S.gv && SEFER[S.gv.id] ? { ...SEFER[S.gv.id], g: S.gv } : null;
const T = () => S.tir || { b: 0 }, dok = () => T().dok?.[0];
const TAK = ['Tıra bin, dorsenin önünde düz dur. Yavaşça geri yanaş, beşinci teker kilitlensin.', 'Çekme testi: el frenini bırak, hafifçe gaz ver. Dorse kımıldamıyorsa kilit tutmuştur.', 'El frenini çek ve in. Kabinin arkasından hortumları ve kabloyu bağla.', 'Dorsenin sol yanındaki kolu çevir, ayakları kaldır.', 'Dorsenin ön köşesindeki düğmeden dorse frenini bırak.', ''];
const yanas = k => T().b !== 5 ? TAK[T().b || 0] : T().kp ? `${HOLAD[k]} rampasına düz ve yavaş geri yanaş. Tamponlara değince dur.` : S.gvYakin ? 'Rampaya varmadan in, dorsenin arka kapılarını aç. Kapalı kapıyla yanaşılmaz.' : `${HOLAD[k]} avlusuna sür. Mavi çizgiyi izle.`;
const ayril = () => T().kapi ? 'Rampa kapısını içeriden kapat.' : T().tk ? 'Dışarı çık, takozu kaldır. Işık yeşile dönsün.' : T().dok ? 'Tıra bin, yavaşça ileri çık.' : 'İn, dorsenin arka kapılarını kapat ve sürgüle.';
const BIRAK = { 5: 'Dorseyi Ambalaj 1’in dorse parkına çek. İn, dorse frenini çek, sonra ayakları indir.', 4: 'Dorse frenini çek, sonra ayakları indir.', 3: 'Hortumları ve kabloyu sök, yerine as.', 2: 'Beşinci tekerin kilit kolunu çek.', 1: 'Beşinci tekerin kilit kolunu çek.' };
export const ADIM = [
  ['Dorseyi tak', (s, g) => T().b === 5, () => TAK[T().b || 0]],
  ['Yükleme rampasına yanaş', (s, g) => dok() === s.al, s => yanas(s.al)],
  ['Takozu koy', () => !!T().tk, () => 'El frenini çek, in. Dorse tekerinin önüne takoz koy. Rampa ışığı kırmızıya döner.'],
  ['Yükle', (s, g) => g.n >= s.adet, (s, g) => !T().kapi ? 'Rampa kapısından içeri gir. Sevkiyatçıyla konuş, kumandadan rampa kapısını aç.' : !g.fk ? 'Sevkiyatçıya haber ver, forklift yüklemeye başlasın.' : `Son sırayı transpaletle sen diz. Kalan palet: ${s.adet - g.n}.`],
  ['Yükü bağla', (s, g) => !!g.ky, () => 'Dorsenin ağzında kayışları ger.'],
  ['İrsaliyeyi al', (s, g) => g.irs >= 1, () => 'Sevkiyatçıdan irsaliyeyi al, sayıyı kontrol et.'],
  ['Rampadan ayrıl', () => !T().dok && !T().tk && !T().kapi && !T().kp, ayril],
  ['Teslimat rampasına yanaş', s => dok() === s.ver, s => yanas(s.ver)],
  ['Takozu koy', () => !!T().tk, () => 'El frenini çek, in, takozu koy.'],
  ['Boşalt', (s, g) => g.n <= 0, (s, g) => !T().kapi ? 'İçeri gir, sevkiyatçıyla konuş, rampa kapısını aç.' : g.n > s.adet - s.oyuncu ? `Arkadaki sırayı transpaletle indir. Kalan: ${g.n - (s.adet - s.oyuncu)}.` : 'Sevkiyatçıya haber ver, kalanı forklift indirsin.'],
  ['İrsaliyeyi imzalat', (s, g) => g.irs >= 2, () => 'Sevkiyatçıya irsaliyeyi ver, teslim alındı imzasını al.'],
  ['Rampadan ayrıl', () => !T().dok && !T().tk && !T().kapi && !T().kp, ayril],
  ['Dorseyi bırak', (s, g) => !T().b && !T().ac, () => T().ac ? 'Tıra bin, yavaşça ileri çık.' : BIRAK[T().b] || ''] ];
export function seferBasla(id = 'yukle1') { S.gv = { id, a: 0, n: 0, fk: 0, ky: 0, irs: 0, t: Date.now() }; if (S.tir) S.tir.yuk = 0; kaydet(); yay('sefer'); }
export function seferMetin() { const s = sefer(); if (!s) return null; const a = ADIM[s.g.a]; return a ? [`${s.g.a + 1}/${ADIM.length} ${a[0]}`, a[2](s, s.g)] : null; }
/** koşulu sağlanan adımları geç; bitince puan ver */
export function seferAdim() { const s = sefer(); if (!s) return false; const g = s.g; let d = false; while (ADIM[g.a] && ADIM[g.a][1](s, g)) { g.a++; d = true; if (ADIM[g.a]) bildir(`${ADIM[g.a - 1][0]}: tamam`, 'y', 2.2); } if (!ADIM[g.a]) { S.gv = null; const ilk = !S.sv[g.id]; S.sv[g.id] = 1; S.sefer = (S.sefer || 0) + 1; xpEkle(ilk ? s.puan : 50); bildir(ilk ? `Sefer tamam. +${s.puan}` : 'Sefer tamam. +50', 'y', 4); S.defter.unshift({ t: Date.now(), m: 'Tır', i: s.ad, h: 0 }); kaydet(); yay('tirgorev'); yay('sefer'); return true; } if (d) { kaydet(); yay('sefer'); } return d; }
/** şu an gidilecek fabrika */
export const seferHedef = () => { const s = sefer(); if (!s) return null; return s.g.a <= 5 ? s.al : s.ver; };
