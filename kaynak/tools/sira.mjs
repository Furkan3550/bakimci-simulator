// makine başına elin değeceği noktalar: çalıştırma sırası + arıza ölçü yerleri (tools/dokun.py okur)
globalThis.document = { querySelector: () => null, baseURI: 'http://x/' }; globalThis.window = globalThis; globalThis.localStorage = { getItem: () => null, setItem() { } }; globalThis.addEventListener = () => { };
const m = await import(new URL('../src/icerik/makineler.js', import.meta.url)); const S = {}, ara = (o, L) => { if (!o || typeof o !== 'object') return; if (Array.isArray(o.olcum)) for (const q of o.olcum) L.add(q[0]); for (const v of Object.values(o)) if (typeof v === 'object') ara(v, L); };
for (const [k, v] of Object.entries(m.MK)) { const L = new Set(v.sira.map(s => s[1])); ara(v, L); ara({ x: m.isler(k) }, L); S[k] = [...L]; } console.log(JSON.stringify(S));
