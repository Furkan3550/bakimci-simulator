// Çizim motoru: işleyici, kalite, dinamik çözünürlük, döngü
import * as THREE from 'three';
import { ORTAK, gurultuDoku } from './malzeme.js';
import { AYR } from './yigin.js';
import { doku } from './paket.js';
import { A as Ayar } from './durum.js';
export const M = { r: null, kam: new THREE.PerspectiveCamera(62, 1, .08, 1400), sahne: null, dt: 0, t: 0, fps: 60, olcek: 1, telefon: false, adim: [], cizim: null, kayma: { x: 0, y: 0 }, W: 1, H: 1 };
export const KAL = { dusuk: { px: .9, ince: 5, orta: 13, uzak: 15, golge: 0, kup: 128, an: 2, aa: false }, orta: { px: 1.25, ince: 7.5, orta: 20, uzak: 24, golge: 0, kup: 256, an: 4, aa: true }, yuksek: { px: 1.6, ince: 11, orta: 32, uzak: 42, golge: 1024, kup: 256, an: 8, aa: true }, ultra: { px: 2, ince: 18, orta: 60, uzak: 80, golge: 2048, kup: 512, an: 16, aa: true } };
export let K = KAL.orta;
export function kaliteSec() { const dok = matchMedia('(pointer: coarse)').matches, bel = navigator.deviceMemory || (dok ? 4 : 8), ck = navigator.hardwareConcurrency || 4; const g = gpuAdi(); if (/swiftshader|llvmpipe|software/i.test(g)) return 'dusuk'; if (dok) return bel >= 8 && ck >= 8 ? 'orta' : bel >= 4 ? 'orta' : 'dusuk'; if (/rtx|radeon rx [67]|apple m[2-9]/i.test(g)) return 'ultra'; if (/intel|uhd|iris/i.test(g)) return 'orta'; return 'yuksek'; }
let _gpu = null; export function gpuAdi() { if (_gpu !== null) return _gpu; try { const g = M.r?.getContext() || document.createElement('canvas').getContext('webgl2'), e = g.getExtension('WEBGL_debug_renderer_info'); _gpu = String(g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER)); } catch { _gpu = ''; } return _gpu; }
export function kaliteUygula(ad) { K = KAL[ad] || KAL.orta; AYR.ince = K.ince; AYR.orta = K.orta; AYR.uzak = K.uzak; if (M.r) { M.r.shadowMap.enabled = !!K.golge; M.olcek = 1; boyut(); } M.kalite = ad; }
export async function motorKur(tuval) {
  const dok = M.telefon = matchMedia('(pointer: coarse)').matches; const r = M.r = new THREE.WebGLRenderer({ canvas: tuval, antialias: true, powerPreference: 'high-performance', stencil: false }); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1; r.outputColorSpace = THREE.SRGBColorSpace; r.shadowMap.type = THREE.PCFShadowMap; r.shadowMap.autoUpdate = false; r.info.autoReset = true; r.setClearColor(0x9fb4c0);
  ORTAK.uGurultu.value = gurultuDoku(); kaliteUygula(Ayar.kalite === 'oto' ? kaliteSec() : Ayar.kalite); addEventListener('resize', boyut); screen.orientation?.addEventListener?.('change', () => setTimeout(boyut, 200)); window.visualViewport?.addEventListener('resize', boyut); boyut();
  const [at, fl] = await Promise.all([doku('doku/yazi.webp', { sar: false, an: K.an }), filmDizi()]); at.flipY = false; at.needsUpdate = true; ORTAK.uAtlas.value = at; ORTAK.uFilm.value = fl;
  tuval.addEventListener('webglcontextlost', e => { e.preventDefault(); M.kayip = true; }); tuval.addEventListener('webglcontextrestored', () => location.reload());
}
async function filmDizi() { const n = 7, W = 512, H = 684, ims = await Promise.all(Array.from({ length: n }, (_, i) => doku(`doku/film${i}.webp`, { mip: false }))); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true }), a = new Uint8Array(W * H * 4 * n); ims.forEach((t, i) => { x.drawImage(t.image, 0, 0, W, H); a.set(x.getImageData(0, 0, W, H).data, i * W * H * 4); t.dispose(); }); const d = new THREE.DataArrayTexture(a, W, H, n); d.format = THREE.RGBAFormat; d.wrapS = d.wrapT = THREE.RepeatWrapping; d.magFilter = THREE.LinearFilter; d.minFilter = THREE.LinearMipmapLinearFilter; d.generateMipmaps = true; d.anisotropy = K.an; d.needsUpdate = true; return d; }
export function boyut() { const r = M.r; if (!r) return; const W = M.W = Math.max(2, innerWidth), H = M.H = Math.max(2, innerHeight), dp = Math.min(devicePixelRatio || 1, K.px) * M.olcek; r.setPixelRatio(dp); r.setSize(W, H, false); M.kam.aspect = W / H; kaydir(); }
/** görüntü merkezini boş alana taşı: panel genişlikleri px {sol,sag,ust,alt} */
export const BOS = { sol: 0, sag: 0, ust: 0, alt: 0, h: { sol: 0, sag: 0, ust: 0, alt: 0 } };
export function bosluk(b) { Object.assign(BOS.h, { sol: 0, sag: 0, ust: 0, alt: 0 }, b); }
function kaydir() { const { W, H } = M, x = (BOS.sol - BOS.sag) / 2, y = (BOS.ust - BOS.alt) / 2; if (Math.abs(x) + Math.abs(y) < .5) M.kam.clearViewOffset(); else M.kam.setViewOffset(W, H, -x, -y, W, H); M.kam.updateProjectionMatrix(); }
let son = 0, yavas = 0, hizli = 0, fsay = 0, ftop = 0, lodT = 0;
export function dongu(t) {
  requestAnimationFrame(dongu); if (M.kayip || document.hidden) { son = t; return; } if (Ayar.fps && t - son < 1000 / Ayar.fps - 1.5) return; const ham = (t - son) / 1000; son = t; const dt = M.dt = Math.min(.05, Math.max(.001, ham)); M.t += dt; ORTAK.uZ.value = M.t % 3600;
  ftop += ham; fsay++; if (ftop > .5) { M.fps = fsay / ftop; ftop = fsay = 0; uyarla(); }
  let d = 0; for (const k of ['sol', 'sag', 'ust', 'alt']) { const f = BOS.h[k] - BOS[k]; if (Math.abs(f) > .5) { BOS[k] += f * Math.min(1, dt * 9); d = 1; } else if (f) { BOS[k] = BOS.h[k]; d = 1; } } if (d) kaydir();
  for (const f of M.adim) f(dt, M.t); if (M.sahne && !M.dur) { if (K.golge && M.golge) { M.r.shadowMap.needsUpdate = true; } M.r.render(M.sahne, M.kam); } M.sonra?.(dt);
}
function uyarla() { if (Ayar.dinamik === false || document.hidden || M.yukleniyor) return; const hd = Ayar.fps && Ayar.fps < 50 ? Ayar.fps * .9 : 48; if (M.fps < hd) { yavas++; hizli = 0; } else if (M.fps > 57 || (Ayar.fps && M.fps > Ayar.fps * .97)) { hizli++; yavas = 0; } else yavas = hizli = 0; if (yavas >= 3 && M.olcek > .55) { M.olcek = Math.max(.55, M.olcek - .1); yavas = 0; boyut(); } if (hizli >= 12 && M.olcek < 1) { M.olcek = Math.min(1, M.olcek + .05); hizli = 0; boyut(); } }
