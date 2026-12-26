/* VARDİYA – çekirdek: çizici, ortak gölgelendirici eklentileri, malzemeler, yardımcılar */
import * as THREE from '../lib/three.module.min.js?c2da1db';
import { GLTFLoader } from '../lib/GLTFLoader.js?c2da1db';
import { BOYUT, SURUM } from './paketler.js?c2da1db';
export { THREE };

/* ---------- küçük yardımcılar ---------- */
export const $ = s => document.querySelector(s);
export const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, t) => a + (b - a) * t;
export const yumusa = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const aciFark = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
export const uzak = (ax, az, bx, bz) => Math.hypot(ax - bx, az - bz);
export const damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
export function rasgele(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const kayit = {
  al(k, v = null) { try { const x = localStorage.getItem('vardiya_' + k); return x === null ? v : JSON.parse(x); } catch (e) { return v; } },
  yaz(k, v) { try { localStorage.setItem('vardiya_' + k, JSON.stringify(v)); } catch (e) { /* depolama kapalı olabilir */ } }
};

/* ---------- kalite ---------- */
export const KALITE = {
  dusuk: { ad: 'Düşük', dpr: .8, golge: 1024, kaskad: 2, uzakGolge: 90, msaa: 0, ao: false, bloom: false, doku: 512, cim: 0, agac: 45, yaya: 8, trafik: 10, gorus: 700 },
  orta: { ad: 'Orta', dpr: 1, golge: 1536, kaskad: 3, uzakGolge: 220, msaa: 2, ao: false, bloom: true, doku: 1024, cim: 5000, agac: 70, yaya: 14, trafik: 16, gorus: 1100 },
  yuksek: { ad: 'Yüksek', dpr: 1, golge: 2048, kaskad: 3, uzakGolge: 320, msaa: 4, ao: true, bloom: true, doku: 2048, cim: 14000, agac: 110, yaya: 20, trafik: 22, gorus: 1700 },
  ultra: { ad: 'Ultra', dpr: 1.6, golge: 3072, kaskad: 3, uzakGolge: 420, msaa: 4, ao: true, bloom: true, doku: 2048, cim: 26000, agac: 170, yaya: 26, trafik: 28, gorus: 2200 }
};
export const AYAR = Object.assign({ kalite: null, ses: .8, muzik: .5, fare: 1, konusma: true, fps: false, titreme: true }, kayit.al('ayar', {}));
const q0 = new URLSearchParams(location.search).get('k');
if (q0 && KALITE[q0]) { AYAR.kalite = q0; AYAR.kaliteEl = 1; }
/* kaliteyi oyuncu kendi seçmediyse her açılışta o anki ekran kartına göre belirlenir */
if (!AYAR.kalite || !AYAR.kaliteEl) {
  const mobil = /Android|iPhone|iPad|Mobi/i.test(navigator.userAgent); let gpu = '';
  try { const g = document.createElement('canvas').getContext('webgl'); const e = g.getExtension('WEBGL_debug_renderer_info'); gpu = e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : ''; } catch (e) { }
  AYAR.kalite = mobil ? 'dusuk' : /RTX|Radeon RX|Apple M|Arc/i.test(gpu) ? 'yuksek' : /GTX|Radeon|Iris/i.test(gpu) ? 'orta' : 'dusuk';
}
/* KIS: kasan bilgisayarda çalışırken hafifletme kademesi (sayfa yenilenmeden). 0 tam, 1 ortam gölgesi yok, 2 kenar yumuşatma + gölge küçülür, 3 en hafif */
/* Oyunun kalbi fabrikanın içi: dışarısı (bitki, trafik, uzak gölge, gökyüzü dokusu) varsayılan olarak sade; oyuncu isterse Ayarlar'dan tam yapar */
const SADE = { cim: 0, agac: 38, yaya: 4, trafik: 6, gorus: 620, kaskad: 2, uzakGolge: 90 };
export const KIS = { n: 0 }; let _k = null, _kn = -1; export const K = () => { if (_kn === KIS.n && _k) return _k; _kn = KIS.n; let q = KALITE[AYAR.kalite]; const n = KIS.n; if (AYAR.dis !== 'tam') { q = { ...q }; for (const a in SADE) q[a] = Math.min(q[a], SADE[a]); } return _k = !n ? q : { ...q, ao: false, msaa: n > 1 ? 0 : Math.min(q.msaa, 2), golge: n > 1 ? Math.min(q.golge, 1024) : q.golge, bloom: n > 2 ? false : q.bloom, dpr: n > 2 ? Math.min(q.dpr, .85) : q.dpr }; };

/* ---------- çizici ---------- */
export const canvas = $('#c');
export const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false });
/* ekran kartının adı: laptoplarda tarayıcı çoğu zaman işlemcinin içindeki karta düşer */
export const KART = (() => { let ad = ''; try { const g = renderer.getContext(), e = g.getExtension('WEBGL_debug_renderer_info'); ad = String(e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : g.getParameter(g.RENDERER)); } catch (e) { /* gizli */ } const m = /ANGLE \([^,]*,\s*([^,(]*(?:\([^)]*\))?[^,(]*)/.exec(ad); const kisa = (m ? m[1] : ad).replace(/\(TM\)|\(R\)|Direct3D.*|\(0x.*/gi, '').trim(); return { ad: kisa || 'bilinmiyor', dahili: /intel|iris|uhd graphics|hd graphics|basic render|swiftshader|llvmpipe|radeon\(tm\) graphics|vega \d+ graphics/i.test(ad) && !/arc/i.test(ad), nvidia: /nvidia|geforce|rtx|gtx/i.test(ad) }; })();
renderer.toneMapping = THREE.NoToneMapping; renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.info.autoReset = false;
export const scene = new THREE.Scene();
export const camera = new THREE.PerspectiveCamera(58, 1, .12, 6000);
scene.fog = new THREE.Fog(0xffffff, 1, 2); // yalnızca USE_FOG açılsın diye; gerçek sis aşağıda

/* ---------- ortak uniformlar: bütün malzemeler aynı nesneleri paylaşır ---------- */
const v3 = (x = 0, y = 0, z = 0) => ({ value: new THREE.Vector3(x, y, z) }), fl = (x = 0) => ({ value: x });
const bos3 = new THREE.Data3DTexture(new Uint8Array([90, 90, 90, 255]), 1, 1, 1); bos3.needsUpdate = true;
const bos2 = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); bos2.needsUpdate = true;
export const U = {
  uZ: fl(), uGunes: v3(0, 1, 0), uSis: { value: new THREE.Vector4(.0006, .012, .96, 0) }, uSisO: v3(.6, .7, .8), uSisG: v3(1, .8, .6),
  uIslak: fl(0), uYagmur: fl(0), uLamba: fl(0), uLambaR: v3(1, .74, .46), uBulut: fl(.35), uRuzgar: fl(.6),
  uHol: fl(0), uHolA: v3(), uHolB: v3(), uHolC: v3(), uKapi: fl(1), uOrtam: v3(.15,.155,.165), uProb: { value: bos3 }, uProbN: v3(1, 1, 1), uProbS: fl(1), uUst: { value: bos2 }, uUstM: { value: new THREE.Matrix4() }, uUstA: fl(0),
  uPencere: fl(0), uKaskad: { value: new THREE.Vector3(1, 1, 1) }
};
/* gürültü dokusu: R değer gürültüsü (64 göz), G dört katlı gürültü (32 göz). Piksel başına yüzlerce işlem yerine tek okuma. */
U.uGur = { value: (() => { const N = 512, D = new Uint8Array(N * N * 4), ta = n => { const T = new Float32Array(n * n); let s = 9871 + n; for (let i = 0; i < T.length; i++) { s = (s * 1103515245 + 12345) & 0x7fffffff; T[i] = (s >> 8 & 0xffff) / 65535; } return T; }, kat = n => { const T = ta(n), R = new Float32Array(N * N); for (let y = 0; y < N; y++) { const v = y * n / N, j = v | 0, b = v - j, fb = b * b * (3 - 2 * b), j0 = j % n * n, j1 = (j + 1) % n * n; for (let x = 0; x < N; x++) { const u = x * n / N, i = u | 0, a = u - i, fa = a * a * (3 - 2 * a), i0 = i % n, i1 = (i + 1) % n, p = T[j0 + i0] + (T[j0 + i1] - T[j0 + i0]) * fa, q = T[j1 + i0] + (T[j1 + i1] - T[j1 + i0]) * fa; R[y * N + x] = p + (q - p) * fb; } } return R; }; const A = kat(64), B = kat(32), E = kat(128), F = kat(256); for (let i = 0; i < N * N; i++) { D[i * 4] = A[i] * 255; D[i * 4 + 1] = (B[i] * .5 + A[(i + 9173) % (N * N)] * .27 + E[i] * .15 + F[i] * .08) * 255; D[i * 4 + 3] = 255; } const t = new THREE.DataTexture(D, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })() };
const EKLE = s => { for (const k in U) s.uniforms[k] = U[k]; };
THREE.Material.prototype.onBeforeCompile = function (s) { if (!this.isShaderMaterial) EKLE(s); };
THREE.Material.prototype.customProgramCacheKey = function () { return 'v1'; };
/* özel malzeme: ortak eklenti + kendi değişikliği */
export function ozel(mat, ad, fn) { mat.onBeforeCompile = s => { EKLE(s); fn(s); }; mat.customProgramCacheKey = () => ad; return mat; }

/* ---------- gölgelendirici parçalarını değiştir ---------- */
const C = THREE.ShaderChunk;
C.fog_pars_vertex = `varying vec3 vDW;`;
C.fog_vertex = `{ vec4 dw = vec4( transformed, 1.0 );
 #ifdef USE_BATCHING
  dw = batchingMatrix * dw;
 #endif
 #ifdef USE_INSTANCING
  dw = instanceMatrix * dw;
 #endif
 vDW = ( modelMatrix * dw ).xyz; }`;
export const GURULTU = `
float gh(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x); }
float gn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(gh(i),gh(i+vec2(1,0)),f.x),mix(gh(i+vec2(0,1)),gh(i+vec2(1,1)),f.x),f.y); }
float gf(vec2 p){ return gn(p)*.5+gn(p*2.03+7.1)*.27+gn(p*4.1+3.7)*.15+gn(p*8.3+1.3)*.08; }`;
const GURULTU_D = GURULTU.slice(0, GURULTU.indexOf('float gn(')) + `uniform sampler2D uGur;
float gn(vec2 p){ return textureLod(uGur,p*.015625,0.).r; }
float gf(vec2 p){ return textureLod(uGur,p*.03125,0.).g; }`;
C.fog_pars_fragment = `
varying vec3 vDW;
uniform float uZ,uIslak,uYagmur,uLamba,uBulut,uHol,uProbS,uUstA; uniform vec3 uGunes,uSisO,uSisG,uLambaR,uHolA,uHolB,uHolC,uProbN,uOrtam; uniform float uKapi; uniform vec4 uSis;
uniform highp sampler3D uProb; uniform sampler2D uUst; uniform mat4 uUstM;
${GURULTU_D}
bool holde(vec3 p){
#ifdef DIS
 return false;
#endif
 return uHol>.5 && all(greaterThan(p,uHolA)) && all(lessThan(p,uHolB)); }
vec3 sisle(vec3 c){
 vec3 d=vDW-cameraPosition; float L=length(d); vec3 v=d/max(L,1e-4); float k=uSis.y;
 float t=k*d.y; float od=uSis.x*exp(-k*max(cameraPosition.y,0.))*(abs(t)>1e-3?(1.-exp(-t))/t:1.)*L;
 float f=min(1.-exp(-od),uSis.z); float s=max(dot(v,uGunes),0.);
 return mix(c,mix(uSisO,uSisG,pow(s,5.)*.75+pow(s,60.)*.25),f);
}`;
C.fog_fragment = `if(!(uHol>.5 && uKapi<.01)) gl_FragColor.rgb = sisle( gl_FragColor.rgb );`;
/* hol içinde kutu izdüşümlü yansıma: tavan lambaları zeminde doğru yerde görünür */
C.fog_pars_fragment += '\n#ifdef STANDARD\n' + C.envmap_physical_pars_fragment.replace('vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );', `if(holde(vDW)){ vec3 ka=(uHolB-vDW)/reflectVec, kb=(uHolA-vDW)/reflectVec; vec3 km=max(ka,kb); float kt=min(min(km.x,km.y),km.z); reflectVec=normalize(vDW+reflectVec*kt-uHolC); }
 vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );`) + '\n#endif'; C.envmap_physical_pars_fragment = '';
/* köşe rengindeki alfa = pişmiş ortam gölgesi */
C.aomap_fragment += `
#if defined( VAO ) && defined( USE_COLOR_ALPHA )
 { float ao_=vColor.a; reflectedLight.indirectDiffuse*=ao_; reflectedLight.indirectSpecular*=computeSpecularOcclusion(saturate(dot(geometryNormal,geometryViewDir)),ao_,material.roughness); }
#endif`;

/* ışık: kademeli gölge + bulut gölgesi + sokak lambaları + hol içi pişmiş ışık */
C.shadowmap_pars_fragment += `
#define TAP ${ { dusuk: 5, orta: 8, yuksek: 12, ultra: 18 }[AYAR.kalite] }
${ AYAR.kalite === 'yuksek' || AYAR.kalite === 'ultra' ? '#define PCSS 1400.' : '' }
#ifdef USE_SHADOWMAP
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
#if NUM_SPOT_LIGHT_SHADOWS > 0
/* tezgâh lambasının gölgesi: değdiği yerde keskin, uzaklaştıkça yumuşak. uz: lambanın menzili (gölge kamerası .05 m'den başlar) */
float lambaGolge(sampler2D h, vec2 sz, float guc, float uz, vec4 kc){
 if(guc<.01||kc.w<=0.) return 1.; vec3 c=kc.xyz/kc.w; if(min(c.x,c.y)<.003||max(c.x,c.y)>.997||c.z>=1.) return 1.;
 #define LZ(d) (.05*uz/(uz-(d)*(uz-.05)))
 float zr=LZ(c.z); float a=ign(gl_FragCoord.xy)*6.2831853; mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a)); float r=.0011, e=zr*.0016+.0006, z=zr-e;
 #if TAP > 7
 float bs=0.,bn=0.; for(int i=0;i<7;i++){ float g=sqrt((float(i)+.5)/7.),w=float(i)*2.39996; float d=LZ(unpackRGBAToDepth(textureLod(h,c.xy+R*vec2(cos(w),sin(w))*g*.012,0.))); if(d<z){ bs+=d; bn+=1.; } }
 if(bn<.5) return 1.; bs/=bn; r=clamp(.040*(zr-bs)/(bs*zr*1.37),.0007,.014);
 #endif
 float s=0.; for(int i=0;i<TAP;i++){ float g=sqrt((float(i)+.5)/float(TAP)),w=float(i)*2.39996; s+=step(z,LZ(unpackRGBAToDepth(textureLod(h,c.xy+R*vec2(cos(w),sin(w))*g*r,0.)))); }
 return mix(1.,s/float(TAP),guc);
}
#endif
#if NUM_DIR_LIGHT_SHADOWS > 0
float yumGolge(sampler2D h, vec2 sz, vec3 c, float bias, float genis){
 float z=c.z+bias; vec2 tx=1./sz; float a=ign(gl_FragCoord.xy)*6.2831853; mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a));
 float r=genis;
 #ifdef PCSS
 float bs=0.,bn=0.; for(int i=0;i<6;i++){ float g=(float(i)+.5)/6.; float w=float(i)*2.39996; vec2 o=R*vec2(cos(w),sin(w))*sqrt(g)*genis*2.6*tx; float d=unpackRGBAToDepth(textureLod(h,c.xy+o,0.)); if(d<z){ bs+=d; bn+=1.; } }
 if(bn<.5) return 1.; r=clamp((z-bs/bn)*PCSS,.75,genis*2.6);
 #endif
 float s=0.; for(int i=0;i<4;i++){ float w=float(i)*1.5708+.6; s+=step(z,unpackRGBAToDepth(textureLod(h,c.xy+R*vec2(cos(w),sin(w))*r*tx,0.))); } if(s<.5||s>3.5) return s*.25;
 s=0.; for(int i=0;i<TAP;i++){ float g=(float(i)+.5)/float(TAP); float w=float(i)*2.39996; vec2 o=R*vec2(cos(w),sin(w))*sqrt(g)*r*tx; s+=step(z,unpackRGBAToDepth(textureLod(h,c.xy+o,0.))); }
 return s/float(TAP);
}
float kaskad(){
 if(!receiveShadow) return 1.;
 vec3 c=vDirectionalShadowCoord[0].xyz; vec2 e=abs(c.xy-.5); float m=max(e.x,e.y); float s1=1.; float g;
 if(m<.485){ g=yumGolge(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,c,directionalLightShadows[0].shadowBias,1.6); if(m<.42) return g; }
 #if NUM_DIR_LIGHT_SHADOWS > 1
 c=vDirectionalShadowCoord[1].xyz; e=abs(c.xy-.5); float m1=max(e.x,e.y);
 if(m1<.49 && c.z<1.){ s1=yumGolge(directionalShadowMap[1],directionalLightShadows[1].shadowMapSize,c,directionalLightShadows[1].shadowBias,1.3); if(m<.485) return mix(g,s1,(m-.42)/.065); if(m1<.44) return s1; }
 #endif
 #if NUM_DIR_LIGHT_SHADOWS > 2
 float s2=1.; c=vDirectionalShadowCoord[2].xyz; e=abs(c.xy-.5); if(max(e.x,e.y)<.495 && c.z<1.) s2=yumGolge(directionalShadowMap[2],directionalLightShadows[2].shadowMapSize,c,directionalLightShadows[2].shadowBias,1.);
 #if NUM_DIR_LIGHT_SHADOWS > 1
 if(m1<.49) return mix(s1,s2,(m1-.44)/.05);
 #endif
 return s2;
 #endif
 return s1;
}
#endif
#endif
`;
C.lights_fragment_begin = C.lights_fragment_begin.replace(/#if \( NUM_DIR_LIGHTS > 0 \) && defined\( RE_Direct \)[\s\S]*?#pragma unroll_loop_end\s*#endif/, `
bool icerde = holde(vDW);
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
 { DirectionalLight dl0 = directionalLights[ 0 ]; getDirectionalLightInfo( dl0, directLight );
  float gol = 1.;
  #if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
   gol = kaskad();
  #endif
  if(uBulut>.01 && !icerde){ vec2 bp=(vDW.xz-uGunes.xz/max(uGunes.y,.12)*(vDW.y-0.))*.0042+vec2(uZ*.006,uZ*.0025); gol*=mix(1.,smoothstep(.62,.40,gf(bp)),uBulut); }
  if(icerde) gol*=uKapi;
  directLight.color *= gol;
  RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight ); }
#endif
#ifdef RE_Direct
 if(uLamba>.01 && !icerde && vDW.y<16. && abs(vDW.x)<275. && vDW.z<275. && vDW.z>-275.){ // sokak lambaları: konumları düzenli olduğu için hesapla bulunur
  for(int e=0;e<2;e++){ float a=e==0?vDW.x:vDW.z, b=e==0?vDW.z:vDW.x; float yol=clamp(floor((a+260.)/130.+.5),0.,4.)*130.-260.; if(abs(a-yol)>34.) continue; float k0=floor((b+260.-16.25)/32.5);
   for(int j=0;j<2;j++){ float k=clamp(k0+float(j),0.,15.); float yan=mod(k,2.)<.5?1.:-1.; vec2 lp=vec2(yol+yan*6.4,-260.+16.25+32.5*k); vec3 L=(e==0?vec3(lp.x,8.05,lp.y):vec3(lp.y,8.05,lp.x))-vDW; float d2=dot(L,L); if(d2>1100.) continue; vec3 l=L*inversesqrt(d2); float c=max(l.y,0.); float kon=smoothstep(.12,.55,c); float w=1.-d2/1100.;
    directLight.direction=normalize((viewMatrix*vec4(l,0.)).xyz); directLight.color=uLambaR*uLamba*kon*w*w*95./(d2+6.); directLight.visible=true;
    RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight ); } } }
#endif`).replace(/directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getShadow\( spotShadowMap\[ i \][\s\S]*?: 1\.0;/, 'directLight.color *= directLight.visible ? lambaGolge( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;');
C.lights_fragment_maps = C.lights_fragment_maps.replace('vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;', `
 #ifdef LMK
  lightMapTexel.rgb*=lightMapTexel.rgb;
 #endif
 vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;`) + `
#if defined( RE_IndirectDiffuse )
 if(icerde){ // hol içi: Blender'da pişirilmiş ışık ızgarası
  vec3 wn=inverseTransformDirection(geometryNormal,viewMatrix); vec3 q=(vDW+wn*.25-uHolA)/(uHolB-uHolA); q=clamp(q,vec3(.002),vec3(.998)); vec3 n2=wn*wn; vec3 pi_;
  float nz=uProbN.z; float zz=clamp(q.z*nz,.5,nz-.5);
  #define PRB(i) texture(uProb,vec3(q.xy,(zz+float(i)*nz)/(nz*6.))).rgb
  pi_=n2.x*(wn.x>0.?PRB(0):PRB(1)); pi_+=n2.y*(wn.y>0.?PRB(2):PRB(3)); pi_+=n2.z*(wn.z>0.?PRB(4):PRB(5)); pi_=pi_*pi_*uProbS+uOrtam;
  #if !defined( USE_LIGHTMAP )
   irradiance=pi_*PI;
  #endif
  iblIrradiance=vec3(0.);
  float ort=dot(pi_,vec3(.33)); float yk=clamp(ort/.55,.12,1.6); radiance*=yk;
  #ifdef USE_CLEARCOAT
   clearcoatRadiance*=yk;
  #endif
  if(uUstA>.01){ vec4 uc=uUstM*vec4(vDW,1.); vec2 ue=abs(uc.xy-.5); if(max(ue.x,ue.y)<.49){ float g=0.; float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283; for(int i=0;i<8;i++){ float r=sqrt((float(i)+.5)/8.)*.016; float w=a+float(i)*2.4; float dd=unpackRGBAToDepth(textureLod(uUst,uc.xy+vec2(cos(w),sin(w))*r,0.)); float fark=(uc.z-dd)*14.; g+=fark>.02?1./(1.+fark*1.1):0.; } irradiance*=1.-uUstA*g/8.; } }
 }
#endif
#if defined( RE_IndirectSpecular ) && defined( ISLAKLIK )
 radiance*=mix(1.,1.15,uIslak);
#endif`;
/* ıslaklık ve su birikintileri (yalnız ISLAKLIK tanımlı dış yüzeylerde) */
C.roughnessmap_fragment += `
float su=0.;
#if defined(YIPRAN) && defined(USE_COLOR_ALPHA)
 { float n=gf(vDW.xy*YIPRAN+vDW.zz*vec2(.71,.33)*YIPRAN); roughnessFactor=clamp(roughnessFactor*(.80+.45*n),.04,1.); float e=1.-smoothstep(.30,.85,vColor.a); diffuseColor.rgb*=1.-e*.30*(.45+n); }
#endif
#ifdef ISLAKLIK
 if(uIslak>.01 && !holde(vDW)){ vec3 gN=normalize(inverseTransformDirection(normalize(vNormal),viewMatrix)); float yat=smoothstep(.75,.98,abs(gN.y)); float b=gf(vDW.xz*.21)*.75+gn(vDW.xz*1.7)*.18; su=yat*smoothstep(.62-uIslak*.24,.70-uIslak*.24,b)*ISLAKLIK; float n=uIslak*mix(.45,1.,yat); diffuseColor.rgb*=mix(1.,.58,n); roughnessFactor=mix(roughnessFactor,roughnessFactor*.52,n); roughnessFactor=mix(roughnessFactor,.03,su); diffuseColor.rgb*=mix(1.,.62,su); }
#endif`;
C.normal_fragment_maps += `
#ifdef ISLAKLIK
 if(su>.01){ vec3 du=normalize(vNormal); vec2 r=vec2(0.); if(uYagmur>.02){ for(int i=0;i<2;i++){ vec2 p=vDW.xz*(3.1+float(i)*1.7)+float(i)*4.3; vec2 c=floor(p),f=fract(p)-.5; float t=fract(uZ*1.3+gh(c)*7.); vec2 o=(vec2(gh(c+3.1),gh(c+9.7))-.5)*.5; float d=length(f-o); r+=(f-o)/max(d,.01)*sin((d-t*.5)*38.)*smoothstep(.12,0.,abs(d-t*.5))*(1.-t); } } normal=normalize(mix(normal,normalize(du+(viewMatrix*vec4(r.x,0.,r.y,0.)).xyz*.35*uYagmur),su)); }
#endif`;
/* döşeme tekrarını kır */
C.map_fragment = `
#ifdef USE_MAP
 #ifdef KARISIK
  vec4 sampledDiffuseColor; { vec2 u=vMapUv; float s=smoothstep(.35,.65,gn(vDW.xz*.13+vDW.y*.2)); vec4 a=texture2D(map,u), b=texture2D(map,mat2(.8,.6,-.6,.8)*u*.83+.37); sampledDiffuseColor=mix(a,b,s); float mk=gf(vDW.xz*.045)*.5+gn(vDW.xz*.35)*.18+.66; sampledDiffuseColor.rgb*=mix(1.,mk,KARISIK); }
 #else
  vec4 sampledDiffuseColor = texture2D( map, vMapUv );
 #endif
 diffuseColor *= sampledDiffuseColor;
#endif`;

/* ---------- dokular ve malzeme kitaplığı ---------- */
export const YUK = new THREE.LoadingManager(); /* bekleyen iş sayısı: hepsi bitmişse açılışta boşuna beklenmesin */ YUK.bekleyen = 0; { const b = YUK.itemStart, e = YUK.itemEnd; YUK.itemStart = u => { YUK.bekleyen++; b(u); }; YUK.itemEnd = u => { YUK.bekleyen--; e(u); if (YUK.bekleyen <= 0) YUK.bos?.(); }; }
/* paketler: bütün dosyalar birkaç büyük dosyada gelir; deneme kipinde tek tek okunur */
const PK = new Map(); export const PAKETLI = !new URLSearchParams(location.search).has('deneme');
/* kendi sitesinde mi (GitHub Pages): paket adresine sürüm eklenir, eski dosya önbellekte kalmaz */
export const WEB = /github\.io$/.test(location.hostname) || /[?&]web/.test(location.search);
export async function paketYukle(ad, ilerle) { if (!PAKETLI) return; const r = await fetch(`paket/${ad}.bin` + (WEB && SURUM[ad] ? '?' + SURUM[ad] : '')); if (!r.ok) throw new Error('paket ' + ad + ' ' + r.status); const top = BOYUT[ad] || +r.headers.get('content-length') || 0; let b; if (r.body && ilerle && top) { const o = r.body.getReader(), L = []; let n = 0; for (;;) { const { done, value } = await o.read(); if (done) break; L.push(value); n += value.length; ilerle(Math.min(1, n / top)); } b = new Uint8Array(n); let k = 0; for (const p of L) { b.set(p, k); k += p.length; } } else b = new Uint8Array(await r.arrayBuffer()); if (b[0] === 31 && b[1] === 139) b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); const hl = new DataView(b.buffer).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + hl))); for (const y in H) PK.set(y, b.subarray(4 + hl + H[y][0], 4 + hl + H[y][0] + H[y][1])); ilerle?.(1); }
let acK; const kapi = PAKETLI ? new Promise(r => acK = r) : null; export const paketAc = () => acK?.();
export async function dosya(yol) { if (kapi) await kapi; const p = PK.get(yol); if (p) return p; const r = await fetch('assets/' + yol); if (!r.ok) throw new Error(yol + ' ' + r.status); return new Uint8Array(await r.arrayBuffer()); }
export async function resim(yol) { const b = await dosya(yol); return createImageBitmap(new Blob([b], { type: yol.endsWith('.png') ? 'image/png' : yol.endsWith('.jpg') ? 'image/jpeg' : 'image/webp' }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); }
const yukT = { load(yol, cb) { const t = new THREE.Texture(); yol = yol.replace(/^assets\//, ''); YUK.itemStart(yol); resim(yol).then(im => { const c = document.createElement('canvas'), mx = K().doku, o = im.width > mx ? mx / im.width : 1; c.width = Math.round(im.width * o); c.height = Math.round(im.height * o); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); im.close?.(); t.image = c; t.needsUpdate = true; cb?.(t); YUK.itemEnd(yol); }).catch(e => { console.warn(yol, e); YUK.itemError(yol); YUK.itemEnd(yol); }); return t; } }, dokuB = new Map();
export function doku(yol, { srgb = false, tek = false, sar = true, aniso = 8 } = {}) {
  const k = yol + srgb + sar; if (dokuB.has(k)) return dokuB.get(k);
  const t = yukT.load('assets/' + yol, x => { const mx = K().doku; if (x.image.width > mx) { const c = document.createElement('canvas'); c.width = mx; c.height = Math.round(x.image.height * mx / x.image.width); c.getContext('2d').drawImage(x.image, 0, 0, c.width, c.height); x.image = c; x.needsUpdate = true; } });
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (sar) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = Math.min(aniso, { dusuk: 2, orta: 4, yuksek: 8, ultra: 16 }[AYAR.kalite] || 8); dokuB.set(k, t); return t;
}
const oran = new Map();
function oranli(yol, t, o) { const k = yol + '|' + t + '|' + (o.srgb || 0); if (oran.has(k)) return oran.get(k); const a = doku(yol, o), b = a.clone(); b.repeat.set(1 / t, 1 / t); const bek = () => { if (a.image) { b.image = a.image; b.needsUpdate = true; } else setTimeout(bek, 60); }; bek(); oran.set(k, b); return b; }
/* m('asfalt',{t:3}) : dünya birimli (metre) UV bekler */
export function mal(ad, { t = 3, r = 1, m = null, renk = 0xffffff, n = 1, ao = 1, tanim = {}, fiz = null, ...o } = {}) {
  const p = { map: oranli(`doku/${ad}_d.webp`, t, { srgb: true }), normalMap: oranli(`doku/${ad}_n.webp`, t, {}), roughness: r, metalness: m === null ? 0 : m, color: renk, vertexColors: true, envMapIntensity: 1, ...o };
  const arm = oranli(`doku/${ad}_r.webp`, t, {}); p.roughnessMap = arm; if (ao) { p.aoMap = arm; p.aoMapIntensity = ao; } if (m !== null) p.metalnessMap = null;
  const M = fiz ? new THREE.MeshPhysicalMaterial({ ...p, ...fiz }) : new THREE.MeshStandardMaterial(p); M.normalScale.set(n, n); M.defines = Object.assign(M.defines || {}, tanim); return M;
}
export const duz = (o = {}) => { const { tanim, ...p } = o; const M = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .7, ...p }); if (tanim) Object.assign(M.defines, tanim); return M; };

/* ---------- model yükleyici ---------- */
const gl = new GLTFLoader(YUK);
export const glb = async yol => { const b = await dosya(yol); return gl.parseAsync(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength), ''); };
/* sıkıştırılmış (int16) geometriyi gerçek ölçüye açar ve matrisi uygular */
export function acGeo(g, m) { const r = new THREE.BufferGeometry(), nmx = new THREE.Matrix3().getNormalMatrix(m), v = new THREE.Vector3(); for (const k in g.attributes) { const a = g.attributes[k], n = a.itemSize, d = new Float32Array(a.count * n); for (let i = 0; i < a.count; i++) for (let j = 0; j < n; j++) d[i * n + j] = a.getComponent(i, j); if (k === 'position') for (let i = 0; i < a.count; i++) { v.fromArray(d, i * n).applyMatrix4(m).toArray(d, i * n); } if (k === 'normal') for (let i = 0; i < a.count; i++) { v.fromArray(d, i * n).applyMatrix3(nmx).normalize().toArray(d, i * n); } r.setAttribute(k, new THREE.BufferAttribute(d, n)); } if (g.index) r.setIndex(g.index); r.computeBoundingSphere(); return r; }
export const json = async yol => JSON.parse(new TextDecoder().decode(await dosya(yol)));
export const ikili = async yol => { const b = await dosya(yol); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };

/* ---------- geometri birleştirici (Kit): UV'ler metre cinsinden ---------- */
const _c = new THREE.Color(), _v = new THREE.Vector3(), nm = new THREE.Matrix3();
export const mat4 = (x, y, z, ry = 0, rx = 0, rz = 0, s = 1) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), typeof s === 'number' ? new THREE.Vector3(s, s, s) : s);
export function birles(list) {
  let nv = 0, ni = 0; for (const { g } of list) { nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
  const P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), Q = new Float32Array(nv * 2), R = new Uint8Array(nv * 4), I = nv > 65535 ? new Uint32Array(ni) : new Uint16Array(ni); let o = 0, k = 0;
  for (const { g, m, c, ao = 1 } of list) {
    const p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv, gc = g.attributes.color; nm.getNormalMatrix(m); _c.set(c ?? 0xffffff); const flip = m.determinant() < 0;
    for (let i = 0; i < p.count; i++) {
      _v.fromBufferAttribute(p, i).applyMatrix4(m); P.set([_v.x, _v.y, _v.z], (o + i) * 3); _v.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); N.set([_v.x, _v.y, _v.z], (o + i) * 3); if (u) { Q[(o + i) * 2] = u.getX(i); Q[(o + i) * 2 + 1] = u.getY(i); }
      const a = gc ? gc.getX(i) : ao; R.set([Math.min(255, _c.r * a * 255), Math.min(255, _c.g * a * 255), Math.min(255, _c.b * a * 255), 255], (o + i) * 4);
    }
    if (g.index) { const x = g.index; if (flip) for (let i = 0; i < x.count; i += 3) { I[k++] = x.getX(i) + o; I[k++] = x.getX(i + 2) + o; I[k++] = x.getX(i + 1) + o; } else for (let i = 0; i < x.count; i++) I[k++] = x.getX(i) + o; } else for (let i = 0; i < p.count; i++) I[k++] = o + i; o += p.count;
  }
  const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.BufferAttribute(P, 3)); r.setAttribute('normal', new THREE.BufferAttribute(N, 3)); r.setAttribute('uv', new THREE.BufferAttribute(Q, 2)); r.setAttribute('color', new THREE.BufferAttribute(R, 4, true)); r.setIndex(new THREE.BufferAttribute(I, 1)); r.computeBoundingSphere(); return r;
}
export function kutuG(w, h, d) { const g = new THREE.BoxGeometry(w, h, d), u = g.attributes.uv, S = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]]; for (let f = 0; f < 6; f++) for (let i = 0; i < 4; i++) { const k = f * 4 + i; u.setXY(k, u.getX(k) * S[f][0], u.getY(k) * S[f][1]); } return g; }
export function silG(r, h, seg = 16, r2 = r, acik = false) { const g = new THREE.CylinderGeometry(r2, r, h, seg, 1, acik), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * r * 6.283, u.getY(i) * h); return g; }
const _bb = new THREE.Vector3(), boyla = l => { const G = {}; for (const q of l) { const g = q.g; if (!g.boundingBox) g.computeBoundingBox(); g.boundingBox.getSize(_bb); const s = q.m.getMaxScaleOnAxis(), [a, b] = [_bb.x, _bb.y, _bb.z].sort((x, y) => y - x), k = Math.sqrt(a * b) * s; const uz = 0; (G[uz] = G[uz] || []).push(q); } return Object.entries(G).map(([k, v]) => [+k, v]); };
export class Kit {
  constructor(x = 0, y = 0, z = 0) { this.o = [x, y, z]; this.map = new Map(); }
  geo(mat, g, x, y, z, col, ry = 0, rx = 0, rz = 0, s = 1) { if (!this.map.has(mat)) this.map.set(mat, []); this.map.get(mat).push({ g, m: mat4(x + this.o[0], y + this.o[1], z + this.o[2], ry, rx, rz, s), c: col }); return this; }
  kutu(mat, w, h, d, x, y, z, col, kati = false, ry = 0) { this.geo(mat, kutuG(w, h, d), x, y + h / 2, z, col, ry); if (kati) this.kati(w, d, x, z, y + h, y); return this; }
  sil(mat, r, h, x, y, z, col, kati = false, seg = 18, r2 = r) { this.geo(mat, silG(r, h, seg, r2), x, y + h / 2, z, col); if (kati) this.kati(r * 1.75, r * 1.75, x, z, y + h, y); return this; }
  boru(mat, r, L, x, y, z, e, col, seg = 12) { return this.geo(mat, silG(r, L, seg), x, y, z, col, 0, e === 'z' ? Math.PI / 2 : 0, e === 'x' ? Math.PI / 2 : 0); }
  kati(w, d, x, z, ust = 3, alt = 0) { katiEkle(this.o[0] + x - w / 2, this.o[2] + z - d / 2, this.o[0] + x + w / 2, this.o[2] + z + d / 2, this.o[1] + ust, this.o[1] + alt); return this; }
  kur(parent = scene, golge = true) { const out = []; for (const [mat, l0] of this.map) for (const [uz, l] of parent === scene ? boyla(l0) : [[0, l0]]) { const me = new THREE.Mesh(birles(l), mat); if (uz) me.userData.uz = uz; me.castShadow = golge && !mat.transparent && !mat.userData.golgesiz; me.receiveShadow = !mat.isMeshBasicMaterial; if (mat.transparent) me.renderOrder = 3; parent.add(me); out.push(me); } this.map.clear(); return out; }
}

/* ---------- çarpışma ızgarası (eksene paralel kutular) ---------- */
const HUC = 16, izgara = new Map(); let kid = 0;
export const KATILAR = [];
export function katiEkle(x0, z0, x1, z1, ust = 3, alt = 0) { const s = { x0, z0, x1, z1, ust, alt, id: kid++ }; KATILAR.push(s); for (let i = Math.floor(x0 / HUC); i <= Math.floor(x1 / HUC); i++) for (let j = Math.floor(z0 / HUC); j <= Math.floor(z1 / HUC); j++) { const k = i * 4096 + j; let l = izgara.get(k); if (!l) izgara.set(k, l = []); l.push(s); } return s; }
export function yakinKati(x, z, r, fn) { const i0 = Math.floor((x - r) / HUC), i1 = Math.floor((x + r) / HUC), j0 = Math.floor((z - r) / HUC), j1 = Math.floor((z + r) / HUC); for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) { const l = izgara.get(i * 4096 + j); if (l) for (const s of l) if (!s.kapali) fn(s); } }
/* daireyi engellerden çıkarır; {x,z} normalini verir */
export function itele(p, r, y, h, adim = .35) {
  let nx = 0, nz = 0, vur = false;
  yakinKati(p.x, p.z, r, s => {
    if (y + adim > s.ust || y + h < s.alt) return; const cx = clamp(p.x, s.x0, s.x1), cz = clamp(p.z, s.z0, s.z1); let dx = p.x - cx, dz = p.z - cz, d = Math.hypot(dx, dz); if (d >= r) return;
    if (d < 1e-5) { const a = [p.x - s.x0, s.x1 - p.x, p.z - s.z0, s.z1 - p.z], m = a.indexOf(Math.min(...a)); dx = m === 0 ? -1 : m === 1 ? 1 : 0; dz = m === 2 ? -1 : m === 3 ? 1 : 0; p.x += dx * (a[m] + r); p.z += dz * (a[m] + r); } else { dx /= d; dz /= d; p.x += dx * (r - d); p.z += dz * (r - d); }
    nx += dx; nz += dz; vur = true;
  }); return vur ? { x: nx, z: nz } : null;
}
export function isin(o, d, max) { // kamera için: ilk engele uzaklık
  let en = max; const gor = new Set(); for (let t = 0; t <= max; t += 3) yakinKati(o.x + d.x * t, o.z + d.z * t, 2, s => {
    if (gor.has(s.id)) return; gor.add(s.id); let a = 0, b = en; for (const [q, v, lo, hi] of [[o.x, d.x, s.x0 - .22, s.x1 + .22], [o.y, d.y, s.alt - .2, s.ust + .12], [o.z, d.z, s.z0 - .22, s.z1 + .22]]) { if (Math.abs(v) < 1e-6) { if (q < lo || q > hi) return; } else { let t1 = (lo - q) / v, t2 = (hi - q) / v; if (t1 > t2) [t1, t2] = [t2, t1]; a = Math.max(a, t1); b = Math.min(b, t2); if (a > b) return; } } if (a > .02 && a < en) en = a;
  }); return en;
}
/* üstünde durulabilen yüzey: ayak yüksekliğinin altındaki en yüksek katı üstü */
export function ustYuzey(x, z, y, r = .2) { let h = -1e9; yakinKati(x, z, r, s => { if (x > s.x0 - r && x < s.x1 + r && z > s.z0 - r && z < s.z1 + r && s.ust <= y + .45 && s.ust > h) h = s.ust; }); return h; }

/* ---------- her karede çalışanlar ---------- */
export const CANLI = []; // {f(dt,t,uzaklik), x, z, r}
export const canli = (f, x = 0, z = 0, r = Infinity) => { const o = { f, x, z, r }; CANLI.push(o); return o; };
export const DURUM = { t: 0, saat: 9.2, mod: 'yukleniyor', hol: null, duraklat: false, kx: 0, kz: 0 };
