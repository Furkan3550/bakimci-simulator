// .bs paketleri: gzip + meshopt. Geometriler BatchedMesh'e uygun (Int16x4 konum, Int8x4 normal, U8x4 renk+AO, U8x4 pürüz/metal/ışıma)
import * as THREE from 'three';
import { MeshoptDecoder as D } from 'meshoptimizer/decoder';
export const KOKU = new URL(document.querySelector('meta[name=koku]')?.content || './v/', document.baseURI).href;
const sakli = new Map(); let inen = 0, toplamIs = 0, bitenIs = 0; export const yukDurum = { oran: () => toplamIs ? bitenIs / toplamIs : 1, mb: () => inen / 1048576 };
async function ham(yol) {
  toplamIs++; for (let d = 0; ; d++) { try { const r = await fetch(KOKU + yol + (typeof __SURUM__ !== 'undefined' ? '?s=' + __SURUM__ : '')); if (!r.ok) throw new Error(r.status + ' ' + yol); const b = await r.arrayBuffer(); inen += b.byteLength; bitenIs++; return b; } catch (e) { if (d >= 3) { bitenIs++; throw e; } await new Promise(r => setTimeout(r, 400 * (d + 1) * (d + 1))); } }
}
async function ac(buf) { if (typeof DecompressionStream !== 'undefined') { return new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); } const { gunzipSync } = await import('three/addons/libs/fflate.module.js'); return gunzipSync(new Uint8Array(buf)); }
export const ikili = yol => ham(yol);
export const jsonAl = async yol => JSON.parse(new TextDecoder().decode(await ham(yol)));
export function paket(yol) {
  if (sakli.has(yol)) return sakli.get(yol);
  const s = (async () => {
    const [b] = await Promise.all([ham(yol).then(ac), D.ready]); const dv = new DataView(b.buffer, b.byteOffset), jl = dv.getUint32(4, true), J = JSON.parse(new TextDecoder().decode(b.subarray(8, 8 + jl))), o0 = 8 + jl, al = ([o, l]) => b.subarray(o0 + o, o0 + o + l);
    const geo = (q, hm) => {
      const n = q.n, g = new THREE.BufferGeometry(), dec = (r, st) => { const u = new Uint8Array(n * st); D.decodeVertexBuffer(u, n, st, al(r)); return u; };
      g.setAttribute('position', new THREE.BufferAttribute(new Int16Array(dec(q.P, 8).buffer), 4, true)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(dec(q.N, 4).buffer), 4, true)); g.setAttribute('renk', new THREE.BufferAttribute(dec(q.C, 4), 4, true));
      if (hm === 't') g.setAttribute('uv', new THREE.BufferAttribute(new Uint16Array(dec(q.U, 4).buffer), 2, true)); else g.setAttribute('rme', new THREE.BufferAttribute(q.R ? dec(q.R, 4) : new Uint8Array(n * 4).fill(255), 4, true));
      const ix = new Uint8Array(q.i * 4); D.decodeIndexBuffer(ix, q.i, 4, al(q.I)); const u32 = new Uint32Array(ix.buffer); g.setIndex(new THREE.BufferAttribute(n < 65536 ? Uint16Array.from(u32) : u32, 1));
      let r2 = 0; const P = g.attributes.position.array; for (let i = 0; i < n; i++) { const x = P[i * 4], y = P[i * 4 + 1], z = P[i * 4 + 2], d = x * x + y * y + z * z; if (d > r2) r2 = d; } g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), Math.sqrt(r2) / 32767); g.boundingBox = new THREE.Box3(new THREE.Vector3(-1, -1, -1), new THREE.Vector3(1, 1, 1)); return g;
    };
    for (const nd of J.N) { nd.x = nd.x || {}; for (const p of nd.p) { p.g = geo(p, p.m); if (p.l) p.u = geo(p.l, p.m); } } J.yol = yol; return J;
  })();
  sakli.set(yol, s); s.catch(() => sakli.delete(yol)); return s;
}
export function birak(filtre) { for (const [k, s] of sakli) if (filtre(k)) { sakli.delete(k); s.then(J => { for (const n of J.N) for (const p of n.p) { p.g.dispose(); p.u?.dispose(); } }, () => { }); } }
const dokuSakli = new Map(), TL = new THREE.TextureLoader();
export function doku(yol, { srgb = true, sar = true, an = 4, mip = true } = {}) {
  if (dokuSakli.has(yol)) return dokuSakli.get(yol); toplamIs++;
  const s = new Promise((ok, no) => TL.load(KOKU + yol + (typeof __SURUM__ !== 'undefined' ? '?s=' + __SURUM__ : ''), t => { bitenIs++; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (sar) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = an; t.generateMipmaps = mip; if (!mip) t.minFilter = THREE.LinearFilter; t.needsUpdate = true; ok(t); }, undefined, e => { bitenIs++; dokuSakli.delete(yol); no(new Error('doku ' + yol)); }));
  dokuSakli.set(yol, s); return s;
}
export function dokuBirak(yol) { const s = dokuSakli.get(yol); if (s) { dokuSakli.delete(yol); s.then(t => t.dispose(), () => { }); } }
