// Fabrika holü sahnesi: kabuk + makineler + pişmiş ışık
import * as THREE from 'three';
import { paket, doku, ikili, birak, dokuBirak } from './paket.js';
import { ortamKur, malzeme, kupYap, ORTAK } from './malzeme.js';
import { Yigin, canlandir } from './yigin.js';
import { Fizik } from './fizik.js';
import { M, K } from './motor.js'; import { Algi } from './algi.js';
const _a = new THREE.Vector3();
export class Hol {
  constructor(ad) { this.ad = ad; this.sahne = new THREE.Scene(); this.sahne.matrixWorldAutoUpdate = true; this.O = ortamKur('HOL'); this.Y = new Yigin(this.O); this.F = new Fizik(); this.mk = []; this.t = 0; }
  async yukle(ilerle = () => { }) {
    const ad = this.ad; const [J, gb, pt, zt] = await Promise.all([paket(`hol/${ad}.bs`), ikili(`hol/${ad}_g.bin`), doku(`hol/${ad}_p.webp`, { srgb: false, sar: false, mip: false }), doku(`hol/${ad}_z.webp`, { srgb: false, sar: false, an: K.an })]); const D = this.D = J.M, I = D.isik, u = this.O.u; ilerle(.35);
    const [nx, ny, nz] = I.n, P = new THREE.Data3DTexture(new Uint8Array(gb), nx, ny, nz * 6); P.format = THREE.RGBAFormat; P.minFilter = P.magFilter = THREE.LinearFilter; P.unpackAlignment = 1; P.needsUpdate = true; this.prob = P; u.uProb.value = P; u.uPA.value.fromArray(I.a); u.uPB.value.fromArray(I.b); u.uPN.value.set(nx, ny, nz); u.uPS.value = I.g; this.gb = new Uint8Array(gb);
    this.kup = kupYap(M.r, pt, { kod: 1, olcek: I.p, n: K.kup, kirp: 24 }); u.uEnv.value = this.kup.texture; u.uEnvM.value = Math.log2(K.kup) - 1.2; u.uKutulu.value = 1; u.uKA.value.set(-D.W / 2, 0, -D.D / 2); u.uKB.value.set(D.W / 2, D.Hm, D.D / 2); u.uKC.value.fromArray(I.pk); u.uSisR.value.setRGB(.62, .68, .72); u.uSis.value.set(.0042, .42); u.uPoz.value = .92; ilerle(.45);
    const uz = { uIsikH: { value: zt }, uIsikS: { value: I.z }, uZK: { value: new THREE.Vector4(-D.W / 2, -D.D / 2, D.W, D.D) }, uRenk: { value: new THREE.Color().setRGB(.30, .385, .42) } }; zt.flipY = false; zt.needsUpdate = true; malzeme(this.O, 'z', { u: uz }); const g = new THREE.PlaneGeometry(D.W, D.D); g.rotateX(-Math.PI / 2); g.setAttribute('renk', new THREE.BufferAttribute(new Uint8Array(16).fill(255), 4, true)); g.setAttribute('rme', new THREE.BufferAttribute(new Uint8Array(16).fill(255), 4, true)); const ze = new THREE.Mesh(g, malzeme(this.O, 'zemin', { u: uz })); ze.matrixAutoUpdate = false; this.sahne.add(ze); this.zemin = ze;
    const tur = [...new Set(D.makineler.map(m => m.ad))], PK = {}; let b = 0; await Promise.all(tur.map(async t => { PK[t] = await paket(`makine/${t}.bs`); ilerle(.45 + .4 * ++b / tur.length); }));
    this.kabuk = this.Y.ekle(J, new THREE.Matrix4(), 47); const F = this.F; for (const k of D.kati) F.kutu(k[0], k[1], k[2], k[3], k[4], k[5]); F.sin = { x0: -D.W / 2, x1: D.W / 2, z0: -D.D / 2, z1: D.D / 2 };
    D.makineler.forEach((m, i) => {
      const mt = new THREE.Matrix4().makeRotationY(m.a).setPosition(m.x, 0, m.z), p = PK[m.ad], k = this.Y.ekle(p, mt, i), c = Math.cos(m.a), w = (x, z) => [m.x + x * c, m.z + z * c]; const o = { ...m, i, k, J: p, M: p.M, mt, hiz: 0, hedef: 0, cal: 0, durum: 0, faz: 0, hol: this, nkt: {} }; this.mk.push(o);
      for (const q of p.M.kati || []) { const a = w(q[0], q[1]), b = w(q[2], q[3]); F.kutu(a[0], a[1], b[0], b[1], q[4], q[5]); } for (const q of p.M.platform || []) { const a = w(q[0], q[1]), b = w(q[2], q[3]); F.platform(a[0], a[1], b[0], b[1], q[4]); } for (const q of p.M.rampa2 || []) { const a = w(q[0], -q[1]), b = w(q[2], -q[3]); F.rampa(a[0], a[1], b[0], b[1], q[4], q[5]); }
      for (const ad in p.M.nkt || {}) { const q = p.M.nkt[ad], a = w(q.p[0], q.p[2]); o.nkt[ad] = { p: new THREE.Vector3(a[0], q.p[1], a[1]), b: new THREE.Vector3(q.b[0] * c, q.b[1], q.b[2] * c), d: q.d }; } const bb = o.kutu = kutuBul(p.M, w, m); if (!o.nkt.genel) { const L = Math.max(bb.x1 - bb.x0, 1.6), D_ = bb.z1 - bb.z0; o.nkt.genel = { p: new THREE.Vector3((bb.x0 + bb.x1) / 2, Math.min(1.5, bb.h * .42), (bb.z0 + bb.z1) / 2 + c * D_ * .18), b: new THREE.Vector3(.55 * c, .2, .83 * c), d: Math.min(15.5, 2.6 + L * .55 + bb.h * .4) }; }
    });
    ilerle(.88); await new Promise(r => setTimeout(r)); this.Y.kur(this.sahne); for (const m of this.mk) this.Y.film(m.k); this.algi = new Algi(this); ilerle(.97); this.hazir = true; return this;
  }
  /** nokta ışığı: dinamik nesneler (kişi, araç) için SH yerine ortam küpü 6 renk */
  isikAl(p, hed) { const I = this.D.isik, [nx, ny, nz] = I.n, f = (v, a, b, n) => Math.max(0, Math.min(n - 1, Math.round((v - a) / (b - a) * n - .5))), i = f(p.x, I.a[0], I.b[0], nx), j = f(p.y + 1, I.a[1], I.b[1], ny), l = f(p.z, I.a[2], I.b[2], nz); for (let q = 0; q < 6; q++) { const o = ((q * nz + l) * ny * nx + j * nx + i) * 4, g = this.gb, s = I.g / 65025; hed[q].set(g[o] * g[o] * s, g[o + 1] * g[o + 1] * s, g[o + 2] * g[o + 2] * s); } return hed; }
  adim(dt, t, kam) {
    this.t += dt; if (this.t > .12) { this.t = 0; this.Y.lod(kam.position); }
    for (const m of this.mk) { const h = m.hedef; m.hiz += Math.sign(h - m.hiz) * Math.min(Math.abs(h - m.hiz), dt * (m.ivme || .9)); m.cal += ((h > .01 ? 1 : 0) - m.cal) * Math.min(1, dt * 1.5); m.faz = (m.faz + m.hiz * dt) % 4008; ORTAK.uFaz.value[m.i] = m.faz; if (m.k.kay) m.k.kay.value = m.faz % 1336; if (m.cal > .01) { const d = Math.hypot(kam.position.x - m.x, kam.position.z - m.z) - 12; if (d < 34) canlandir(this.Y, m.k, dt, t, m.hiz, m.cal); } } this.algi?.adim(t, dt, kam, window.__o?.oy?.p); const fe = this.O.u.uFen, fh = window.__o?.kip === 'makine' ? 1 : 0; if (fe.value !== fh) fe.value += Math.sign(fh - fe.value) * Math.min(Math.abs(fh - fe.value), dt * 2.2);
  }
  ikaz(m, d) { m.durum = d; this.Y.ikaz(m.k, d); }
  bul(ad, no = 1) { return this.mk.find(m => m.ad === ad && m.no === no) || this.mk.find(m => m.ad === ad); }
  at() { this.Y.at(); this.prob?.dispose(); this.kup?.dispose(); this.zemin?.geometry.dispose(); dokuBirak(`hol/${this.ad}_p.webp`); dokuBirak(`hol/${this.ad}_z.webp`); birak(y => y.startsWith('hol/')); this.sahne.clear(); }
}
function kutuBul(Mt, w, m) { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, h = 2; for (const q of Mt.kati || []) { for (const [x, z] of [w(q[0], q[1]), w(q[2], q[3])]) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } h = Math.max(h, q[5]); } return { x0, x1, z0, z1, h }; }
