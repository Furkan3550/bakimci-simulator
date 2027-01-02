// Tek gölgelendirici ailesi. Ortam: HOL (pişmiş 6 yönlü ışık ızgarası + yansıma küpü), DIS (güneş + gölge + gök), STD (stüdyo)
import * as THREE from 'three';
const V3 = THREE.Vector3;
export const ORTAK = { uZ: { value: 0 }, uGurultu: { value: null }, uAtlas: { value: null }, uFilm: { value: null }, uFaz: { value: new Float32Array(48) }, uKalite: { value: 2 } };
/* döşenebilir gürültü: R yumuşak leke, G ince tane, B çizik */
export function gurultuDoku(n = 256) {
  const R = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })(), a = new Uint8Array(n * n * 4), kat = (f) => { const g = new Float32Array(f * f).map(() => R()), o = new Float32Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const u = x / n * f, v = y / n * f, i = u | 0, j = v | 0, s = u - i, t = v - j, S = s * s * (3 - 2 * s), T = t * t * (3 - 2 * t), q = (p, r) => g[((r % f) * f) + (p % f)]; o[y * n + x] = (q(i, j) * (1 - S) + q(i + 1, j) * S) * (1 - T) + (q(i, j + 1) * (1 - S) + q(i + 1, j + 1) * S) * T; } return o; };
  const A = [4, 9, 19, 41].map(kat), B = [64, 128].map(kat), C = new Float32Array(n * n); for (let k = 0; k < 90; k++) { let x = R() * n, y = R() * n; const t = (R() - .5) * .5 + (R() > .5 ? 0 : 1.57), L = 20 + R() * 120, w = .25 + R() * .6; for (let i = 0; i < L; i++) { x += Math.cos(t); y += Math.sin(t); C[((y | 0) + n * 4) % n * n + ((x | 0) + n * 4) % n] += w * (1 - Math.abs(i / L * 2 - 1)); } }
  for (let i = 0; i < n * n; i++) { a[i * 4] = 255 * (A[0][i] * .4 + A[1][i] * .3 + A[2][i] * .2 + A[3][i] * .1); a[i * 4 + 1] = 255 * (B[0][i] * .5 + B[1][i] * .5); a[i * 4 + 2] = Math.min(255, 255 * C[i]); a[i * 4 + 3] = 255; }
  const t = new THREE.DataTexture(a, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
}
const KOSE = /* glsl */`
#include <common>
#include <batching_pars_vertex>
attribute vec4 renk; attribute vec4 rme;
#ifdef YAZI
varying vec2 vU;
#endif
#ifdef MERDANE
attribute vec4 aM; uniform float uFaz[48]; varying vec3 vL; varying float vT; varying float vH;
#endif
#ifdef FILM
attribute vec3 aF; varying vec3 vF;
#endif
#ifdef DONUK
uniform mat4 uDon;
#endif
varying vec3 vW; varying vec3 vN; varying vec4 vR; varying vec4 vM;
#ifdef VURGU
varying float vVr;
#endif
#include <shadowmap_pars_vertex>
void main(){
  vec3 p=position.xyz, n=normal.xyz; mat4 M=modelMatrix;
  #ifdef USE_BATCHING
    float ii=getIndirectIndex(gl_DrawID); mat4 bm=getBatchingMatrix(ii); M=M*bm;
  #endif
  #ifdef MERDANE
    vT=aM.x; float a=(uFaz[int(aM.y)]*aM.z)+aM.w; float c=cos(a), s=sin(a); vL=p; vH=length(instanceMatrix[1].xyz); p.xz=mat2(c,-s,s,c)*p.xz; n.xz=mat2(c,-s,s,c)*n.xz; M=M*instanceMatrix; n/=vec3(dot(instanceMatrix[0].xyz,instanceMatrix[0].xyz),dot(instanceMatrix[1].xyz,instanceMatrix[1].xyz),dot(instanceMatrix[2].xyz,instanceMatrix[2].xyz));
  #elif defined(USE_INSTANCING)
    M=M*instanceMatrix;
  #endif
  vec4 worldPosition=M*vec4(p,1.); vW=worldPosition.xyz; vN=normalize(mat3(M)*n); vR=renk; vM=rme;
  #ifdef YAZI
    vU=uv;
  #endif
  #ifdef FILM
    vF=aF;
  #endif
  #ifdef USE_INSTANCING_COLOR
    vR.rgb*=sqrt(instanceColor.rgb);
  #endif
  vec4 mvPosition=viewMatrix*worldPosition;
  #ifdef YAZI
    mvPosition.xyz*=1.-min(.2,.007/max(length(mvPosition.xyz),.05));
  #endif
  gl_Position=projectionMatrix*mvPosition;
  #ifdef KAYDIR
    gl_Position.z-=KAYDIR*gl_Position.w;
  #endif
  vec3 transformedNormal=(viewMatrix*vec4(vN,0.)).xyz;
  #define HAS_NORMAL
  #include <shadowmap_vertex>
}`;
const ORTAMG = /* glsl */`
uniform float uZ; uniform sampler2D uGurultu; uniform samplerCube uEnv; uniform float uEnvM; uniform vec3 uKA; uniform vec3 uKB; uniform vec3 uKC; uniform float uKutulu; uniform vec3 uSisR; uniform vec2 uSis; uniform float uPoz;
#ifdef HOL
uniform float uFen; uniform sampler3D uProb; uniform vec3 uPA; uniform vec3 uPB; uniform vec3 uPN; uniform float uPS;
vec3 yuz(vec3 t,float f){ float z=(f*uPN.z+clamp(t.z*uPN.z,.5,uPN.z-.5))/(6.*uPN.z); vec3 c=texture(uProb,vec3(t.xy,z)).rgb; return c*c; }
vec3 isik(vec3 p,vec3 n){ vec3 t=clamp((p-uPA)/(uPB-uPA),vec3(.004),vec3(.996)); vec3 w=n*n; return uPS*(w.x*yuz(t,n.x>0.?0.:1.)+w.y*yuz(t,n.y>0.?2.:3.)+w.z*yuz(t,n.z>0.?4.:5.)); }
#else
uniform vec3 uAmb[6];
vec3 isik(vec3 p,vec3 n){ vec3 w=n*n; return w.x*(n.x>0.?uAmb[0]:uAmb[1])+w.y*(n.y>0.?uAmb[2]:uAmb[3])+w.z*(n.z>0.?uAmb[4]:uAmb[5]); }
#endif
vec3 yansima(vec3 p,vec3 r,float ro){ vec3 d=r; if(uKutulu>.5){ vec3 a=(uKB-p)/r, b=(uKA-p)/r, m=max(a,b); float k=min(min(m.x,m.y),m.z); d=p+r*k-uKC; } return textureLod(uEnv,d,ro*uEnvM).rgb; }
vec2 brdfY(float ro,float nv){ vec4 c0=vec4(-1.,-.0275,-.572,.022), c1=vec4(1.,.0425,1.04,-.04); vec4 r=ro*c0+c1; float a=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y; return vec2(-1.04,1.04)*a+r.zw; }
`;
const PARCA = /* glsl */`
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
varying vec3 vW; varying vec3 vN; varying vec4 vR; varying vec4 vM;
${ORTAMG}
#if defined(DIS)||defined(STD)
uniform vec3 uGun; uniform vec3 uGunR;
#endif
#ifdef DIS
uniform sampler2D uLmb; uniform vec4 uLmbK; uniform vec3 uFarP; uniform vec3 uFarY; uniform vec3 uFarR; uniform float uGece; uniform float uIslak;
#endif
#ifdef YAZI
uniform sampler2D uAtlas; varying vec2 vU;
#endif
#ifdef MERDANE
varying vec3 vL; varying float vT; varying float vH;
#endif
#ifdef FILM
uniform sampler2DArray uFilm; uniform float uKay; varying vec3 vF;
#endif
#ifdef ZEMIN
uniform sampler2D uIsikH; uniform float uIsikS; uniform vec4 uZK; uniform vec3 uRenk;
#endif
#ifdef VUR
uniform vec4 uVur;
#endif
#ifdef SAYDAMU
uniform float uSaydam;
#endif
float hs(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
#ifdef YERDIS
float izgara(vec2 p,float a,float w){ vec2 d=(.5-abs(fract(p/a)-.5))*a, f=max(fwidth(p),vec2(1e-4)); vec2 k=(1.-smoothstep(vec2(w),w+f*1.2,d))*min(vec2(1.),2.*w/(f+w)); return max(k.x,k.y); }
#endif
void main(){
  vec3 N=normalize(vN); vec3 V=normalize(cameraPosition-vW); float uz=length(cameraPosition-vW);
  if(!gl_FrontFacing) N=-N;
  vec3 alb=vR.rgb*vR.rgb; float ao=vR.a; float ro=vM.r, me=vM.g, em=vM.b; float al=1.;
  #ifdef YAZI
    ro=.42; me=0.; em=0.; vec3 tx=texture2D(uAtlas,vU).rgb; if(vR.b<.5){ alb=tx*.1; em=-1.; } else alb=tx*.86; ao=max(ao,.6);
  #endif
  #ifdef MERDANE
    { int t=int(vT+.5); float yn=abs(vL.y)*2.; bool uc=yn>.999; float r=length(vL.xz); ao=1.; me=1.; ro=.18; em=0.;
      if(t==0) alb=vec3(.72,.73,.74); else if(t==1){ alb=vec3(.028,.029,.031); me=0.; ro=.62; } else if(t==2){ alb=vec3(.035,.062,.052); me=0.; ro=.55; } else if(t==3){ alb=vec3(.72,.34,.17); ro=.24; } else if(t==4){ alb=vec3(.50,.51,.53); ro=.34; } else if(t==5){ alb=vec3(.70,.72,.74); ro=.36; }
      else if(t==6||t==7||t==8){ me=t==8?.9:0.; ro=t==8?.22:.24; float ly=vL.y*vH; float k=.93+.07*sin(ly*38.+sin(ly*7.)*3.); alb=(t==6?vec3(.66,.74,.78):t==7?vec3(.80,.47,.05):vec3(.74,.75,.77))*k; if(uc){ float h=.5+.5*sin(r*260.); alb=mix(alb*.86,alb,h); me=0.; ro=.5; if(r<.24) { alb=vec3(.34,.22,.12); ro=.8; } if(r<.17) alb=vec3(.02); } }
      else if(t==9){ alb=vec3(.42,.28,.16); me=0.; ro=.8; }
      else if(t>=10){ vec3 K[6]=vec3[6](vec3(.82,.82,.78),vec3(.82,.45,.03),vec3(.72,.16,.02),vec3(.40,.02,.02),vec3(.16,.06,.02),vec3(.03,.03,.03)); alb=mix(vec3(.62,.63,.64),K[t-10],.62); ro=.28; me=.75; float a=atan(vL.z,vL.x)*1.2732; vec2 g=vec2(a*1.5,vL.y*6.); float d=smoothstep(.36,.33,length(fract(g)-.5)); if(!uc) alb=mix(alb,alb*.55,d*.55); }
      if(uc&&t<6){ alb*=.62; ro=.4; float a=atan(vL.z,vL.x); if(r>.55&&r<.72&&abs(fract(a*.9549+.5)-.5)<.10) alb*=.35; if(r<.34) { alb=vec3(.42); me=1.; if(r>.20&&abs(vL.x)<.05&&vL.z>0.) alb=vec3(.05); } }
      if(!uc&&t!=6&&t!=7&&t!=8){ float e=smoothstep(.985,1.,yn); alb*=1.-.35*e; }
      if(t<6&&!uc){ float a=atan(vL.z,vL.x); alb*=1.-.05*step(.97,fract(a*.1592))*(t==1||t==2?-6.:1.); } }
  #endif
  #ifdef FILM
    { int k=int(vF.z+.5); float v=vF.y-uKay; vec2 fu=vec2(vF.x,v/1.336); ao=1.; em=0.; me=0.; ro=.16; vec4 c=texture(uFilm,vec3(fu,float(min(k,6)))); alb=c.rgb*c.rgb;
      if(k==0){ alb=vec3(.80,.87,.90); al=.24; } if(k==7){ alb=vec3(.90,.84,.68); al=.62; ro=.10; } if(k==8){ alb=vec3(.86,.87,.89); me=1.; ro=.15; }
      float w1=sin(vF.x*23.+v*.9)*.5+sin(vF.x*9.-v*1.7)*.5; N=normalize(N+.035*w1*vec3(N.y,-N.x,N.z)); }
  #endif
  #ifdef KESIK
    { vec3 q=abs(N); vec2 g=q.y>.6?vW.xz:(q.x>q.z?vW.zy:vW.xy); ao=vR.a; if(vM.r>.9){ float s=step(.5,fract((g.x+g.y)*2.4)); alb=mix(vec3(.02),vec3(.90,.58,.01),s); ro=.5; me=0.; } else { bool tl=vM.r<.25; float per=tl?.045:.038; vec2 f=abs(fract(g/per)-.5); float fw=fwidth(g.x/per)+fwidth(g.y/per); float k=clamp(fw*1.5-.4,0.,1.);
      if(tl){ float d=max(f.x,f.y), a=smoothstep(.36-fw*.5,.36+fw*.5,d); a=mix(a,.30,k); ivec2 q=ivec2(gl_FragCoord.xy)&3; int bi=q.x*4+q.y; const int BY[16]=int[16](0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5); al=clamp(a+(float(BY[bi])/16.-.47)*.26,0.,1.); if(al<.10) discard; }
      else { float d=max(f.y,step(.455,abs(fract(g.x/.11)-.5))), a=smoothstep(.27-fw*.5,.27+fw*.5,d); if(k<.55){ if(a<.5) discard; } else alb*=.42; } ro=.45; me=.6; } }
  #endif
  #ifdef CAM
    al=vM.r>.3?vM.r*.72:vM.r; ro=.06; me=0.; em=0.; ao=1.;
  #endif
  #ifdef ZEMIN
    { vec2 lu=(vW.xz-uZK.xy)/uZK.zw; vec3 L=texture2D(uIsikH,lu).rgb; L=L*L*uIsikS; vec4 g=texture2D(uGurultu,vW.xz*.045), g2=texture2D(uGurultu,vW.xz*.31+.37);
      #ifdef CIZGI
        alb=vR.rgb*vR.rgb*(.90+.14*g2.r-.12*smoothstep(.62,.8,g.r)); ro=.42;
      #else
        alb=uRenk*(.90+.16*g.r+.05*g2.g)-.03*g2.b; ro=.30+.22*g.r-.05*g2.g+.18*g2.b;
      #endif
      vec3 R=reflect(-V,N); float nv=max(dot(N,V),.02); vec2 b=brdfY(ro,nv); vec3 sp=yansima(vW,R,ro)*(.04*b.x+b.y); float lo=clamp(dot(L,vec3(.333)),0.,1.); vec3 c=alb*L+sp*(.25+.75*lo);
      float si=1.-exp(-uz*uSis.x); c=mix(c,uSisR,si*uSis.y); gl_FragColor=vec4(c*uPoz,1.); }
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
    return;
  #endif
  #ifdef YERDIS
    { float t=floor(vM.r*16.+.5); vec2 p=vW.xz; vec4 a=texture2D(uGurultu,p*.013), b=texture2D(uGurultu,p*.11+.2), c0=texture2D(uGurultu,p*.9+.4); float k=1.-smoothstep(14.,55.,uz), sul=0.; me=0.; em=0.; ao=1.; vec3 tin=vR.rgb*vR.rgb;
      if(t<.5){ alb=vec3(.098,.101,.106)*(.78+.5*a.r+.22*b.r)+vec3(.05)*k*(c0.g-.5); ro=.88-.12*b.r; sul=smoothstep(.50,.66,a.r); }
      else if(t<1.5){ float d=izgara(p,.4,.006); vec2 h=floor(p*2.5); alb=vec3(.33,.315,.29)*(.80+.28*b.r+.14*hs(h)*k)*(1.-.38*d); ro=.85; sul=.15; }
      else if(t<2.5){ float d=izgara(p,6.,.009); vec2 pn=floor(p/6.); alb=vec3(.245,.243,.232)*(.62+.46*a.r+.26*b.r+.10*(hs(pn)-.5))*(1.-.55*d)+vec3(.045)*k*(c0.g-.5); alb*=1.-.30*smoothstep(.58,.80,b.r)*a.g-.16*smoothstep(.55,.75,texture2D(uGurultu,vec2(p.x*.05,p.y*.006)).r); ro=.82; sul=smoothstep(.54,.70,a.r); }
      else if(t<3.5){ float q=texture2D(uGurultu,p*.37).g, w=texture2D(uGurultu,p*.031+.6).r; alb=mix(vec3(.060,.100,.022),vec3(.150,.165,.052),smoothstep(.28,.72,a.r*.5+w*.5+.3*(b.r-.5)))*(.60+.70*q)*mix(1.,.66+.66*c0.g,k); alb=mix(alb,vec3(.155,.125,.082)*(.7+.5*c0.g),.55*smoothstep(.66,.82,b.r)*smoothstep(.5,.7,w)); ro=.97; }
      else if(t<4.5){ alb=vec3(.72)*(.80+.3*b.r)*(1.-.30*smoothstep(.55,.72,c0.r)); ro=.6; sul=.35; }
      else if(t<5.5){ alb=vec3(.80,.50,.03)*(.80+.3*b.r)*(1.-.34*smoothstep(.55,.72,c0.r)); ro=.6; sul=.35; }
      else if(t<6.5){ alb=vec3(.27,.22,.165)*(.7+.5*b.r+.3*(c0.g-.5)*k); ro=.97; }
      else if(t<7.5){ float d=smoothstep(.47,.495,abs(fract((p.x+p.y)*.5)-.5))*k; alb=vec3(.46,.455,.44)*(.8+.3*b.r)*(1.-.4*d); ro=.85; }
      else { alb=vec3(.16,.14,.12)*(.8+.4*b.r); ro=.95; }
      if(t!=4.&&t!=5.) alb*=mix(vec3(1.),tin,.8); float su=uIslak*(.35+.65*sul); if(N.y>.6&&(t<2.5||(t>3.5&&t<5.5))){ alb*=1.-.45*uIslak; ro=mix(ro,.045,su); N=normalize(N+su*.02*vec3(c0.r-.5,0.,c0.g-.5)); } }
  #endif
  #if !defined(YERDIS)&&!defined(YAZI)&&!defined(MERDANE)&&!defined(FILM)&&!defined(CAM)&&!defined(KESIK)
    if(uz<60.){ vec3 q=abs(N); vec2 g=q.y>.6?vW.xz:(q.x>q.z?vW.zy:vW.xy); vec4 a=texture2D(uGurultu,g*.55), b=texture2D(uGurultu,g*2.9+.3); float k=1.-smoothstep(25.,60.,uz); alb*=1.+k*(.13*(a.r-.5)+.05*(b.g-.5)); ro=clamp(ro*(1.+k*.35*(a.r-.45))+k*.05*b.b,.05,1.); }
  #endif
  float aoK=ao*ao*.35+ao*.65; vec3 dif=alb*(1.-me); vec3 f0=mix(vec3(.04),alb,me); float nv=max(dot(N,V),.02);
  #ifdef HOL
    vec3 E=isik(vW+N*.35,N);
  #else
    vec3 E=isik(vW,N);
  #endif
  vec3 c=dif*E*aoK; vec3 R=reflect(-V,N); vec2 b=brdfY(ro,nv); float so=clamp(pow(nv+ao,exp2(-12.*ro-1.))-1.+ao,0.,1.);
  vec3 er=yansima(vW,R,ro);
  #ifdef HOL
    vec3 ep=isik(vW+R*.8,R)*.95; float yer=clamp(.5+.55*dot(E,vec3(.36)),.55,1.2); er=mix(er*yer,ep,smoothstep(.35,.85,ro));
  #endif
  vec3 spc=er*(f0*b.x+b.y)*so; c+=spc;
  #ifdef HOL
    if(uFen>.001){ float fl=dot(E,vec3(.333)), kr=uFen*(1.-smoothstep(.10,.85,fl)); c+=(dif+f0*.30)*kr*max(dot(N,normalize(V+vec3(0.,.42,0.))),0.)*1.7/(1.+uz*uz*.22)*(.45+.55*ao); }
  #endif
  #if defined(DIS)||defined(STD)
    { float nl=dot(N,uGun); float g=1.;
      #ifdef USE_SHADOWMAP
        if(nl>0.) g=getShadowMask();
      #endif
      nl=max(nl,0.); vec3 H=normalize(uGun+V); float nh=max(dot(N,H),0.), a2=max(ro*ro,.012); a2*=a2; float d=nh*nh*(a2-1.)+1.; float D=min(a2/(3.14159*d*d),40.); vec3 F=f0+(1.-f0)*pow(1.-max(dot(H,V),0.),5.); float vis=.25/mix(nl*nv*4.+.05,1.,ro); c+=(dif+F*D*vis)*uGunR*nl*g*mix(1.,ao,.35); }
  #endif
  #ifdef DIS
    { vec3 lm=texture2D(uLmb,(vW.xz-uLmbK.xy)*uLmbK.z).rgb; lm=lm*lm*uLmbK.w*(1.-smoothstep(3.5,9.5,vW.y)); c+=(dif*(.30+.70*max(N.y,0.)+.35*(1.-abs(N.y)))+f0*.25*(1.-ro))*lm*aoK;
      vec3 fl=uFarP-vW; float fd=length(fl); fl/=max(fd,.01); vec3 yn=vec3(-uFarY.z,0.,uFarY.x); vec3 md=-fl; float ya=dot(md,yn), du=md.y-uFarY.y, on=dot(md,uFarY); float ko=on>0.?smoothstep(.62,.10,abs(ya))*smoothstep(.16,.02,abs(du)):0.; c+=(dif+f0*(1.-ro)*.6)*uFarR*ko*(max(dot(N,fl),0.)+.34*max(N.y,0.))/(1.+fd*fd*.0016)*smoothstep(110.,45.,fd);
      #if !defined(YAZI)&&!defined(YERDIS)
        vec3 kc=abs(vR.rgb-vec3(.168,.262,.320)); if(uGece>.02&&max(kc.r,max(kc.g,kc.b))<.03&&abs(N.y)<.4){ vec2 hc=floor(vec2((abs(N.x)>.5?vW.z:vW.x)/2.6,vW.y/3.5)); float hh=hs(hc+.5); c+=step(.52,hh)*uGece*mix(vec3(1.,.78,.46),vec3(.72,.86,1.),step(.82,hh))*(.5+.5*hh); }
        #ifndef ARAC
        em*=.12+.88*uGece;
        #endif
      #endif
    }
  #endif
  #ifdef YAZI
    if(em<0.) c=texture2D(uAtlas,vU).rgb*1.15+spc; 
  #else
    c+=alb*em*4.2;
  #endif
  #ifdef CAM
    { float fr=pow(1.-nv,4.); al=clamp(al+fr*.55,0.,.95); c=alb*E*al*.9+spc*1.6; }
  #endif
  #if defined(FILM)&&defined(SAYDAM)
    { float fr=pow(1.-nv,3.); al=clamp(al+fr*.45,0.,.92); c=alb*E*al*.85+spc*1.5; }
  #endif
  #ifdef VUR
    c=mix(c,uVur.rgb*(.55+.45*sin(uZ*5.)),uVur.a*(.35+.65*pow(1.-nv,1.5)));
  #endif
  float si=1.-exp(-max(uz-uSis.y*0.,0.)*uSis.x); c=mix(c,uSisR,si*uSis.y);
  #ifdef SAYDAMU
    al*=uSaydam;
  #endif
  gl_FragColor=vec4(c*uPoz,al);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
export function ortamKur(tip) { // her sahnenin paylaşılan düzgünleri
  const u = { uEnv: { value: null }, uEnvM: { value: 7 }, uKA: { value: new V3(-50, 0, -25) }, uKB: { value: new V3(50, 10, 25) }, uKC: { value: new V3(0, 3, 0) }, uKutulu: { value: 0 }, uSisR: { value: new THREE.Color(.7, .75, .8) }, uSis: { value: new THREE.Vector2(.0016, .6) }, uPoz: { value: 1 } };
  if (tip === 'HOL') Object.assign(u, { uFen: { value: 0 }, uProb: { value: null }, uPA: { value: new V3() }, uPB: { value: new V3() }, uPN: { value: new V3() }, uPS: { value: 1 } }); else Object.assign(u, { uAmb: { value: Array.from({ length: 6 }, () => new V3(.5, .5, .5)) }, uGun: { value: new V3(.4, .8, .4).normalize() }, uGunR: { value: new V3(2, 1.9, 1.7) } }); if (tip === 'DIS') Object.assign(u, { uLmb: { value: null }, uLmbK: { value: new THREE.Vector4(0, 0, 0, 0) }, uFarP: { value: new V3() }, uFarY: { value: new V3(1, 0, 0) }, uFarR: { value: new V3() }, uGece: { value: 0 }, uIslak: { value: 0 } });
  return { tip, u, mal: new Map() };
}
export function malzeme(O, tip, ek = {}) { // tip: o c k t z(çizgi) zemin merdane film filmc
  const key = tip + (ek.ad || ''); if (!ek.taze && O.mal.has(key)) return O.mal.get(key); const d = { [O.tip]: 1 }, gun = O.tip !== 'HOL';
  const U = gun ? Object.assign(THREE.UniformsUtils.clone(THREE.UniformsLib.lights), {}) : {}; Object.assign(U, O.u, { uZ: ORTAK.uZ, uGurultu: ORTAK.uGurultu }, ek.u || {}); const o = {};
  if (tip === 't') { d.YAZI = 1; U.uAtlas = ORTAK.uAtlas; } if (tip === 'c') { d.CAM = 1; Object.assign(o, { transparent: true, depthWrite: false, premultipliedAlpha: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, side: THREE.DoubleSide }); } if (tip === 'k') { d.KESIK = 1; o.side = THREE.DoubleSide; o.alphaToCoverage = true; }
  if (tip === 'y') d.YERDIS = 1; if (tip === 'z') { d.ZEMIN = 1; d.CIZGI = 1; d.KAYDIR = '0.00004'; } if (tip === 'zemin') d.ZEMIN = 1; if (tip === 'merdane') { d.MERDANE = 1; U.uFaz = ORTAK.uFaz; } if (tip === 'film' || tip === 'filmc') { d.FILM = 1; U.uFilm = ORTAK.uFilm; U.uKay = ek.kay || { value: 0 }; o.side = THREE.DoubleSide; if (tip === 'filmc') { d.SAYDAM = 1; Object.assign(o, { transparent: true, depthWrite: false, premultipliedAlpha: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor }); } }
  if (ek.vur) { d.VUR = 1; U.uVur = ek.vur; } if (ek.saydam) { d.SAYDAMU = 1; U.uSaydam = ek.saydam; o.transparent = true; } Object.assign(d, ek.d || {});
  const m = new THREE.ShaderMaterial({ uniforms: U, vertexShader: KOSE, fragmentShader: PARCA, defines: d, lights: gun, ...o, ...(ek.o || {}) }); m.name = O.tip + '_' + key; if (!ek.taze) O.mal.set(key, m); return m;
}
/* panorama (kodlu webp) -> pürüze göre bulanıklaşan küp */
export function kupYap(rend, pano, { kod = 0, olcek = 1, n = 256, kirp = 60 } = {}) { // kod 1: ^.25 kodlu, 0: sRGB doku
  const rt = new THREE.WebGLCubeRenderTarget(n, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, colorSpace: THREE.NoColorSpace }); const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthTest: false, uniforms: { t: { value: pano }, k: { value: kod }, s: { value: olcek }, q: { value: kirp } }, vertexShader: 'varying vec3 d; void main(){ d=(modelMatrix*vec4(position,0.)).xyz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: `uniform sampler2D t; uniform float k,s,q; varying vec3 d; void main(){ vec3 v=normalize(d); vec2 u=vec2(atan(v.z,v.x)*.15915494+.5, asin(clamp(v.y,-1.,1.))*.31830989+.5); vec3 c=textureLod(t,u,0.).rgb; if(k>.5){ c*=c; c*=c; } gl_FragColor=vec4(min(c*s,vec3(q)),1.); }` });
  const sc = new THREE.Scene(), me = new THREE.Mesh(new THREE.BoxGeometry(2, 2, 2), m); sc.add(me); const cc = new THREE.CubeCamera(.1, 10, rt), tm = rend.toneMapping, cs = rend.outputColorSpace; rend.toneMapping = THREE.NoToneMapping; cc.update(rend, sc); rend.toneMapping = tm; me.geometry.dispose(); m.dispose(); return rt;
}
