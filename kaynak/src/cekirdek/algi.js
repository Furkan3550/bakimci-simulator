// Sensör lambaları: yeşil = besleme, öbürü = çıkış. Algılayınca yanar. Yerleri tools/led.py modele ışın atarak bulur (M.led).
import * as THREE from 'three'; import { malzeme } from './malzeme.js'; import { Isilti } from '../dis/isilti.js';
/** parça anahtarı -> lamba türü; kartta gösterilen açıklama */
export const LAMBA = { kenar: 'kenar', fotosel: 'isaret', register: 'isaret', kamera: 'cakar', lel: 'gaz', tarayici: 'alan', dedektor: 'metal', alev: 'alev', kalinlik: 'sabit', viskozite: 'doz' };
export const LAMBANE = {
  isaret: 'Yeşil lamba, sensöre elektrik geliyor demek. Öbür lamba, işaret önünden her geçtiğinde yanıp söner. Hiç yanmıyorsa ya da hiç sönmüyorsa sensör kirlenmiş, kaymış ya da öğretilmemiştir.',
  yuk: 'Önünde yük varken lamba yanar. Film arabası yükün üstüne çıkınca söner, kumanda üst sarımı yaptırıp arabayı indirir.',
  kenar: 'Yeşil lamba, sensöre elektrik geliyor demek. Sarı lamba, film kayıp da düzeltme komutu verildiğinde yanar. Durmadan yanıp sönüyorsa kazanç fazladır.',
  cakar: 'Çakar her baskı boyunda bir kez patlar. O kısacık ışık, hızla akan filmi donmuş gibi gösterir.',
  gaz: 'Yeşil yanıyorsa ölçüyor ve değer güvenli demek. Kırmızı yanıp sönüyorsa alarm sınırı aşılmıştır.',
  alan: 'Yeşil: çevresi boş. Sarı: uyarı alanındasın, araç yavaşlar. Kırmızı: koruma alanındasın, araç durur. Yanına yaklaşıp uzaklaşarak dene.',
  metal: 'Yeşil: temiz. Metal geçince kırmızı yanar.',
  alev: 'Sensör alevi görünce sarı lamba yanar. Brülör çalışırken sönüyorsa önce sensörün camına bak, islenmiş olabilir.',
  sabit: 'Sarı lamba ölçüm açıkken yanar. Yanarken ölçüm aralığına el sokulmaz.',
  doz: 'Sarı lamba, koyulaşan mürekkebe solvent veren valf açıldığında kısa kısa yanar.' };
const YESIL = [.03, .95, .22], SARI = [1, .56, .03], KIR = [1, .05, .03], BEYAZ = [.85, .95, 1], _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _y = new THREE.Vector3(0, 1, 0), _s = new THREE.Vector3(), _p = new THREE.Vector3();
export class Algi {
  constructor(hol) {
    const L = this.L = []; hol.mk.forEach(m => (m.J.M.led || []).forEach((q, j) => { const p = new THREE.Vector3(q[0], q[1], q[2]).applyMatrix4(m.mt), n = new THREE.Vector3(q[3], q[4], q[5]).transformDirection(m.mt), kk = q[7] ? 0 : 1, y = Math.abs(n.y) > .9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), b = new THREE.Vector3().crossVectors(n, y).normalize(); L.push({ m, t: q[6], p, n, b, kk, f: m.i * 1.37 + j * 2.11, bir: 0, r: kk ? .0055 : .0034 }); }));
    if (!L.length) return; const g = new THREE.SphereGeometry(1, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), n = g.attributes.position.count; g.deleteAttribute('uv'); g.setAttribute('renk', new THREE.BufferAttribute(new Uint8Array(n * 4).fill(255), 4, true)); const rm = new Uint8Array(n * 4); for (let i = 0; i < n; i++) rm.set([70, 0, 150, 255], i * 4); g.setAttribute('rme', new THREE.BufferAttribute(rm, 4, true));
    const me = this.me = new THREE.InstancedMesh(g, malzeme(hol.O, 'o', { ad: 'algi' }), L.length * 3); L.forEach((l, i) => { _q.setFromUnitVectors(_y, l.n); for (let k = 0; k < 3; k++) { _p.copy(l.p).addScaledVector(l.b, k === 2 ? 0 : (k ? 1 : -1) * l.kk * .010); const r = k === 2 ? (l.kk ? .021 : 0) : k && !l.kk ? 0 : l.r; if (k === 2) _p.addScaledVector(l.n, -.0008); _m.compose(_p, _q, _s.set(r, k === 2 ? r * .10 : r * .8, r)); me.setMatrixAt(i * 3 + k, _m); if (k === (l.kk ? 1 : 0)) l.q = _p.clone().addScaledVector(l.n, .004); } });
    me.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(L.length * 9), 3); this.renk = me.instanceColor; L.forEach((l, i) => { this.koy(i * 3 + 2, SARI, 0); this.koy(i * 3 + 1, YESIL, l.kk); this.koy(i * 3, SARI, 0); }); me.computeBoundingSphere(); me.matrixAutoUpdate = false; me.castShadow = false; hol.sahne.add(me); this.I = new Isilti(hol.sahne, 40);
  }
  koy(i, c, o) { const k = .035 + .965 * o; this.renk.setXYZ(i, c[0] * k, c[1] * k, c[2] * k); this.renk.needsUpdate = true; }
  adim(t, dt, kam, oy) {
    if (!this.me) return; const I = this.I; I.bas(); this.L.forEach((l, i) => {
      const C = kam.position, d = Math.hypot(C.x - l.p.x, C.y - l.p.y, C.z - l.p.z); if (d > 16) return; const m = l.m, cal = m.cal > .5; let on = 0, c = SARI, boy = .11;
      if (l.t === 'isaret') on = m.cal > .02 || m.faz ? (((m.faz + l.f * .1) % .6) + .6) % .6 < .15 ? 1 : 0 : 0;
      else if (l.t === 'yuk') on = m.cal > .1 && Math.sin(t * .5 + l.f) > .82 ? 0 : 1;
      else if (l.t === 'kenar') on = m.cal > .1 && Math.sin(t * 2.3 + l.f) + .5 * Math.sin(t * 5.1 + l.f * 2) > .45 ? 1 : 0;
      else if (l.t === 'cakar') { on = cal && (m.faz % .6) < Math.max(.05, m.hiz * .03) ? 1 : 0; c = BEYAZ; boy = .5; }
      else if (l.t === 'gaz') { c = m.durum === 2 ? KIR : YESIL; on = m.durum === 2 ? (t % .6 < .3 ? 1 : 0) : 1; }
      else if (l.t === 'alan') { const u = oy ? Math.hypot(oy.x - l.p.x, oy.z - l.p.z) : 9; c = u < 1.5 ? KIR : u < 3.4 ? SARI : YESIL; on = 1; }
      else if (l.t === 'metal') { const z = (t + l.f * 9) % 47; c = cal && z < 1.4 ? KIR : YESIL; on = 1; }
      else if (l.t === 'alev' || l.t === 'sabit') on = cal ? 1 : 0;
      else if (l.t === 'doz') on = cal && (t + l.f * 3.3) % 7.5 < .7 ? 1 : 0;
      const k = on + (c === SARI ? 0 : c === KIR ? 10 : c === YESIL ? 20 : 30); if (k !== l.bir) { l.bir = k; this.koy(i * 3, c, on); }
      const s = (C.x - l.q.x) * l.n.x + (C.y - l.q.y) * l.n.y + (C.z - l.q.z) * l.n.z; if (on && (s > 0 || !l.kk)) { const g = .5 * Math.min(1, 1.5 / Math.max(.6, d * .35)); I.ek(l.q.x, l.q.y, l.q.z, c[0] * g, c[1] * g, c[2] * g, boy); }
    }); I.bit();
  }
}
