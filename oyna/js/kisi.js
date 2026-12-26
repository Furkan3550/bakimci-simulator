/* İnsanlar: hareket yakalama animasyonlu, gerçek ölçülü karakterler */
import { THREE, scene, glb, json, ikili, clamp, lerp, damp, canli, uzak, DURUM, U, K, rasgele, aciFark } from './cekirdek.js?216f988';
import * as SK from '../lib/SkeletonUtils.js?216f988';
export const KLIP = {}; const MODEL = {}; let AB;
export async function klipYukle() {
  const [h, b] = await Promise.all([json('anim.json'), ikili('anim.bin')]); const ad = s => s.replace(/\s/g, '_'), B = ['Bip01', ...h.bones.map(ad)], F = h.fingers.map(ad), nb = B.length; AB = h;
  for (const c of h.clips) { const q = new Int16Array(b, c.o, c.f * nb * 4), p = new Float32Array(b.slice(c.o + c.f * nb * 8, c.o + c.f * nb * 8 + c.f * 12)), f = new Int16Array(b.slice(c.o + c.f * nb * 8 + c.f * 12, c.o + c.f * nb * 8 + c.f * 12 + F.length * 8)), t = Float32Array.from({ length: c.f }, (_, i) => i * c.d / (c.f - 1)), T = [];
    for (let j = 0; j < nb; j++) { const v = new Float32Array(c.f * 4); for (let i = 0; i < c.f; i++) for (let k = 0; k < 4; k++) v[i * 4 + k] = q[(i * nb + j) * 4 + k] / 32767; T.push(new THREE.QuaternionKeyframeTrack(B[j] + '.quaternion', t, v)); } T.push(new THREE.VectorKeyframeTrack('Bip01.position', t, p)); F.forEach((n, j) => T.push(new THREE.QuaternionKeyframeTrack(n + '.quaternion', [0], [0, 1, 2, 3].map(k => f[j * 4 + k] / 32767))));
    const k = new THREE.AnimationClip(c.n, c.d, T); k.loop = c.loop; k.hiz = c.v; KLIP[c.n] = k; }
}
export async function modelYukle(ad) { if (MODEL[ad]) return MODEL[ad]; return MODEL[ad] = glb(`kisi/${ad}.glb`).then(g => { g.scene.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; const m = o.material; m.envMapIntensity = .9; const kafa = /head/.test(m.name); if (/opacity/.test(m.name)) { m.alphaTest = .35; m.transparent = false; m.side = THREE.DoubleSide; } if (kafa) { m.roughness = .62; m.roughnessMap = null; } } }); const r = g.scene.getObjectByName('Bip01'); g.boyOran = r ? r.position.y / .94 : 1; return g; }); }
export class Kisi {
  constructor(g) { this.g = SK.clone(g.scene); this.kok = new THREE.Group(); this.kok.add(this.g); this.g.scale.setScalar(clamp(g.boyOran, .88, 1.08)); this.mix = new THREE.AnimationMixer(this.g); this.act = {}; this.simdi = null; this.k = {}; this.g.traverse(o => { if (o.isBone) this.k[o.name.replace('Bip01_', '')] = o; }); this.konus = 0; this.goz = Math.random() * 4; this.basHedef = null; this.by = 0; this.bp = 0; scene.add(this.kok); }
  a(ad) { if (!this.act[ad]) { const x = this.act[ad] = this.mix.clipAction(KLIP[ad]); if (!KLIP[ad].loop) { x.setLoop(THREE.LoopOnce); x.clampWhenFinished = true; } } return this.act[ad]; }
  oyna(ad, gecis = .3, hiz = 1) { if (this.simdi === ad) return this.a(ad); const n = this.a(ad), o = this.simdi && this.act[this.simdi]; n.reset(); n.timeScale = hiz; n.setEffectiveWeight(1); n.fadeIn(gecis).play(); if (o) o.fadeOut(gecis); this.simdi = ad; return n; }
  /* yürüyüş karışımı: bekleme – yürüme – koşu – depar, adımlar eş fazlı */
  hareket(v, dt, bekle = 'idle') {
    if (!this.yur) { this.yur = { f: 0, w: {} }; for (const n of [bekle, 'walk', 'run', 'sprint']) { const x = this.a(n); x.reset().play(); x.setEffectiveWeight(0); this.yur.w[n] = 0; } } const Y = this.yur, W = { [bekle]: 0, walk: 0, run: 0, sprint: 0 }; if (this.simdi && this.simdi !== 'yur') { this.act[this.simdi].fadeOut(.2); } this.simdi = 'yur';
    if (v < 1.4) { const t = clamp(v / 1.1, 0, 1); W[bekle] = 1 - t; W.walk = t; } else if (v < 3.07) { const t = clamp((v - 1.6) / 1.2, 0, 1); W.walk = 1 - t; W.run = t; } else { const t = clamp((v - 3.3) / 2, 0, 1); W.run = 1 - t; W.sprint = t; }
    const cp = v < 1.4 ? KLIP.walk.duration * 1.4 / Math.max(v, .6) : v < 3.07 ? lerp(KLIP.walk.duration * 1.4 / v, KLIP.run.duration * 3.07 / v, W.run) : lerp(KLIP.run.duration * 3.07 / v, KLIP.sprint.duration * 5.84 / v, W.sprint); Y.f = (Y.f + dt / cp) % 1;
    for (const n in W) { Y.w[n] = damp(Y.w[n] ?? 0, W[n], 11, dt); const x = this.a(n); if (!x.isRunning() && n === bekle) x.play(); x.enabled = true; x.paused = false; x.setEffectiveWeight(Y.w[n]); if (n !== bekle) { x.setEffectiveTimeScale(0); x.time = ((Y.f + (n === 'walk' ? 0 : .02)) % 1) * KLIP[n].duration; if (!x.isRunning()) x.play(); } } return Y.f;
  }
  hareketBitir() { if (!this.yur) return; for (const n in this.yur.w) { const x = this.a(n); x.fadeOut(.2); } this.yur = null; }
  guncelle(dt) {
    this.mix.update(dt); const k = this.k, t = DURUM.t + this.goz; if (k.Head) { let y = 0, p = 0; if (this.basHedef) { const h = k.Head.getWorldPosition(_v), d = _w.copy(this.basHedef).sub(h); y = clamp(aciFark(this.kok.rotation.y, Math.atan2(d.x, d.z)), -1.05, 1.05); p = clamp(-Math.atan2(d.y, Math.hypot(d.x, d.z)), -.5, .5); if (Math.abs(aciFark(this.kok.rotation.y, Math.atan2(d.x, d.z))) > 1.9) y = 0; } this.by = damp(this.by, y, 5, dt); this.bp = damp(this.bp, p, 5, dt); if (Math.abs(this.by) > .01 || Math.abs(this.bp) > .01) for (const [b, w] of [[k.Neck, .4], [k.Head, .6]]) { b.getWorldQuaternion(_q); _r.setFromAxisAngle(_y, this.by * w); _q2.setFromAxisAngle(_v.set(Math.cos(this.kok.rotation.y + this.by), 0, -Math.sin(this.kok.rotation.y + this.by)), this.bp * w); _r.premultiply(_q2).multiply(_q); b.parent.getWorldQuaternion(_q).invert(); b.quaternion.copy(_q.multiply(_r)); b.updateMatrixWorld(); } }
    if (k.LEyeBlinkTop) { if (!this.g0) { this.g0 = {}; for (const n of ['LEyeBlinkTop', 'REyeBlinkTop', 'MJaw']) if (k[n]) this.g0[n] = k[n].quaternion.clone(); } const kr = (t * .27 + Math.sin(t * .7) * .1) % 1 < .022 ? 1 : 0; for (const n of ['LEyeBlinkTop', 'REyeBlinkTop']) if (k[n]) k[n].quaternion.copy(this.g0[n]).multiply(_q.setFromAxisAngle(_z, -kr * .42)); if (k.MJaw) { this.cene = damp(this.cene || 0, this.konus > 0 ? (.5 + .5 * Math.sin(t * 17)) * (.5 + .5 * Math.sin(t * 6.3 + 1)) : 0, 22, dt); k.MJaw.quaternion.copy(this.g0.MJaw).multiply(_q.setFromAxisAngle(_z, -this.cene * .2)); } if (this.konus > 0) this.konus -= dt; }
  }
}
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _r = new THREE.Quaternion(), _y = new THREE.Vector3(0, 1, 0), _z = new THREE.Vector3(0, 0, 1);
/* iki kemikli ters kinematik: a-b-c zinciri (omuz-dirsek-el ya da kalça-diz-ayak), kutup: dirsek/dizin baktığı yön (dünya) */
const _A = new THREE.Vector3(), _B = new THREE.Vector3(), _C = new THREE.Vector3(), _D = new THREE.Vector3(), _E = new THREE.Vector3(), _F = new THREE.Vector3(), _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion();
const dondur = (b, eski, yeni) => { _qa.setFromUnitVectors(eski.normalize(), yeni.normalize()); b.getWorldQuaternion(_qb).premultiply(_qa); b.parent.getWorldQuaternion(_qa).invert(); b.quaternion.copy(_qa.multiply(_qb)); b.updateMatrixWorld(true); };
export function uzuvIK(a, b, c, hedef, kutup) { a.getWorldPosition(_A); b.getWorldPosition(_B); c.getWorldPosition(_C); const l1 = _A.distanceTo(_B), l2 = _B.distanceTo(_C); _D.copy(hedef).sub(_A); const d = Math.min(_D.length(), (l1 + l2) * .995); _D.normalize(); const x = (l1 * l1 - l2 * l2 + d * d) / (2 * d), y = Math.sqrt(Math.max(l1 * l1 - x * x, 0)); _E.copy(kutup).addScaledVector(_D, -kutup.dot(_D)).normalize(); _F.copy(_A).addScaledVector(_D, x).addScaledVector(_E, y); dondur(a, _B.clone().sub(_A), _F.clone().sub(_A)); b.getWorldPosition(_B); c.getWorldPosition(_C); dondur(b, _C.sub(_B), hedef.clone().sub(_B)); }
/* elde taşınan eşya: sağ el kemiğine bağlanır (kemik uzayı cm'dir) */
export function eleAl(k, nesne, el = 'R', kon = [8, 0, 3], don = [0, 0, 0]) { const b = k.k[el + '_Hand']; if (!b) return; nesne.scale.setScalar(100); nesne.position.set(...kon); nesne.rotation.set(...don); b.add(nesne); return nesne; }

/* ---------- yayalar ---------- */
import { BLOK, zeminH } from './arazi.js?216f988';
const R = rasgele(77); export const YAYA = [], NPC = [];
export async function yayaKur() {
  const n = K().yaya, M = await Promise.all(['e1', 'e2', 'e3', 'e4', 'k1', 'k2', 'k3'].map(modelYukle)); for (const y of YAYA) scene.remove(y.p.kok); YAYA.length = 0;
  for (let i = 0; i < n; i++) { const p = new Kisi(M[i % 7]); YAYA.push({ p, b: [Math.floor(R() * 4), Math.floor(R() * 4)], s: R() * 444, yon: R() < .5 ? 1 : -1, v: 1.05 + R() * .5, o: (R() - .5) * 2.2, kac: 0, tel: R() < .18 }); }
}
export function yayaGuncelle(dt, arac) {
  const kx = DURUM.kx, kz = DURUM.kz; for (const y of YAYA) {
    const S = 55.6, q = ((y.s % (S * 8)) + S * 8) % (S * 8), sd = Math.floor(q / (S * 2)), o = q % (S * 2) - S, cx = BLOK[y.b[0]], cz = BLOK[y.b[1]], w = S + y.o * .55; let [x, z, a] = [[cx + o, cz - w, Math.PI / 2], [cx + w, cz + o, 0], [cx - o, cz + w, -Math.PI / 2], [cx - w, cz - o, Math.PI]][sd]; if (y.yon < 0) a += Math.PI; const d = uzak(x, z, kx, kz);
    if (d > 150) { // görünmeyen yayayı oyuncunun çevresine taşı
      const bx = BLOK.reduce((m, v) => Math.abs(v - kx) < Math.abs(m - kx) ? v : m, 999), bz = BLOK.reduce((m, v) => Math.abs(v - kz) < Math.abs(m - kz) ? v : m, 999); if (Math.abs(kx) < 330 && Math.abs(kz) < 330) { const c = clamp(BLOK.indexOf(bx) + Math.floor(R() * 3) - 1, 0, 3), r = clamp(BLOK.indexOf(bz) + Math.floor(R() * 3) - 1, 0, 3); y.b = [c, r]; y.s = R() * 444; } y.p.kok.visible = false; continue; }
    y.p.kok.visible = true; let v = y.v; if (arac && arac.hiz > 4 && d < 9) y.kac = 1.2; y.kac = Math.max(0, y.kac - dt); if (y.kac) v = 3.3; else if (!arac && d < 1.2) v = 0; y.vv = damp(y.vv ?? v, v, 6, dt); y.s += y.vv * y.yon * dt; y.p.kok.position.set(x, zeminH(x, z) + .01, z); y.a = y.a ?? a; y.a += aciFark(y.a, a) * (1 - Math.exp(-dt * 6)); y.p.kok.rotation.y = y.a; y.sn = (y.sn || 0) + dt; const adim = d < 28 ? 0 : d < 55 ? .032 : d < 90 ? .07 : .15; if (y.sn >= adim) { y.p.kok._atla = false; y.p.hareket(y.vv, y.sn); y.p.guncelle(y.sn); y.sn = 0; } else y.p.kok._atla = true;
  }
}
/* sabit duran görevli: {x,z,y,a,anim} */
export async function npcKoy(ad, model, x, y, z, a, anim = 'idle') { const p = new Kisi(await modelYukle(model)); p.kok.position.set(x, y, z); p.kok.rotation.y = a; p.oyna(anim, 0); p.mix.update(R() * 5); const o = { ad, p, x, y, z, a, a0: a, anim }; NPC.push(o); return o; }
export function npcGuncelle(dt, oyuncu) { for (const n of NPC) { const d = uzak(n.x, n.z, DURUM.kx, DURUM.kz); n.p.kok.visible = d < 95 && !n.gizli; if (!n.p.kok.visible) continue; n.p.basHedef = d < 5 && oyuncu ? oyuncu : null; if (n.don != null) { n.p.kok.rotation.y += aciFark(n.p.kok.rotation.y, n.don) * (1 - Math.exp(-dt * 4)); } n.sn = (n.sn || 0) + dt; if (n.sn > (d < 9 ? 0 : d < 20 ? .030 : d < 40 ? .06 : .12)) { n.p.kok._atla = false; n.p.guncelle(n.sn); n.sn = 0; } else n.p.kok._atla = true; } }
