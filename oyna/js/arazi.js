/* Arazi, deniz, ağaçlar, çimen */
import { THREE, scene, camera, U, K, clamp, lerp, yumusa, uzak, rasgele, doku, mal, ozel, glb, birles, mat4, katiEkle, canli, GURULTU, DURUM, silG, acGeo } from './cekirdek.js?1c6ffad';
export const YOLLAR = [-260, -130, 0, 130, 260], YG = 14, KENAR = 267, RUZGAR = { x: 0, z: -600 }, TEPE = 38, ISKELE = { x0: -7, x1: 7, z1: 372 }, SU = -1.5;
export const BLOK = [-195, -65, 65, 195];
const h2 = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
export const gurultu = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = yumusa(0, 1, x - i), v = yumusa(0, 1, y - j); return lerp(lerp(h2(i, j), h2(i + 1, j), u), lerp(h2(i, j + 1), h2(i + 1, j + 1), u), v); };
const fbm = (x, y) => gurultu(x, y) * .5 + gurultu(x * 2.1 + 4, y * 2.1 + 1) * .27 + gurultu(x * 4.3 + 9, y * 4.3 + 3) * .15 + gurultu(x * 8.7, y * 8.7) * .08;
function ham(x, z) {
  const d = Math.max(Math.abs(x) - 288, -z - 288, 0), n = fbm(x * .006 + 5, z * .006 + 9), sirt = 1 - Math.abs(gurultu(x * .0042 + 2, z * .0042 + 7) * 2 - 1);
  let h = yumusa(0, 190, d) * (4 + 44 * n) + yumusa(230, 700, d) * (150 * sirt * (.45 + n)) + yumusa(600, 1500, d) * 160 * sirt + (d > 0 ? gurultu(x * .05, z * .05) * 1.6 * yumusa(0, 60, d) : 0);
  const g = yumusa(270, 335, z); h = lerp(h, h * .12 - 8, g * (1 - yumusa(360, 700, Math.abs(x)) * .8)); if (z > 268 && Math.abs(x) < 340) h = -8 * yumusa(270, 345, z) + (z > 275 ? (gurultu(x * .06, z * .06) - .5) * .5 : 0);
  if (z < -272) { const p = TEPE * yumusa(-280, -520, z), wr = 1 - yumusa(10, 60, Math.abs(x)), wp = 1 - yumusa(74, 150, uzak(x, z, RUZGAR.x, RUZGAR.z)); h = lerp(h, p, Math.max(z > -615 ? wr : 0, wp)); } { const dm = Math.abs(z + 277); if (dm < 24 && Math.abs(x) < 380) h = lerp(h, Math.min(h, 0), (1 - yumusa(9, 23, dm)) * (1 - yumusa(352, 372, Math.abs(x)))); } return h;
}
/* iç ızgara (ince) + dış ızgara (uzak dağlar) */
const TN = 224, TS = 1568, TX = -784, TZ = -940, th = TS / TN, H = new Float32Array((TN + 1) ** 2); for (let j = 0; j <= TN; j++) for (let i = 0; i <= TN; i++) H[j * (TN + 1) + i] = ham(TX + i * th, TZ + j * th);
export const sehirde = (x, z) => Math.abs(x) < KENAR + 4 && Math.abs(z) < KENAR + 4;
export function araziH(x, z) { const fx = clamp((x - TX) / th, 0, TN - .001), fz = clamp((z - TZ) / th, 0, TN - .001), i = fx | 0, j = fz | 0, u = fx - i, v = fz - j, k = j * (TN + 1) + i, a = H[k], b = H[k + 1], c = H[k + TN + 1], d = H[k + TN + 2]; return u + v < 1 ? a + (b - a) * u + (c - a) * v : d + (c - d) * (1 - u) + (b - d) * (1 - v); }
export const blokNo = v => { for (let i = 0; i < 4; i++) if (v > YOLLAR[i] + YG / 2 && v < YOLLAR[i + 1] - YG / 2) return i; return -1; };
export const YUKSELTI = []; // {x0,z0,x1,z1,h} rampa/platform gibi düz ekler
export function zeminH(x, z) {
  if (sehirde(x, z)) { let h = blokNo(x) >= 0 && blokNo(z) >= 0 ? .16 : 0; return h; }
  if (z > 260 && z < ISKELE.z1 && x > ISKELE.x0 && x < ISKELE.x1) return .12;
  if (z < -262 && z > -572 && Math.abs(x) < 6.2) return Math.max(araziH(x, z), 0) + .1;
  if (uzak(x, z, RUZGAR.x, RUZGAR.z) < 33) return TEPE + .06; return araziH(x, z);
}
export function zeminHY(x, z, y) { let h = zeminH(x, z); for (const q of YUKSELTI) if (x > q.x0 && x < q.x1 && z > q.z0 && z < q.z1) { const v = q.f ? q.f(x, z) : q.h; if (v > h && v < y + .55) h = v; } return h; }
export const BLOKTUR = {}; // "c,r" -> 'cim' | 'beton' | 'kaldirim'
export function zeminTur(x, z) {
  if (sehirde(x, z)) { const c = blokNo(x), r = blokNo(z); if (c < 0 || r < 0) return 'asfalt'; const lx = Math.abs(x - BLOK[c]), lz = Math.abs(z - BLOK[r]); if (lx > 54 || lz > 54) return 'kaldirim'; return BLOKTUR[c + ',' + r] || 'beton'; }
  if (z > 260 && z < ISKELE.z1 && Math.abs(x) < 7) return 'ahsap'; if (z < 0 && z > -572 && Math.abs(x) < 6.2) return 'asfalt'; if (uzak(x, z, RUZGAR.x, RUZGAR.z) < 33) return 'beton'; const h = araziH(x, z); if (z > 262 && h < 1.2) return h < SU ? 'su' : 'kum'; return 'cim';
}
/* dalga dalga karışan zemin malzemesi */
const cimD = doku('doku/cim_d.webp', { srgb: true }), cimN = doku('doku/cim_n.webp'), orD = doku('doku/orman_d.webp', { srgb: true }), kaD = doku('doku/kaya_d.webp', { srgb: true }), kaN = doku('doku/kaya_n.webp'), kuD = doku('doku/kum_d.webp', { srgb: true });
export const cimRenk = { value: new THREE.Color(.92, 1.22, .62) };
function araziMat(sadeCim) {
  const m = new THREE.MeshStandardMaterial({ map: cimD, normalMap: cimN, roughness: .95, vertexColors: false }); m.defines.ISLAKLIK = '.55'; if (sadeCim) m.defines.SADE = 1;
  return ozel(m, 'arazi' + (sadeCim ? 1 : 0), s => {
    Object.assign(s.uniforms, { orD: { value: orD }, kaD: { value: kaD }, kaN: { value: kaN }, kuD: { value: kuD }, cimRenk });
    s.vertexShader = s.vertexShader.replace('#include <uv_vertex>', '#include <uv_vertex>\n vMapUv=(modelMatrix*vec4(position,1.)).xz*.28; vNormalMapUv=vMapUv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D orD,kaD,kaN,kuD;uniform vec3 cimRenk;').replace('#include <map_fragment>', `
     vec3 gw=normalize(inverseTransformDirection(normalize(vNormal),viewMatrix)); vec2 q=vDW.xz; float n1=gf(q*.021),n2=gn(q*.19); vec2 u=vMapUv; mat2 r=mat2(.8,.6,-.6,.8);
     vec3 a=mix(texture2D(map,u).rgb,texture2D(map,r*u*.31+.3).rgb,.45); vec3 b=mix(texture2D(orD,u*.8).rgb,texture2D(orD,r*u*.27).rgb,.5); a*=cimRenk; b*=vec3(.82,.95,.66);
     vec3 c=mix(a,b,smoothstep(.42,.62,n1+n2*.12)); c*=.72+.62*gf(q*.05+3.);
     float ky=0.,km=0.;
     #ifndef SADE
      float eg=1.-gw.y; ky=smoothstep(.16,.30,eg+n2*.10-.04)*step(1.5,vDW.y); vec3 k1=texture2D(kaD,vec2(q.x+q.y,vDW.y*1.2)*.09).rgb*.6+texture2D(kaD,q*.045).rgb*.4; k1*=vec3(.95,.97,1.); km=smoothstep(1.3,.3,vDW.y+n2*.5)*step(255.,vDW.z); vec3 k2=mix(texture2D(kuD,q*.22).rgb,texture2D(kuD,r*q*.07).rgb,.4)*vec3(1.05,1.0,.92); k2*=mix(1.,.52,smoothstep(-.7,-1.4,vDW.y)); c=mix(c,k1,ky); c=mix(c,k2,km);
     #endif
     diffuseColor.rgb*=c;`).replace('#include <normal_fragment_maps>', THREE.ShaderChunk.normal_fragment_maps.replace('vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;', `vec3 mapN=texture2D(normalMap,vNormalMapUv).xyz*2.-1.; mapN.xy*=.8;
     #ifndef SADE
      mapN=mix(mapN,texture2D(kaN,vDW.xz*.06).xyz*2.-1.,ky); mapN.xy*=1.-km*.8;
     #endif`));
  });
}
export const M_CIM = araziMat(true); M_CIM.vertexColors = false; const M_ARAZI = araziMat(false);
export let denizMat;
export function araziKur() {
  { const g = new THREE.PlaneGeometry(TS, TS, TN, TN); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) + TX + TS / 2, z = p.getZ(i) + TZ + TS / 2; p.setXYZ(i, x, H[i] - (Math.abs(x) < 263 && Math.abs(z) < 263 ? 1.2 : .02), z); } g.computeVertexNormals(); { const KR = 28, I = g.index, W = TN; for (let bj = 0; bj < TN / KR; bj++) for (let bi = 0; bi < TN / KR; bi++) { const ix = new Uint32Array(KR * KR * 6); let k = 0, y0 = 1e9, y1 = -1e9; for (let j = 0; j < KR; j++) for (let i = 0; i < KR; i++) { const o = ((bj * KR + j) * W + bi * KR + i) * 6; for (let e = 0; e < 6; e++) { const v = I.getX(o + e); ix[k++] = v; const y = p.getY(v); if (y < y0) y0 = y; if (y > y1) y1 = y; } } const q = new THREE.BufferGeometry(); q.attributes = g.attributes; q.setIndex(new THREE.BufferAttribute(ix, 1)); const s = KR * th; q.boundingSphere = new THREE.Sphere(new THREE.Vector3(TX + (bi + .5) * s, (y0 + y1) / 2, TZ + (bj + .5) * s), Math.hypot(s * .71, (y1 - y0) / 2)); const m = new THREE.Mesh(q, M_ARAZI); m.receiveShadow = true; m.userData.parca = true; m.name = 'arazi'; scene.add(m); } } }
  { // uzak dağlar: halka
    const N = 96, R = [760, 900, 1100, 1400, 1800, 2400, 3200, 4200], P = [], I = []; const cx = 0, cz = -160; R.forEach((r, j) => { for (let i = 0; i <= N; i++) { const a = i / N * 6.28318, x = cx + Math.cos(a) * r, z = cz + Math.sin(a) * r; let h = ham(x, z); if (z > 300) h = lerp(h, -9, yumusa(300, 420, z) * (1 - yumusa(900, 2600, Math.abs(x)) * (z < 1500 ? .9 : 0))); if (j === 0) h = Math.min(h, araziH(clamp(x, TX, TX + TS), clamp(z, TZ, TZ + TS))) - 6; P.push(x, h, z); } }); for (let j = 0; j < R.length - 1; j++) for (let i = 0; i < N; i++) { const a = j * (N + 1) + i; I.push(a, a + 1, a + N + 1, a + 1, a + N + 2, a + N + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(I); g.computeVertexNormals(); const m = new THREE.Mesh(g, M_ARAZI); m.receiveShadow = false; m.userData.canli = true; m.name = 'uzakdag'; scene.add(m); }
  { // tepe yolu
    const as = mal('asfalt', { t: 4, tanim: { KARISIK: '1.', ISLAKLIK: '.8' } }); const P = [], Q = [], I = [], C = []; let n = 0; for (let z = -262; z >= -572; z -= 2) { for (const x of [-6, -3, 0, 3, 6]) { P.push(x, Math.max(araziH(x, z), araziH(x * .9, z - 1), 0) + .1, z); Q.push(x, z); C.push(1, 1, 1); } if (n) for (let k = 0; k < 4; k++) { const a = (n - 1) * 5 + k, b = n * 5 + k; I.push(a, a + 1, b, b, a + 1, b + 1); } n++; } const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); r.setAttribute('uv', new THREE.Float32BufferAttribute(Q, 2)); r.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); r.setIndex(I); r.computeVertexNormals(); const m = new THREE.Mesh(r, as); m.receiveShadow = true; scene.add(m); }
  denizMat = new THREE.ShaderMaterial({
    transparent: true, uniforms: { z: U.uZ, gun: U.uGunes, uf: U.uSisO, ug: U.uSisG, sis: U.uSis, gc: { value: new THREE.Vector3(1, 1, 1) }, ust: { value: new THREE.Vector3(.2, .4, .8) }, yag: U.uYagmur, isik: { value: 1 }, n1: { value: kaN } },
    vertexShader: 'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
    fragmentShader: `varying vec3 w;uniform float z,yag,isik;uniform vec3 gun,uf,ug,gc,ust;uniform vec4 sis;${GURULTU}
    float dal(vec2 p){float h=0.,a=.5;mat2 r=mat2(.8,.6,-.6,.8);for(int i=0;i<4;i++){h+=a*(1.-abs(sin(p.x+gn(p*.6+z*.25)*2.2+z*.9)));p=r*p*1.9+z*.35;a*=.48;}return h;}
    void main(){vec2 p=w.xz;vec3 V=cameraPosition-w;float e=length(V);V/=e;float k=1./(1.+e*.006);float s=.22;float eps=.12+e*.004;float h0=dal(p*s),hx=dal((p+vec2(eps,0.))*s),hz=dal((p+vec2(0.,eps))*s);vec3 n=normalize(vec3((h0-hx)/eps*.62*k,1.,(h0-hz)/eps*.62*k));n.xz+=(vec2(gn(p*3.1+z*1.6),gn(p*3.3-z*1.4))-.5)*.10*k;n=normalize(n);
     float f=.02+.98*pow(1.-max(dot(n,V),0.),5.);vec3 r=reflect(-V,n);r.y=abs(r.y);float sg=max(dot(r,gun),0.);vec3 sky=mix(mix(uf,ug,pow(sg,5.)*.7),ust,pow(clamp(r.y*1.6,0.,1.),.6));float d=smoothstep(268.,340.,p.y+0.);float sig=1.-smoothstep(275.,330.,p.y+(gn(p*.05)-.5)*18.);vec3 dip=mix(vec3(.008,.05,.075),vec3(.05,.21,.21),sig)*isik*1.5;dip+=vec3(.02,.12,.10)*isik*pow(max(h0-.55,0.),1.5)*k;
     vec3 c=mix(dip,sky,f);c+=gc*(pow(sg,900.)*30.+pow(sg,120.)*.9)*step(0.,gun.y+.02);float kop=smoothstep(.60,.78,gf(p*.35+vec2(z*.08,-z*.05))+smoothstep(292.,284.,p.y+sin(p.x*.11+z*.55)*3.2+sin(p.x*.31)*1.2)*.42)*smoothstep(330.,280.,p.y);c=mix(c,vec3(.85,.9,.92)*isik,kop*.75);
     float od=sis.x*exp(-sis.y*max(cameraPosition.y,0.))*e;float g=min(1.-exp(-od),sis.z);vec3 v=-V;c=mix(c,mix(uf,ug,pow(max(dot(v,gun),0.),5.)*.75),g);gl_FragColor=vec4(c,mix(.72,.985,smoothstep(274.,300.,p.y)));}` });
  const dz = new THREE.Mesh(new THREE.PlaneGeometry(9000, 4400, 1, 1), denizMat); dz.rotation.x = -Math.PI / 2; dz.position.set(0, SU, 2200 + 262); dz.renderOrder = 2; scene.add(dz);
}
/* ---------- ağaçlar ---------- */
export const AGACLAR = []; // {t,x,y,z,s,r}
export const agac = (t, x, z, s = 1, y = null, kati = true) => { AGACLAR.push({ t, x, y: y ?? zeminH(x, z), z, s, r: h2(x, z) * 6.28 }); if (kati && t !== 'cali' && t !== 'cit') katiEkle(x - .28 * s, z - .28 * s, x + .28 * s, z + .28 * s, (y ?? zeminH(x, z)) + 4, (y ?? zeminH(x, z)) - 1); };
const yaprakM = (atlas, renk = 0xffffff, saydam = .42) => { const t = doku(`agac/${atlas}.webp`, { srgb: true, sar: false }); const m = new THREE.MeshStandardMaterial({ map: t, alphaTest: .42, side: THREE.DoubleSide, roughness: .72, vertexColors: true, color: renk, envMapIntensity: .8 }); m.userData.t = t; return ozel(m, 'yaprak', s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', RUZ).replace('#include <color_vertex>', '#include <color_vertex>\n vColor.rgb=vec3(mix(.55,1.12,vColor.r));').replace('#include <common>', '#include <common>\nuniform float uZ,uRuzgar;'); s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal=normalize(vNormal+vec3(0.,.25,0.));').replace('#include <lights_fragment_end>', `#include <lights_fragment_end>\n #if NUM_DIR_LIGHTS>0\n { vec3 ld=directionalLights[0].direction; float gec=pow(max(dot(-geometryViewDir,ld),0.),3.)*.55+max(dot(-geometryNormal,ld),0.)*.55; float gg=1.;\n #if defined(USE_SHADOWMAP)&&NUM_DIR_LIGHT_SHADOWS>0\n gg=.25+.75*kaskad();\n #endif\n reflectedLight.directDiffuse+=directionalLights[0].color*diffuseColor.rgb*vec3(1.05,1.15,.45)*gec*gg*vColor.r/PI*${(saydam * 2.2).toFixed(2)}; }\n #endif`); }); };
const RUZ = `vec3 transformed=vec3(position);
 { vec3 kok=vec3(0.);
 #ifdef USE_INSTANCING
  kok=vec3(instanceMatrix[3][0],instanceMatrix[3][1],instanceMatrix[3][2]);
 #endif
 float g=sin(uZ*1.15+kok.x*.13+kok.z*.09)*.5+sin(uZ*2.7+kok.x*.31)*.25+.35; float kk=color.g; float f=color.b*6.283; transformed.xz+=vec2(.9,.45)*g*uRuzgar*kk*.32; transformed+=vec3(sin(uZ*4.1+f+position.y),sin(uZ*3.3+f*2.)*.7,cos(uZ*3.7+f+position.x))*uRuzgar*kk*.055; }`;
const TUR = { cinar: ['yaprak1', 0xffffff], cinar2: ['yaprak1', 0xe8f0c8], zeytin: ['yaprak2', 0xdfe8dc], cam: ['igne1', 0xffffff], servi: ['igne2', 0xbfd0b0], cali: ['yaprak1', 0xd8e8b8], cit: ['yaprak1', 0xc4dca4] };
const AG = {}; let agOdak = new THREE.Vector3(1e9, 0, 0), agSay = 0;
export async function agacKur() {
  const kb = ['kabuk1', 'kabuk2'].reduce((o, n) => { const d = doku(`agac/${n}_d.webp`, { srgb: true }), nn = doku(`agac/${n}_n.webp`); o[n] = ozel(new THREE.MeshStandardMaterial({ map: d, normalMap: nn, roughness: .95, vertexColors: true }), 'kabuk', s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', RUZ).replace('#include <common>', '#include <common>\nuniform float uZ,uRuzgar;').replace('#include <color_vertex>', '#include <color_vertex>\n vColor.rgb=vec3(vColor.r);'); }); return o; }, {});
  const at = {}; await Promise.all(Object.entries(TUR).map(async ([n, [a, c]]) => {
    const g = await glb(`agac/${n}.glb`); const L = AGACLAR.filter(q => q.t === n); let kab, yap; g.scene.traverse(o => { if (o.isMesh) { o.updateMatrixWorld(true); const q = acGeo(o.geometry, o.matrixWorld); if (o.material.name.startsWith('kabuk')) { kab = q; kab.userData.m = kb[o.material.name]; } else yap = q; } });
    const ym = at[n] = yaprakM(a, c); const dm = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: ym.userData.t, alphaTest: .42, side: THREE.DoubleSide }); const uy = uzakYap(yap); const N = Math.max(L.length, 1); const mk = (geo, mat, gol, dep) => { const m = new THREE.InstancedMesh(geo, mat, N); m.count = 0; m.castShadow = gol; m.receiveShadow = true; m.frustumCulled = false; if (dep) m.customDepthMaterial = dep; scene.add(m); return m; };
    const bb = new THREE.Box3().setFromBufferAttribute(yap.attributes.position), gy = Math.max(bb.max.y * .72, .5), gr = n === 'servi' ? .12 : n.startsWith('ca') && n.length < 5 ? .1 : .16; const ug = silG(gr * 1.3, gy, 5, gr * .5, true); ug.translate(0, gy / 2, 0); const cc = new Float32Array(ug.attributes.position.count * 3); for (let i = 0; i < cc.length; i += 3) { cc[i] = .7; } ug.setAttribute('color', new THREE.BufferAttribute(cc, 3)); const E = AG[n] = { L, ky: mk(kab, kab.userData.m, true), yy: mk(yap, ym, true, dm), yu: mk(uy, ym, true, dm), yz: mk(uzakYap(yap, 9, 2.5), ym, false), ku: mk(ug, kab.userData.m, false), n0: 0, n1: 0 }; for (const m of [E.ky, E.yy]) { m.onBeforeShadow = (r, o, c, sc) => { o._n = o.count; o.count = Math.min(o.count, sc.right < 40 ? E.n0 : sc.right < 150 ? E.n1 : o.count); }; m.onAfterShadow = (r, o) => { o.count = o._n; }; } E.yu.onBeforeShadow = (r, o, c, sc) => { o._n = o.count; if (sc.right < 150) o.count = 0; }; E.yu.onAfterShadow = (r, o) => { o.count = o._n; };
  })); agacGuncelle(true);
}
function uzakYap(g, kt, bu = 1.5) { // uzak LOD: her 3 karttan biri, büyütülmüş, 2 üçgen
  const p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv, c = g.attributes.color, kart = p.count / 9, P = [], N = [], Q = [], R = [], I = []; const kat = kt ? Math.max(1, Math.round(kart / Math.max(12, kart / kt))) : kart > 60 ? 3 : 2; let k = 0; for (let i = 0; i < kart; i += kat) { const b = i * 9, m = [p.getX(b + 4), p.getY(b + 4), p.getZ(b + 4)], s = bu; for (const j of [0, 2, 6, 8]) { P.push(m[0] + (p.getX(b + j) - m[0]) * s, m[1] + (p.getY(b + j) - m[1]) * s, m[2] + (p.getZ(b + j) - m[2]) * s); N.push(n.getX(b + 4), n.getY(b + 4), n.getZ(b + 4)); Q.push(u.getX(b + j), u.getY(b + j)); R.push(c.getX(b + 4), c.getY(b + 4), c.getZ(b + 4)); } I.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); k += 4; } const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); r.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); r.setAttribute('uv', new THREE.Float32BufferAttribute(Q, 2)); r.setAttribute('color', new THREE.Float32BufferAttribute(R, 3)); r.setIndex(I); return r;
}
const _m4 = new THREE.Matrix4(), _qq = new THREE.Quaternion(), _ss = new THREE.Vector3(), _pp = new THREE.Vector3(), YE = new THREE.Vector3(0, 1, 0);
export function agacGuncelle(zorla) {
  const c = camera.position; if (!zorla && c.distanceToSquared(agOdak) < 64) return; agOdak.copy(c); const R = K().agac, G = K().gorus * .8;
  for (const n in AG) { const { L, ky, yy, yu, ku, yz } = AG[n]; let a = 0, b = 0, e = 0, n0 = 0, n1 = 0; for (const q of L) q.d = Math.hypot(q.x - c.x, q.z - c.z); L.sort((p, q) => p.d - q.d); for (const q of L) { const d = q.d; if (d > G) break; if (d < 42) n0++; if (d < 100) n1++; _m4.compose(_pp.set(q.x, q.y, q.z), _qq.setFromAxisAngle(YE, q.r), _ss.set(q.s, q.s * (.92 + (q.r % 1) * .16), q.s)); if (d < R * (n === 'cali' || n === 'cit' ? .7 : 1)) { ky.setMatrixAt(a, _m4); yy.setMatrixAt(a++, _m4); } else if (d < 250) { ku.setMatrixAt(b, _m4); yu.setMatrixAt(b++, _m4); } else yz.setMatrixAt(e++, _m4); } AG[n].n0 = n0; AG[n].n1 = n1; ky.count = yy.count = a; yu.count = ku.count = b; yz.count = e; yz.instanceMatrix.needsUpdate = true; ku.instanceMatrix.needsUpdate = true; ky.instanceMatrix.needsUpdate = yy.instanceMatrix.needsUpdate = yu.instanceMatrix.needsUpdate = true; }
}
/* ---------- çimen ---------- */
let cimen, cOdak = new THREE.Vector3(1e9, 0, 0);
export function cimenKur() {
  const n = K().cim; if (cimen) { scene.remove(cimen); cimen.dispose(); cimen = null; } if (!n) return; const P = [], N = [], Q = [], C = [], I = []; let k = 0; for (let q = 0; q < 2; q++) { const a = q * Math.PI / 2 + .3, x = Math.cos(a) * .45, z = Math.sin(a) * .45; for (const [s, y] of [[-1, 0], [1, 0], [-1, 1], [1, 1]]) { P.push(x * s, y * .62, z * s); N.push(0, 1, 0); Q.push((s + 1) / 2, y); C.push(y, y, y); } I.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); k += 4; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(Q, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); const kd = new THREE.InstancedBufferAttribute(new Float32Array(n * 2), 2); g.setAttribute('kay', kd);
  const m = ozel(new THREE.MeshStandardMaterial({ map: doku('agac/ot.webp', { srgb: true, sar: false }), alphaTest: .35, side: THREE.DoubleSide, roughness: .8, vertexColors: true, color: 0xf0ffc8 }), 'cimen', s => { s.uniforms.oy = CIMEN_IT; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 kay;uniform float uZ,uRuzgar;uniform vec3 oy;').replace('#include <uv_vertex>', '#include <uv_vertex>\n vMapUv=vec2(kay.x+uv.x*.5*.98+.005,kay.y+uv.y*.49*.62+.004);').replace('#include <begin_vertex>', `vec3 transformed=position; vec3 kok=vec3(instanceMatrix[3][0],instanceMatrix[3][1],instanceMatrix[3][2]); float dst=distance(kok.xz,cameraPosition.xz); float kc=1.-smoothstep(${(K().agac * .22).toFixed(1)},${(K().agac * .36).toFixed(1)},dst); transformed*=kc; float rg=sin(uZ*1.7+kok.x*.35+kok.z*.2)*.6+sin(uZ*3.9+kok.x*1.1)*.25; transformed.xz+=vec2(.9,.4)*rg*uRuzgar*position.y*.16*kc; vec2 it=kok.xz-oy.xy; float ig=length(it); transformed.xz+=it/max(ig,.05)*smoothstep(oy.z,0.,ig)*position.y*.55; transformed.y*=1.-smoothstep(oy.z,0.,ig)*.55;`).replace('#include <color_vertex>', 'vColor=vec3(mix(.55,1.25,color.r));'); s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);'); });
  cimen = new THREE.InstancedMesh(g, m, n); cimen.frustumCulled = false; cimen.receiveShadow = true; cimen.castShadow = false; cimen.userData.kd = kd; scene.add(cimen); cOdak.set(1e9, 0, 0);
}
export const CIMEN_IT = { value: new THREE.Vector3(0, 0, .8) };
export function cimenGuncelle(hiz) {
  if (!cimen) return; const c = camera.position; if (Math.hypot(c.x - cOdak.x, c.z - cOdak.z) < (hiz > 14 ? 9 : 3)) return; cOdak.copy(c); const n = cimen.instanceMatrix.count, R = K().agac * .36, a = Math.sqrt(3.1416 * R * R / n), kd = cimen.userData.kd; let k = 0; const i0 = Math.floor((c.x - R) / a), i1 = Math.ceil((c.x + R) / a), j0 = Math.floor((c.z - R) / a), j1 = Math.ceil((c.z + R) / a);
  for (let i = i0; i <= i1 && k < n; i++) for (let j = j0; j <= j1 && k < n; j++) { const h = h2(i * 1.37, j * 2.11), hh = h2(i * 3.7 + 1, j * 1.9), x = (i + h) * a, z = (j + hh) * a; if ((x - c.x) ** 2 + (z - c.z) ** 2 > R * R) continue; const v = gurultu(x * .12, z * .12); if (v < .30 || cimDegil(x, z)) continue; const y = zeminH(x, z), s = (.6 + hh * .7) * (.6 + v * .8) * (sehirde(x, z) ? .42 : 1.05); _m4.compose(_pp.set(x, y - .03, z), _qq.setFromAxisAngle(YE, h * 6.28), _ss.set(1 * (.8 + s * .4), s, 1 * (.8 + s * .4))); cimen.setMatrixAt(k, _m4); const w = h < .34 ? 0 : h < .62 ? 1 : h < .84 ? 2 : 3; kd.setXY(k, (w % 2) * .5, w < 2 ? .5 : 0); k++; }
  cimen.count = k; cimen.instanceMatrix.needsUpdate = true; kd.needsUpdate = true;
}
export const CIMSIZ = []; // çimen çıkmayacak dikdörtgenler [x0,z0,x1,z1]
function cimDegil(x, z) { if (zeminTur(x, z) !== 'cim') return true; for (const q of CIMSIZ) if (x > q[0] && x < q[2] && z > q[1] && z < q[3]) return true; return false; }
