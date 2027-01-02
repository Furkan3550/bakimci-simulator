// Ayarlar + kayıt + olay yolu. Saklama her zaman try/catch içinde.
const oku = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch { return null; } }, yaz = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } };
export const A = Object.assign({ kalite: 'oto', fps: 0, dinamik: true, ses: .7, muzik: 0, usta: true, hassas: 1, terscam: false, saat: 'oto', hava: 'oto', titresim: true, bakis: 3, fpsgoster: false, yazi: 1 }, oku('bs2.ayar') || {});
if (!['oto', 'sabah', 'ogle', 'aksam', 'gece'].includes(A.saat)) A.saat = 'oto';
export const ayarYaz = () => yaz('bs2.ayar', A);
export const BOSK = () => ({ v: 1, ad: '', xp: 0, tani: {}, is: {}, ari: {}, cal: {}, sv: {}, not: [], hik: 0, yer: null, sure: 0, ilk: Date.now(), bilgi: {}, defter: [] });
export const S = Object.assign(BOSK(), oku('bs2.kayit') || {});
let kt = 0; export function kaydet(hemen) { clearTimeout(kt); const f = () => yaz('bs2.kayit', S); if (hemen) return f(); kt = setTimeout(f, 400); }
export const disa = () => JSON.stringify(S); export function iceri(t) { const o = JSON.parse(t); if (!o || o.v !== 1 || typeof o.xp !== 'number') throw new Error('Bu dosya oyun kaydı değil'); for (const k of Object.keys(S)) delete S[k]; Object.assign(S, BOSK(), o); kaydet(true); }
export function sifirla() { for (const k of Object.keys(S)) delete S[k]; Object.assign(S, BOSK()); kaydet(true); }
const D = new Map(); export const olay = (a, f) => { (D.get(a) || D.set(a, new Set()).get(a)).add(f); return () => D.get(a).delete(f); }; export const yay = (a, ...v) => { for (const f of D.get(a) || []) try { f(...v); } catch (e) { console.error(a, e); } };
/* rütbeler */
export const RUTBE = [[0, 'Çırak'], [250, 'Kalfa adayı'], [700, 'Kalfa'], [1500, 'Bakımcı'], [2800, 'Kıdemli bakımcı'], [4600, 'Vardiya sorumlusu'], [7000, 'Usta'], [10000, 'Baş usta']];
export const rutbe = (x = S.xp) => { let i = 0; while (i + 1 < RUTBE.length && x >= RUTBE[i + 1][0]) i++; return { i, ad: RUTBE[i][1], alt: RUTBE[i][0], ust: RUTBE[i + 1]?.[0] ?? null }; };
export function xpEkle(n, neden) { const a = rutbe().i; S.xp += n; kaydet(); yay('xp', n, neden); if (rutbe().i > a) yay('rutbe', rutbe()); }
addEventListener('pagehide', () => kaydet(true)); addEventListener('visibilitychange', () => document.hidden && kaydet(true));
