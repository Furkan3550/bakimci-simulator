// Eski sürümün kaydını (vardiya_*) yeni biçime taşır. Arabadayken alınmış kayıtlar da açılır: araba kalktığı için oyuncu fabrikada başlar. Eski kayıt silinmez.
import { S, A, kaydet, ayarYaz, RUTBE } from './durum.js';
const ESKI = [0, 150, 400, 800, 1400, 2200], say = v => typeof v === 'number' && isFinite(v) ? v : 0;
export function eskiCevir(o, a) {
  if (o && typeof o === 'object') { const p = say(o.puan); let i = 0; while (i + 1 < ESKI.length && p >= ESKI[i + 1]) i++; const bit = o.bitti && typeof o.bitti === 'object' ? Object.keys(o.bitti).length : 0; S.xp = Math.max(S.xp, Math.round(Math.min(9000, Math.max(p, RUTBE[i][0])))); S.eski = { t: Date.now(), puan: p, is: bit }; if (!S.yer || S.yer.t !== 'hol') S.yer = { t: 'hol', ad: 'amb1' }; if (typeof o.ad === 'string' && o.ad.trim()) S.ad = o.ad.trim().slice(0, 24); }
  if (a && typeof a === 'object') { if (typeof a.ses === 'number') A.ses = Math.max(0, Math.min(1, a.ses)); if (say(a.fare) > .2 && a.fare < 4) A.hassas = a.fare; if (typeof a.konusma === 'boolean') A.konusma = a.konusma; if (typeof a.titreme === 'boolean') A.titresim = a.titreme; }
}
export function gocEt() { try { if (S.goc) return false; const oku = k => { try { return JSON.parse(localStorage.getItem('vardiya_' + k) || 'null'); } catch { return null; } }, o = oku('oyun'), a = oku('ayar'); if (!o && !a) return false; eskiCevir(o, a); S.goc = 1; kaydet(true); ayarYaz(); return !!o; } catch (e) { console.warn('kayıt taşıma', e); return false; } }
/** dışa aktarılmış eski dosya: {oyun, tarih, kayit:{vardiya_oyun:'...'}} */
export function eskiDosya(d) { const k = d?.kayit; if (!k || typeof k !== 'object') return false; const oku = n => { const v = k['vardiya_' + n] ?? k[n]; try { return typeof v === 'string' ? JSON.parse(v) : v; } catch { return null; } }, o = oku('oyun'); if (!o) return false; eskiCevir(o, oku('ayar')); S.goc = 1; kaydet(true); return true; }
