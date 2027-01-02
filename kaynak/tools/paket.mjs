// GLB (yapi.py çıktısı) -> sıkı paket (.bs): meshopt + gzip. Kaba sınıfa (s=0) uzak LOD eklenir.
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib';
import { MeshoptEncoder as E, MeshoptSimplifier as S } from 'meshoptimizer';
await E.ready; await S.ready;
const K = '/home/claude/bs2/public/veri/', H = '/home/claude/bs2/public/v/';
function oku(p) {
  const b = fs.readFileSync(p), jl = b.readUInt32LE(12), J = JSON.parse(b.subarray(20, 20 + jl).toString()), bin = b.subarray(20 + jl + 8);
  const acc = i => { const a = J.accessors[i], v = J.bufferViews[a.bufferView], n = a.count, sz = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 }[a.type], T = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }[a.componentType], st = v.byteStride || sz * T.BYTES_PER_ELEMENT, w = st / T.BYTES_PER_ELEMENT, src = new T(bin.buffer.slice(bin.byteOffset + v.byteOffset, bin.byteOffset + v.byteOffset + v.byteLength)); return { d: src, w, n }; };
  return { J, acc };
}
export function paketle(girdi, cikti, { lod = true, oran = .25, hata = .035 } = {}) {
  const { J, acc } = oku(girdi), parca = []; let off = 0; const koy = u8 => { const o = off; parca.push(u8); off += u8.length; return [o, u8.length]; }; const mat = J.materials.map(m => m.name), N = []; let tri = 0, trl = 0, ver = 0;
  for (const nd of J.nodes) {
    const me = J.meshes[nd.mesh], P = [];
    for (const pr of me.primitives) {
      const A = pr.attributes, pos = acc(A.POSITION), nor = acc(A.NORMAL), col = acc(A.COLOR_0), rme = A._RME != null ? acc(A._RME) : null, uv = A.TEXCOORD_0 != null ? acc(A.TEXCOORD_0) : null; let idx = Uint32Array.from(acc(pr.indices).d.subarray(0, acc(pr.indices).n)), n = pos.n; if (!idx.length) continue;
      const [remap, uniq] = E.reorderMesh(idx, true, true); // idx yerinde yeniden sıralanır
      const P16 = new Int16Array(uniq * 4), N8 = new Int8Array(uniq * 4), C8 = new Uint8Array(uniq * 4), R8 = new Uint8Array(uniq * 4), U16 = uv ? new Uint16Array(uniq * 2) : null;
      for (let i = 0; i < n; i++) { const r = remap[i]; if (r === 0xffffffff) continue; for (let c = 0; c < 3; c++) { P16[r * 4 + c] = pos.d[i * pos.w + c]; N8[r * 4 + c] = nor.d[i * nor.w + c]; } for (let c = 0; c < 4; c++) { C8[r * 4 + c] = col.d[i * col.w + c]; if (rme) R8[r * 4 + c] = rme.d[i * rme.w + c]; } if (uv) for (let c = 0; c < 2; c++) U16[r * 2 + c] = Math.round(Math.min(1, Math.max(0, uv.d[i * uv.w + c])) * 65535); }
      const enc = (a, st) => koy(E.encodeVertexBuffer(new Uint8Array(a.buffer), uniq, st)); const q = { m: mat[pr.material], n: uniq, i: idx.length, P: enc(P16, 8), N: enc(N8, 4), C: enc(C8, 4) }; if (rme) q.R = enc(R8, 4); if (U16) q.U = enc(U16, 4); q.I = koy(E.encodeIndexBuffer(new Uint8Array(idx.buffer), idx.length, 4)); tri += idx.length / 3; ver += uniq;
      if (lod && (nd.extras?.s ?? 0) === 0 && nd.name.startsWith('sabit') && q.m === 'o' && idx.length > 900) {
        const pf = new Float32Array(uniq * 3), at = new Float32Array(uniq * 3), sc = nd.scale[0]; for (let i = 0; i < uniq; i++) for (let c = 0; c < 3; c++) { pf[i * 3 + c] = P16[i * 4 + c] / 32767 * sc; at[i * 3 + c] = C8[i * 4 + c] / 255; }
        const [li, er] = S.simplifyWithAttributes(idx, pf, 3, at, 3, [.35, .35, .35], null, Math.max(300, Math.floor(idx.length * oran / 3) * 3), hata / S.getScale(pf, 3), ['Prune']);
        if (li.length < idx.length * .8 && li.length > 0) { // kullanılan köşeleri sıkıştır
          const l2 = Uint32Array.from(li), [rm, u2] = E.reorderMesh(l2, true, true), al = (src, w, T) => { const d = new T(u2 * w); for (let i = 0; i < uniq; i++) { const r = rm[i]; if (r === 0xffffffff) continue; for (let c = 0; c < w; c++) d[r * w + c] = src[i * w + c]; } return d; }, en2 = (a, st) => koy(E.encodeVertexBuffer(new Uint8Array(a.buffer), u2, st));
          q.l = { n: u2, i: l2.length, P: en2(al(P16, 4, Int16Array), 8), N: en2(al(N8, 4, Int8Array), 4), C: en2(al(C8, 4, Uint8Array), 4), R: en2(al(R8, 4, Uint8Array), 4), I: koy(E.encodeIndexBuffer(new Uint8Array(l2.buffer), l2.length, 4)) }; trl += l2.length / 3;
        } else trl += idx.length / 3;
      }
      P.push(q);
    }
    if (P.length) N.push({ ad: nd.name, t: nd.translation.map(v => +v.toFixed(5)), s: +nd.scale[0].toFixed(6), x: nd.extras, p: P });
  }
  const meta = fs.existsSync(girdi.replace('.glb', '.json')) ? JSON.parse(fs.readFileSync(girdi.replace('.glb', '.json'))) : {}; const jb = Buffer.from(JSON.stringify({ N, M: meta })), head = Buffer.alloc(8); head.write('BSG1', 0); head.writeUInt32LE(jb.length, 4);
  const gz = zlib.gzipSync(Buffer.concat([head, jb, ...parca.map(u => Buffer.from(u.buffer, u.byteOffset, u.length))]), { level: 9 }); fs.mkdirSync(path.dirname(cikti), { recursive: true }); fs.writeFileSync(cikti, gz);
  return { tri, trl, ver, kb: gz.length >> 10 };
}
if (process.argv[1].endsWith('paket.mjs')) {
  const sec = process.argv.slice(2); let top = 0;
  for (const d of ['makine', 'duzenek', 'hol', 'dunya']) { const dz = K + d; if (!fs.existsSync(dz)) continue; for (const f of fs.readdirSync(dz).filter(f => f.endsWith('.glb')).sort()) { const ad = f.slice(0, -4); if (sec.length && !sec.includes(ad)) continue; const r = paketle(`${dz}/${f}`, `${H}${d}/${ad}.bs`, { lod: d !== 'duzenek', ...(d === 'dunya' ? { oran: .2, hata: .15 } : {}) }); top += r.kb; console.log(`${d}/${ad}`.padEnd(24), `üçgen ${r.tri | 0} uzak ${r.trl | 0} köşe ${r.ver} ${r.kb} KB`); } } console.log('toplam', top, 'KB');
}
