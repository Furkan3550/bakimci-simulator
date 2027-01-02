// Yığın: bir sahnedeki bütün sabit + hareketli parçalar 5 BatchedMesh'te toplanır (o,c,k,t,z). Uzaklığa göre ayrıntı (LOD) buradan.
import * as THREE from 'three';
import { malzeme, ORTAK } from './malzeme.js';
const _m = new THREE.Matrix4(), _n = new THREE.Matrix4(), _v = new THREE.Vector3(), _s = new THREE.Vector3(), _q = new THREE.Quaternion();
export const AYR = { orta: 24, ince: 9.5, uzak: 30 }; // kalite ayarı değiştirir
const TUR = { krom: 0, kaucuk: 1, epdm: 2, bakir: 3, celik: 4, aluminyum: 5, bobinS: 6, bobinB: 7, bobinM: 8, karton: 9, karton2: 9, gravur0: 10, gravur1: 11, gravur2: 12, gravur3: 13, gravur4: 14, gravur5: 15 };
export class Yigin {
  constructor(ortam) { this.O = ortam; this.L = { o: [], c: [], k: [], t: [], z: [], y: [] }; this.ms = []; this.ik = []; this.grup = new THREE.Group(); this.B = {}; this.I = []; this.fl = []; this.say = 0; }
  /** paket düğümlerini ekle; M: dünya matrisi; no: makine sırası (faz dizisi) */
  ekle(J, M, no = 0, sec = null) {
    const k = { J, M: M.clone(), no, g: {}, ad: J.yol, is: [] }; for (const nd of J.N) { if (sec && !sec(nd)) continue; const pv = nd.x.pivot, lm = new THREE.Matrix4().makeScale(nd.s, nd.s, nd.s).setPosition(nd.t[0], nd.t[1], nd.t[2]); let g = null; if (pv) { g = k.g[nd.ad] ||= { ad: nd.ad, x: nd.x, pv: new THREE.Vector3(...pv), is: [], gor: true, A: new THREE.Matrix4(), deg: 0 }; }
      for (const p of nd.p) { const i = { m: p.m, g: p.g, u: p.u, s: pv ? 0 : nd.x.s | 0, lm, k, gr: g, r: p.g.boundingSphere.radius * nd.s, w: new THREE.Vector3(), gor: true }; if (pv) i.s = i.r < .05 ? 2 : i.r < .16 ? 1 : 0; this.L[p.m].push(i); this.I.push(i); k.is.push(i); if (g) g.is.push(i); } }
    for (const r of J.M.merdane || []) this.ms.push([r, k]); for (const r of J.M.ikaz || []) this.ik.push([r, k]); return k;
  }
  kur(sahne) {
    for (const m of 'yokczt') { const L = this.L[m]; if (!L.length) continue; let nv = 0, ni = 0; const G = new Map(); for (const i of L) for (const g of [i.g, i.u]) if (g && !G.has(g)) { G.set(g, 0); nv += g.attributes.position.count; ni += g.index.count; }
      const b = new THREE.BatchedMesh(L.length, nv, ni, malzeme(this.O, m)); b.sortObjects = false; b.perObjectFrustumCulled = true; b.frustumCulled = false; for (const g of G.keys()) { const id = b.addGeometry(g); G.set(g, id); const gi = b._geometryInfo[id]; gi.boundingSphere = g.boundingSphere.clone(); gi.boundingBox = g.boundingBox.clone(); }
      for (const i of L) { i.b = b; i.gi = G.get(i.g); i.ui = i.u ? G.get(i.u) : -1; i.id = b.addInstance(i.gi); i.d = 0; this.yer(i); } b.name = 'yigin_' + m; b.renderOrder = m === 'c' ? 6 : m === 'z' ? 1 : 0; b.matrixAutoUpdate = false; b.castShadow = m === 'o' || m === 'k'; b.receiveShadow = true; if (m === 'z' || m === 'c' || m === 't' || m === 'y') b.castShadow = false; this.B[m] = b; this.grup.add(b); }
    this.merdaneKur(); this.ikazKur(); this.grup.matrixAutoUpdate = false; sahne.add(this.grup); this.lod(null, true);
  }
  yer(i) { const k = i.k; _m.copy(k.M); if (i.gr) { _n.makeTranslation(i.gr.pv.x, i.gr.pv.y, i.gr.pv.z).multiply(i.gr.A); _m.multiply(_n); } _m.multiply(i.lm); i.w.setFromMatrixPosition(_m); i.b.setMatrixAt(i.id, _m); }
  tasi(k, M) { k.M.copy(M); for (const i of k.is) this.yer(i); }
  gor(k, v) { if (k.gz === !v) return; k.gz = !v; for (const i of k.is) { i.gor = v; i.b.setVisibleAt(i.id, v && !i.gz); } }
  grupYer(g) { for (const i of g.is) this.yer(i); }
  grupGor(k, ad, v) { const g = k.g[ad]; if (!g || g.gor === v) return; g.gor = v; for (const i of g.is) { i.gor = v; i.b.setVisibleAt(i.id, v && !i.gz); } }
  lod(kam, zorla) { // gor: kullanıcı görünürlüğü, gz: uzaklıkla gizli
    const px = kam?.x ?? 0, py = kam?.y ?? 2, pz = kam?.z ?? 0, A = AYR; for (const i of this.I) { const w = i.w, dx = w.x - px, dy = w.y - py, dz = w.z - pz, d = Math.sqrt(dx * dx + dy * dy + dz * dz) - i.r; const gz = zorla ? i.s > 0 : i.s === 1 ? d > A.orta * (i.gz ? .94 : 1) : i.s === 2 ? d > A.ince * (i.gz ? .92 : 1) : this.kes ? d > Math.max(60, i.r * this.kes) * (i.gz ? .96 : 1) : false; if (gz !== i.gz) { i.gz = gz; i.b.setVisibleAt(i.id, i.gor && !gz); } if (i.ui >= 0) { const u = zorla || d > A.uzak * (i.uz ? .94 : 1); if (u !== i.uz) { i.uz = u; i.b.setGeometryIdAt(i.id, u ? i.ui : i.gi); } } }
  }
  merdaneKur() {
    if (!this.ms.length) return; const by = [], ky = []; for (const q of this.ms) (q[0][3] > .24 ? by : ky).push(q);
    for (const [L, seg] of [[by, 52], [ky, 22]]) { if (!L.length) continue; const g = new THREE.CylinderGeometry(1, 1, 1, seg, 1), n = g.attributes.position.count; g.deleteAttribute('uv'); g.setAttribute('renk', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); g.setAttribute('rme', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); const aM = new Float32Array(L.length * 4), me = new THREE.InstancedMesh(g, malzeme(this.O, 'merdane'), L.length);
      L.forEach(([r, k], i) => { const [x, y, z, R, B, t, yon, dik] = r; _q.identity(); if (!dik) _q.setFromAxisAngle(_v.set(1, 0, 0), Math.PI / 2); else if (dik === 2) _q.setFromAxisAngle(_v.set(0, 0, 1), Math.PI / 2); _m.compose(_v.set(x, y, z), _q, _s.set(R, B, R)).premultiply(k.M); me.setMatrixAt(i, _m); aM.set([TUR[t] ?? 4, k.no, yon ? yon / R : 0, i * 1.7], i * 4); }); g.setAttribute('aM', new THREE.InstancedBufferAttribute(aM, 4)); me.computeBoundingSphere(); me.frustumCulled = true; me.castShadow = me.receiveShadow = true; me.matrixAutoUpdate = false; this.grup.add(me); this.mr = this.mr || []; this.mr.push(me); }
  }
  ikazKur() { // 3 renkli ikaz kulesi: durum 0 yeşil 1 sarı 2 kırmızı -1 sönük
    if (!this.ik.length) return; const g = new THREE.CylinderGeometry(.026, .026, .05, 16), n = g.attributes.position.count; g.deleteAttribute('uv'); g.setAttribute('renk', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); const rm = new Uint8Array(n * 4); for (let i = 0; i < n; i++) rm.set([90, 0, 130, 255], i * 4); g.setAttribute('rme', new THREE.BufferAttribute(rm, 4, true));
    const me = this.im = new THREE.InstancedMesh(g, malzeme(this.O, 'o', { ad: 'ikaz' }), this.ik.length * 3); this.ik.forEach(([p, k], i) => { k.ik = (k.ik || []).concat(i); for (let j = 0; j < 3; j++) { _m.makeTranslation(p[0], p[1] + .026 + j * .052, p[2]).premultiply(k.M); me.setMatrixAt(i * 3 + j, _m); } }); me.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(this.ik.length * 9), 3); me.computeBoundingSphere(); me.matrixAutoUpdate = false; this.grup.add(me); for (const [, k] of this.ik) this.ikaz(k, 0);
  }
  ikaz(k, durum) { if (k.id === durum || !k.ik) return; k.id = durum; const C = [[.02, .9, .18], [1, .55, .02], [1, .05, .03]], a = this.im.instanceColor; for (const i of k.ik) for (let j = 0; j < 3; j++) { const o = j === durum ? 1 : .07; a.setXYZ(i * 3 + j, C[j][0] * o, C[j][1] * o, C[j][2] * o); } a.needsUpdate = true; }
  /** film şeritleri: makine türü başına geometri, örnek başına kayma */
  film(k) {
    const M = k.J.M; if (!M.film?.length && !M.filmg?.length && !M.balon) return; k.kay = { value: 0 }; if (!k.J.fg) k.J.fg = filmGeo(M); for (const [tip, g] of Object.entries(k.J.fg)) { if (!g) continue; const me = new THREE.Mesh(g, malzeme(this.O, tip, { ad: 'f' + k.no, kay: k.kay })); me.matrixAutoUpdate = false; me.matrix.copy(k.M); me.matrixWorldNeedsUpdate = true; me.renderOrder = tip === 'filmc' ? 5 : 0; me.receiveShadow = true; (k.fm = k.fm || []).push(me); this.grup.add(me); this.fl.push(me); }
  }
  at() { for (const b of Object.values(this.B)) b.dispose(); for (const m of this.mr || []) { m.geometry.dispose(); m.dispose(); } this.im?.geometry.dispose(); this.im?.dispose(); for (const f of this.fl) f.material.dispose(); this.grup.removeFromParent(); for (const m of this.O.mal.values()) m.dispose(); this.O.mal.clear(); }
}
/* film: {ad,y(yanal),w,seg:[[asama,[x,yük,...]]]} -> opak + saydam geometri */
function filmGeo(M) {
  const K = { film: { P: [], N: [], F: [], I: [] }, filmc: { P: [], N: [], F: [], I: [] } }; const seri = (b, pts, wf, st, s0, zc) => { const n = pts.length / 2; let s = s0; const b0 = b.P.length / 3; for (let i = 0; i < n; i++) { const x = pts[i * 2], y = pts[i * 2 + 1], a = Math.max(0, i - 1), c = Math.min(n - 1, i + 1); if (i) s += Math.hypot(x - pts[i * 2 - 2], y - pts[i * 2 - 1]); const dx = pts[c * 2] - pts[a * 2], dy = pts[c * 2 + 1] - pts[a * 2 + 1], l = Math.hypot(dx, dy) || 1, w = wf(i); b.P.push(x, y, zc - w / 2, x, y, zc + w / 2); b.N.push(-dy / l, dx / l, 0, -dy / l, dx / l, 0); b.F.push(0, s, st, 1, s, st); if (i) { const q = b0 + i * 2; b.I.push(q - 2, q - 1, q + 1, q - 2, q + 1, q); } } return s; };
  for (const f of M.film || []) { let s = 0; for (const [st, pts] of f.seg) s = seri(st === 0 || st === 7 ? K.filmc : K.film, pts, () => f.w, st, s, -f.y); }
  for (const f of M.filmg || []) { const p = f.p, n = p.length / 3, pts = []; for (let i = 0; i < n; i++) pts.push(p[i * 3], p[i * 3 + 1]); seri(f.st ? K.film : K.filmc, pts, i => p[i * 3 + 2], f.st, 0, 0); }
  if (M.balon) { const b = K.filmc, { p, prof, ust } = M.balon, S = 36, b0 = b.P.length / 3; const R = [...prof.map(([h, r]) => [h, r, r]), [7.9, .48, .80], [8.6, .24, .95], [ust[0], .012, ust[1] / 2]]; let s = 0; R.forEach(([h, rx, rz], j) => { if (j) s += h - R[j - 1][0]; for (let i = 0; i <= S; i++) { const a = i / S * Math.PI * 2, c = Math.cos(a), d = Math.sin(a), nl = Math.hypot(c * rz, d * rx) || 1; b.P.push(p[0] + c * rx, h, p[2] + d * rz); b.N.push(c * rz / nl, 0, d * rx / nl); b.F.push(i / S * 4, s, h < 2.9 ? 7 : 0); if (j && i < S) { const q = b0 + j * (S + 1) + i; b.I.push(q - S - 1, q - S, q + 1, q - S - 1, q + 1, q); } } }); }
  const yap = b => { if (!b.I.length) return null; const g = new THREE.BufferGeometry(), n = b.P.length / 3; g.setAttribute('position', new THREE.Float32BufferAttribute(b.P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(b.N, 3)); g.setAttribute('aF', new THREE.Float32BufferAttribute(b.F, 3)); g.setAttribute('renk', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); g.setAttribute('rme', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); g.setIndex(b.I); g.computeBoundingSphere(); return g; }; return { film: yap(K.film), filmc: yap(K.filmc) };
}
/* hareketli grup canlandırma: x.tip don git gidgel bant titre vinc; f: film fazı (m), t: zaman, c: çalışma (0..1) */
const EKS = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) }; // Blender ekseni -> oyun
export function canlandir(Y, k, dt, t, hiz, c) { // hiz m/sn
  for (const ad in k.g) { const g = k.g[ad], x = g.x, e = EKS[x.eksen || 'z']; if (!x.tip || x.tip === 'bant') continue; const A = g.A;
    if (x.tip === 'don') { g.deg = (g.deg + dt * c * (x.oran ?? 1) * (1.2 + hiz * .9)) % 6.28318; A.makeRotationAxis(e, g.deg); }
    else if (x.tip === 'git') { const f = ad.startsWith('dansor') ? c * Math.sin(t * .7 + g.pv.x) * .35 : ad === 'kaldir' ? 0 : c * (Math.max(0, Math.sin(t * (2.2 + hiz * .6) + g.pv.x * 3)) ** 3); A.makeTranslation(e.x * -x.yol * f * (x.eksen === 'z' ? 1 : -1), e.y * -x.yol * f, e.z * -x.yol * f); }
    else if (x.tip === 'gidgel') { const f = Math.sin(t * .55 * (c > 0 ? 1 : 0) + g.pv.x) * (x.yol || 0) * c; A.makeTranslation(e.x * f, e.y * f, e.z * f); }
    else if (x.tip === 'titre') { const f = Math.sin(t * 90) * x.yol * c; A.makeTranslation(f, f * .5, 0); }
    else if (x.tip === 'vinc') { const f = Math.sin(t * .12) * x.yol * c; A.makeTranslation(e.x * f - x.yol * 0, 0, 0); } else continue;
    Y.grupYer(g); }
}
export { ORTAK };
