// Seslendirme: her metnin özeti dosya adıdır (v/ses/<kisi><ozet>.mp3). Sesler önceden üretilir, yalnız gerekince iner.
import { konusmaCal, konusmaSus } from './ses.js'; import { jsonAl } from './paket.js'; import { S, A, kaydet } from './durum.js';
export const ozet = t => { let h = 0x811c9dc5; for (let i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(36); };
let dz = null; const dizin = () => dz ||= jsonAl('ses/dizin.json').then(a => new Set(a)).catch(() => new Set()); export const sozId = (kisi, metin) => kisi + ozet(metin);
/** kişi: k Kemal, s Selim, a b c operatörler. Dönen: süre (sn) ya da 0 */
export async function soyle(kisi, metin, agiz) { const id = sozId(kisi, metin); if (!(await dizin()).has(id)) return 0; return konusmaCal(id, agiz); }
/** usta anlatımı: bir kez dinlenen metin kendiliğinden tekrarlanmaz */
let sira = 0; export async function anlat(metin, zorla) { const id = sozId('k', metin), D = S.dinle ||= {}, n = ++sira; konusmaSus(); if (!zorla && (D[id] || A.konusma === false)) return 0; if (!(await dizin()).has(id) || n !== sira) return 0; const s = await konusmaCal(id, null); if (s && n === sira) { D[id] = 1; kaydet(); } return s; }
export const anlatSus = () => { sira++; konusmaSus(); };
