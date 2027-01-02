// Hareketli tekil modeller (tır, dorse, transpalet, palet, düzenek): .bs paketinden THREE.Group ağacı
import * as THREE from 'three';
import { malzeme } from './malzeme.js';
const S_ = { o: 1, k: 1 };
export class Model {
  constructor(J, O, { golge = true, vur = null, sec = null, ek = null } = {}) {
    this.J = J; this.M = J.M; this.O = O; this.kok = new THREE.Group(); this.g = {}; this.kucuk = []; const SR = { c: 6, z: 1, t: 0 };
    for (const nd of J.N) { if (sec && !sec(nd)) continue; const pv = nd.x.pivot; let h = this.kok; if (pv) { h = this.g[nd.ad] ||= (() => { const g = new THREE.Group(); g.position.set(...pv); g.userData = { x: nd.x, ad: nd.ad, p0: new THREE.Vector3(...pv) }; this.kok.add(g); return g; })(); }
      for (const p of nd.p) { const m = new THREE.Mesh(p.g, malzeme(O, p.m, ek ? { ad: ek.ad, ...ek } : {})); m.position.set(...nd.t); m.scale.setScalar(nd.s); m.castShadow = golge && !!S_[p.m]; m.receiveShadow = true; m.renderOrder = SR[p.m] || 0; m.userData.s = nd.x.s | 0; if (nd.x.s) this.kucuk.push(m); h.add(m); } }
  }
  mal(ad, m) { this.g[ad]?.traverse(o => { if (o.isMesh) o.material = m; }); }
  lod(d) { for (const m of this.kucuk) m.visible = d < (m.userData.s === 2 ? 9 : 26); }
  gor(ad, v) { const g = this.g[ad]; if (g) g.visible = v; }
  at() { this.kok.removeFromParent(); }
}
export const EKS = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };
