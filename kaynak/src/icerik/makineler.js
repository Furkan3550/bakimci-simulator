import { MK1 } from './makine1.js'; import { MK2 } from './makine2.js'; import { DZ1 } from './duzenek1.js'; import { DZ2, LOTO, DEVREYE } from './duzenek2.js';
export const MK = { ...MK1, ...MK2 }; export const DZ = { ...DZ1, ...DZ2 }; export { LOTO, DEVREYE };
export const HOLAD = { amb1: 'Ambalaj 1', amb2: 'Ambalaj 2', amb3: 'Ambalaj 3', ek: 'Ek Ambalaj', film: 'Film Fabrikası', pe: 'Polietilen Fabrikası', gravur: 'Gravür Fabrikası', donusum: 'Geri Dönüşüm Fabrikası' };
export const HOLNE = { amb1: 'Tifdruk baskı, laminasyon ve solvent geri kazanım', amb2: 'Flekso ve tifdruk baskı, laminasyon', amb3: 'Dilme, lazer kesim, paketleme ve sevkiyat', ek: 'Torba, doypack, katlama ve mikro delme', film: 'BOPP, CPP ve metalize film üretimi', pe: 'Üfleme polietilen film üretimi', gravur: 'Baskı silindiri ve klişe yapımı', donusum: 'Plastik atığı ayırma, yıkama ve granül' };
globalThis.__mk = { get isler() { return isler; } };
export const isler = ad => (MK[ad]?.is || []).map((q, i) => { const [tur, dz, nk, enerji, t, belirti, olcum, neden, acik] = q; return { id: `${ad}.${dz}.${tur === 'ariza' ? 'a' : 'b'}`, mk: ad, tur, dz, nk, enerji, ad: t, belirti, olcum, neden, acik }; });
