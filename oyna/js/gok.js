/* Gökyüzü: gerçek gökyüzü fotoğrafları arasında geçiş, güneş, ay, hava durumu, kademeli gölge */
import { THREE, scene, camera, renderer, U, K, AYAR, clamp, lerp, yumusa, damp, doku, json, DURUM, GURULTU } from './cekirdek.js?a4d2e5a'; import { kucukGolge } from './derle.js?a4d2e5a';
const V = THREE.Vector3, C3 = (r, g, b) => new V(r, g, b);
/* saat, gök, gök parlaklığı, güneş şiddeti, güneş rengi, pozlama, güneş yüksekliği(°) */
const A = [
  [0, 'gece', .030, .22, [.55, .68, 1], 4.2], [5.1, 'gece', .030, .22, [.55, .68, 1], 4.2], [6.1, 'safak', .16, .25, [1, .62, .42], 2.3], [7.2, 'gundogumu', .55, 5.2, [1, .62, .33], 1.15],
  [10, 'kusluk', 1.15, 12.5, [1, .93, .82], .62], [13, 'ogle', 1.35, 14, [1, .96, .89], .57], [15, 'ikindi', 1.2, 12.5, [1, .93, .80], .60], [18, 'aksamustu', .72, 8, [1, .74, .46], .86],
  [19.25, 'gunbatimi', .36, 2.6, [1, .48, .22], 1.5], [20.1, 'alaca', .11, .22, [.8, .6, .9], 2.7], [21.3, 'gece', .030, .22, [.55, .68, 1], 4.2], [24, 'gece', .030, .22, [.55, .68, 1], 4.2]];
const YUKS = [[0, -30], [5.9, -4], [6.5, 1.5], [7.2, 7.1], [10, 38], [13, 47.9], [15, 43], [18, 12.8], [19.25, 2.7], [19.8, -3], [24, -30]];
let META = null; const T = {};
const gokD = { value: null };
export const gokMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, depthTest: true, fog: false,
  uniforms: { a: { value: null }, b: { value: null }, k: { value: null }, mx: { value: C3(1, 1, 1) }, kazanc: { value: C3(1, 1, 1) }, t: { value: 0 }, kap: { value: 0 }, az: { value: 0 }, azN: { value: 1.2 }, na: { value: 0 }, nb: { value: 0 }, sun: U.uGunes, sunC: { value: C3(1, 1, 1) }, disk: { value: 1 }, ay: { value: 0 }, yer: { value: C3(.1, .1, .1) }, ufuk: U.uSisO, ufukG: U.uSisG, env: { value: 0 }, z: U.uZ, sis: { value: .5 } },
  vertexShader: 'varying vec3 d;void main(){d=(modelMatrix*vec4(position,0.)).xyz;vec4 p=projectionMatrix*viewMatrix*vec4(d+cameraPosition,1.);gl_Position=p.xyww;gl_Position.z=p.w*.999999;}',
  fragmentShader: `varying vec3 d;uniform sampler2D a,b,k;uniform vec3 mx,kazanc,sun,sunC,yer,ufuk,ufukG;uniform float t,kap,az,azN,na,nb,disk,ay,env,z,sis;${GURULTU}
  vec3 al(sampler2D s,vec3 v,float m,float g,float night){float el=degrees(asin(clamp(v.y,-1.,1.)));float A=atan(v.z,v.x)-mix(az,azN,night);float u=fract(.5+A/6.2831853);vec2 uv=vec2(u,clamp((el+4.13)/94.13,.002,.998));vec2 q=vec2(A,el);vec3 c=textureGrad(s,uv,vec2(dFdx(el)*.0004+1e-5,0.),vec2(0.,abs(dFdy(el))*.0106+1e-5)).rgb;return pow(c,vec3(2.2))*m*g;}
  void main(){vec3 v=normalize(d);vec3 c=mix(al(a,v,mx.x,kazanc.x,na),al(b,v,mx.y,kazanc.y,nb),t);
   if(kap>.001){vec3 q=al(k,v,mx.z,kazanc.z,1.);c=mix(c,q,kap);}
   c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.80)*vec3(1.05,1.04,1.);float s=max(dot(v,sun),0.);c+=sunC*disk*(1.-kap)*(smoothstep(.99990,.99996,s)*26.+pow(s,1800.)*1.1+pow(s,220.)*.10);
   if(ay>.01){vec3 md=normalize(vec3(-.42,.62,.55));float m=dot(v,md);float r=acos(clamp(m,-1.,1.))/.0125;if(r<1.){vec3 X=normalize(cross(md,vec3(0,1,0)));vec3 Y=cross(X,md);vec2 p=vec2(dot(v,X),dot(v,Y))*190.;float kr=.62+.38*smoothstep(.2,.7,gf(p*1.6+3.));float sh=sqrt(1.-r*r);c=mix(c,vec3(.95,.97,1.)*kr*(.35+.65*sh)*.55*ay*(1.-kap),smoothstep(1.,.93,r));}c+=vec3(.5,.62,.9)*pow(max(m,0.),900.)*.035*ay*(1.-kap);}
   float al_=v.y;if(env>.5){c=mix(yer,c,smoothstep(-.02,.02,al_));c=min(c,vec3(9.));}else{vec3 h=mix(ufuk,ufukG,pow(s,5.)*.75);c=mix(c,h,(1.-smoothstep(-.005,.09,al_))*sis);}
   c+=(gh(gl_FragCoord.xy)-.5)*.004*c;gl_FragColor=vec4(c,1.);}` });
const gokK = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), gokMat); gokK.frustumCulled = false; gokK.renderOrder = 1000; scene.add(gokK);
/* yansıma küpü */
const pm = new THREE.PMREMGenerator(renderer), envS = new THREE.Scene(), envM = gokMat.clone(); envM.uniforms.env.value = 1; envM.vertexShader = 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}'; envS.add(new THREE.Mesh(new THREE.SphereGeometry(50, 32, 24), envM)); let envRT = null, envSon = -99, envAn = '';
/* güneş: üç kademeli gölge */
export const gunes = [0, 1, 2].map(i => { const l = new THREE.DirectionalLight(0xffffff, i ? 0 : 1); l.castShadow = true; l.shadow.autoUpdate = false; l.shadow.camera.near = 1; l.shadow.camera.far = 900; scene.add(l, l.target); return l; });
const YAR = [20, 78, 330];
export function golgeAyar() {
  const k = K(); gunes.forEach((l, i) => { const on = i < k.kaskad; l.castShadow = on; const s = i === 2 ? Math.min(k.golge * 1.5, 4096) : k.golge; if (l.shadow.mapSize.x !== s) { l.shadow.mapSize.set(s, s); if (l.shadow.map) { l.shadow.map.dispose(); l.shadow.map = null; } } const r = i === 2 ? k.uzakGolge : YAR[i]; const c = l.shadow.camera; c.left = c.bottom = -r; c.right = c.top = r; c.updateProjectionMatrix(); l.shadow.bias = [-.00006, -.00012, -.0006][i]; l.shadow.normalBias = [.025, .09, .45][i]; l.shadow.needsUpdate = true; l.userData.r = r; });
}
let gs = 0; const _m = new THREE.Matrix4(), _p = new V(), _q = new V();
const isikYon = new V(0, 1, 0);
function golgeGuncelle(o) { if (ISIK.dur) return; if (ISIK.durdu) { ISIK.durdu = false; gs = 0; gunes.forEach(l => { l.userData.c = null; }); } gs++; if (gunes[2].userData.kk) { gunes[2].userData.kk = 0; kucukGolge(true); } const L = isikYon; _m.lookAt(_q.set(0, 0, 0), _p.copy(L).negate(), new V(0, 1, 0)); const inv = _m.clone().invert(); /* her karede yalnız bir kademe yenilenir: yük karelere eşit dağılır. Uzak kademe ancak oyuncu yer değiştirince ya da güneş oynayınca. */ const u2 = gunes[2], uz = u2.castShadow && uzakCok(u2, o, u2.userData.r, L), ilk = !u2.userData.c && u2.castShadow || !gunes[0].userData.c, sec = uz && gs % 3 === 2 ? 2 : gunes[1].castShadow && gs % 3 === 1 ? 1 : 0; gunes.forEach((l, i) => { if (!l.castShadow) return; const r = l.userData.r; if (!ilk && i !== sec) return; if (i === 2) { l.userData.kk = 1; l.userData.y = L.clone(); if (!ilk) kucukGolge(false); } const tx = 2 * r / l.shadow.mapSize.x; _p.copy(o).applyMatrix4(inv); _p.x = Math.round(_p.x / tx) * tx; _p.y = Math.round(_p.y / tx) * tx; _p.applyMatrix4(_m); l.target.position.copy(_p); l.position.copy(_p).addScaledVector(L, 450); l.target.updateMatrixWorld(); l.updateMatrixWorld(); l.shadow.needsUpdate = true; l.userData.c = o.clone(); }); }
const uzakCok = (l, o, r, L) => !l.userData.c || l.userData.c.distanceTo(o) > r * .16 || !l.userData.y || l.userData.y.dot(L) < .99996;

/* hava */
export const HAVA = { durum: 'acik', hedef: 0, yagis: 0, islak: 0, sonraki: 260, kap: 0 };
export function havaSec(d) { HAVA.durum = d; HAVA.hedef = d === 'yagmur' ? 1 : 0; HAVA.sonraki = d === 'yagmur' ? 150 + Math.random() * 120 : 320 + Math.random() * 400; }
function hava(dt) { HAVA.sonraki -= dt; if (HAVA.sonraki < 0) havaSec(HAVA.durum === 'yagmur' ? 'acik' : Math.random() < .5 ? 'yagmur' : 'acik'); HAVA.kap = damp(HAVA.kap, HAVA.hedef, .06, dt); HAVA.yagis = damp(HAVA.yagis, HAVA.hedef * yumusa(.55, .9, HAVA.kap), .4, dt); HAVA.islak = damp(HAVA.islak, HAVA.yagis > .15 ? 1 : 0, HAVA.yagis > .15 ? .07 : .012, dt); U.uYagmur.value = HAVA.yagis; U.uIslak.value = HAVA.islak < .01 ? 0 : HAVA.islak; }

export async function gokYukle() { META = await json('gok/gok.json'); yukle('kapali'); gokMat.uniforms.k.value = envM.uniforms.k.value = T.kapali; }
const kucuk = () => K().doku < 2048 || AYAR.dis !== 'tam';
function yukle(ad) { if (!T[ad]) { const t = doku(`gok/${ad}${kucuk() ? '_k' : ''}.webp`, { srgb: false }); t.wrapT = THREE.ClampToEdgeWrapping; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; T[ad] = t; } return T[ad]; }
const ara = (L, s) => { let i = 0; while (i < L.length - 2 && L[i + 1][0] <= s) i++; return [L[i], L[i + 1], clamp((s - L[i][0]) / (L[i + 1][0] - L[i][0]), 0, 1), i]; };
export const ISIK = { dur: false, durdu: false, poz: .3, gece: 0, gunes: 14, gok: 1 };
const _o = new V(), sO = new V(), sG = new V(), gunC = new V();
export function gokGuncelle(dt, odak, zorla = false) {
  const s = DURUM.saat = (DURUM.saat + dt / 60) % 24; if (!META) return; hava(dt); const [a, b, t0, i] = ara(A, s), t = yumusa(0, 1, t0), kap = HAVA.kap;
  const y = ara(YUKS, s), el = THREE.MathUtils.degToRad(lerp(y[0][1], y[1][1], y[2])), az = clamp((s - 6.4) / 13, -.1, 1.1) * Math.PI; const gx = Math.cos(az) * Math.cos(el), gy = Math.sin(el), gz = Math.sin(az) * Math.cos(el); U.uGunes.value.set(gx, gy, gz);
  const gece = ISIK.gece = clamp(1 - yumusa(5.7, 6.7, s) + yumusa(19.2, 20.2, s), 0, 1); const u = gokMat.uniforms;
  u.a.value = yukle(a[1]); u.b.value = yukle(b[1]); yukle(A[Math.min(i + 2, A.length - 1)][1]); const ma = META[a[1]], mb = META[b[1]], mk = META.kapali, gA = a[2], gB = b[2], gK = lerp(gA, gB, t) * .62;
  u.mx.value.set(ma.max, mb.max, mk.max); u.kazanc.value.set(gA, gB, gK); u.t.value = t; u.kap.value = kap; u.az.value = az; const nn = n => n === 'gece' ? 1 : 0; u.na.value = nn(a[1]); u.nb.value = nn(b[1]);
  const gi = lerp(a[3], b[3], t) * (1 - kap * .93), kesik = yumusa(-2, 2, THREE.MathUtils.radToDeg(el)); gunC.set(lerp(a[4][0], b[4][0], t), lerp(a[4][1], b[4][1], t), lerp(a[4][2], b[4][2], t)); u.sunC.value.copy(gunC).multiplyScalar(Math.max(gi, .4) * .55); u.disk.value = gy > -.06 && gece < .98 ? 1 : 0; u.ay.value = gece;
  if (gece > .5) isikYon.set(-.42, .62, .55).normalize(); else { isikYon.set(gx, Math.max(gy, .055), gz).normalize(); }
  gunes[0].color.setRGB(gunC.x, gunC.y, gunC.z); gunes[0].intensity = gece > .5 ? .16 * yumusa(.5, 1, gece) * (1 - kap) : gi * kesik; gunes[1].color.copy(gunes[0].color); ISIK.gunes = gunes[0].intensity;
  const mix = (n, k, g) => _o.set(...META[n][k]).multiplyScalar(g).clone(); sO.copy(mix(a[1], 'ho', gA)).lerp(mix(b[1], 'ho', gB), t).lerp(mix('kapali', 'hor', gK), kap); sG.copy(mix(a[1], 'hs', gA)).lerp(mix(b[1], 'hs', gB), t).lerp(mix('kapali', 'hor', gK), kap); const de = v => { const l = v.x * .3 + v.y * .59 + v.z * .11; v.lerp(_o.set(l, l, l), .18); const m = lerp(gA, gB, t) * 1.35; if (l > m) v.multiplyScalar(m / l); return v; }; U.uSisO.value.copy(de(sO)); U.uSisG.value.copy(de(sG));
  const sabah = yumusa(5, 7, s) * (1 - yumusa(8.5, 11, s)); U.uSis.value.x = lerp(.00055, .0011, sabah) + kap * .0012; U.uSis.value.y = lerp(.010, .020, sabah);
  const lam = yumusa(.25, .7, gece + kap * .28); U.uLamba.value = lam * 1.15; U.uPencere.value = yumusa(.2, .8, gece + kap * .2); U.uBulut.value = (1 - kap) * (1 - gece) * .42 * yumusa(0, .3, gy);
  const poz = lerp(a[5], b[5], t) * lerp(1, 1.55, kap * (1 - gece)); ISIK.poz = poz; ISIK.gok = lerp(gA, gB, t);
  const yr = Math.max(gy, 0) * ISIK.gunes / Math.PI * .20 + ISIK.gok * .22; envM.uniforms.yer.value.set(yr * 1.02, yr, yr * .92);
  golgeGuncelle(odak); const an = a[1] + b[1]; if (zorla || DURUM.t - envSon > 14 || (an !== envAn && DURUM.t - envSon > 1)) { const h = u.a.value.image && u.b.value.image && T.kapali.image; if (h) { envSon = DURUM.t; envAn = an; for (const k in u) if (k !== 'env' && k !== 'yer' && k !== 'disk' && envM.uniforms[k]) envM.uniforms[k].value = u[k].value; envM.uniforms.disk.value = 0; const n = pm.fromScene(envS, 0, .1, 200); scene.environment = n.texture; if (envRT) envRT.dispose(); envRT = n; } }
}
/* bir resimden (eşdikdörtgen, hol panoraması) yansıma haritası üret */
export function panoEnv(tex) { tex.mapping = THREE.EquirectangularReflectionMapping; return pm.fromEquirectangular(tex).texture; }

/* yağmur damlaları */
const YN = 2600; let yagmur; (function () { const g = new THREE.BufferGeometry(), p = new Float32Array(YN * 6), e = new Float32Array(YN * 2); for (let i = 0; i < YN; i++) { const x = Math.random() * 44 - 22, y = Math.random() * 24, z = Math.random() * 44 - 22; p.set([x, y, z, x, y, z], i * 6); e.set([0, 1], i * 2); } g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('e', new THREE.BufferAttribute(e, 1)); yagmur = new THREE.LineSegments(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { z: U.uZ, y: U.uYagmur, r: U.uSisO, hol: U.uHol, ha: U.uHolA, hb: U.uHolB }, vertexShader: 'attribute float e;varying float a;uniform float z,y,hol;uniform vec3 ha,hb;void main(){vec3 p=position;p.y=mod(p.y-z*21.,24.);vec3 c=cameraPosition;p.x+=c.x-mod(c.x,44.)+ (p.x+22.<mod(c.x,44.)-22.+22.?0.:0.);vec3 w=vec3(mod(position.x-c.x+22.,44.)-22.+c.x,p.y+c.y-9.,mod(position.z-c.z+22.,44.)-22.+c.z);w.y+=e*.55;w.x+=e*.05;a=y*(1.-e*.8);if(hol>.5&&all(greaterThan(w,ha-vec3(.5)))&&all(lessThan(w,hb+vec3(.5,3.,.5))))a=0.;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}', fragmentShader: 'varying float a;uniform vec3 r;void main(){if(a<.01)discard;gl_FragColor=vec4(r*1.25+.02,a*.34);}' })); yagmur.frustumCulled = false; yagmur.renderOrder = 6; scene.add(yagmur); })();
export const yagmurCiz = () => { yagmur.visible = U.uYagmur.value > .03; };
