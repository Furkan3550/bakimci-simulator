/* Araç fiziği: 6 serbestlik dereceli gövde, 4 yaylı teker, birleşik kayma, dönen tekerler, 7 ileri çift kavrama.
   Eksenler: x sol, y yukarı, z ileri. Saf modül (THREE'siz): node ile sınanabilir. */
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, yumusa = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const AR = { m: 1460, Ix: 1950, Iy: 2150, Iz: 540, h0: .46, zf: 1.46, zr: -1.06, xf: .795, xr: .785, Rf: .345, Rr: .36 };
const g_ = 9.81, L = AR.zf - AR.zr, Wf = AR.m * g_ * -AR.zr / L / 2, Wr = AR.m * g_ * AR.zf / L / 2;
export const ORAN = [0, 3.75, 2.42, 1.74, 1.33, 1.06, .87, .73], SONO = 4.15, KESICI = 8200;
const TRK = [[0, 160], [900, 230], [1800, 390], [2600, 470], [3600, 500], [5200, 510], [6400, 490], [7400, 445], [8200, 390], [9000, 0]];
export const tork = r => { for (let i = 1; i < TRK.length; i++) if (r < TRK[i][0]) { const [a, x] = TRK[i - 1], [b, y] = TRK[i]; return x + (y - x) * (r - a) / (b - a); } return 0; };
const YAN = 1.46; // yanal tutuş payı: şehirde kolay dönsün
const MF = (s, B, C) => Math.sin(C * Math.atan(B * s)); // s=1 tepe: B=tan(pi/2/C)
const Cf = 1.36, Cr = 1.30, Bf = Math.tan(Math.PI / 2 / Cf), Br = Math.tan(Math.PI / 2 / Cr);
export const YUZEY = { asfalt: [1.50, 0], beton: [1.46, 0], kaldirim: [1.36, 0], ahsap: [1.0, 60], cim: [.74, 420], kum: [.60, 900], su: [.4, 2600] };
export class Fizik {
  constructor(zem) {
    this.zem = zem; this.p = [0, AR.h0, 0]; this.v = [0, 0, 0]; this.q = [0, 0, 0, 1]; this.w = [0, 0, 0]; this.dirA = 0; this.dirG = 0; this.gaz = 0; this.fren = 0; this.rpm = 900; this.vites = 1; this.gecis = 0; this.kay = 0; this.hiz = 0; this.vf = 0; this.beta = 0; this.yer = 4; this.islak = 0; this.ivme = [0, 0]; this.geri = false; this.tcs = 0; this.drift = 0; this.darbe = 0;
    this.tek = [[AR.xf, AR.zf, 1], [-AR.xf, AR.zf, 1], [AR.xr, AR.zr, 0], [-AR.xr, AR.zr, 0]].map(([x, z, on]) => ({ x, z, on: !!on, R: on ? AR.Rf : AR.Rr, k: on ? 43000 : 60000, c: on ? 3300 : 4500, s0: 0, kmp: .07, once: .07, om: 0, a: 0, yuk: 3500, s: 0, sx: 0, sy: 0, yer: true, ky: 0, tur: 'asfalt', cg: 0, cs: 0, uz: AR.h0, st: 0 })); for (const t of this.tek) t.s0 = (t.on ? Wf : Wr) / t.k, t.kmp = t.once = t.s0;
  }
  koy(x, y, z, a) { this.p = [x, y + AR.h0, z]; this.v = [0, 0, 0]; this.w = [0, 0, 0]; this.q = [0, Math.sin(a / 2), 0, Math.cos(a / 2)]; this.vites = 1; this.rpm = 900; this.gaz = this.fren = this.dirG = this.dirA = 0; for (const t of this.tek) { t.om = 0; t.kmp = t.once = t.s0; t.ky = y; } }
  eks() { const [x, y, z, w] = this.q; return [1 - 2 * (y * y + z * z), 2 * (x * y + w * z), 2 * (x * z - w * y), 2 * (x * y - w * z), 1 - 2 * (x * x + z * z), 2 * (y * z + w * x), 2 * (x * z + w * y), 2 * (y * z - w * x), 1 - 2 * (x * x + y * y)]; } // sol, yukarı, ileri
  /* g: {gaz:-1..1 (eksi: fren/geri), dir:-1..1 (+ sol), el, tus: klavye mi} */
  adim(dt, g) {
    if (!(dt > 1e-5)) return; dt = Math.min(dt, .05); const T = this.tek, p = this.p, v = this.v, w = this.w; let E = this.eks(); const vf = v[0] * E[6] + v[1] * E[7] + v[2] * E[8], vs = v[0] * E[0] + v[1] * E[1] + v[2] * E[2], hz = Math.hypot(vf, vs), avf = Math.abs(vf);
    // pedallar
    let ig = 0, ib = 0; if (g.gaz > .02) { if (vf < -1.2) ib = g.gaz; else { ig = g.gaz; this.geri = false; } } else if (g.gaz < -.02) { if (vf > .8 && !this.geri) ib = -g.gaz; else { this.geri = true; ig = -g.gaz; } } if (vf > 3) this.geri = false; const yak = (a, b, h) => a + clamp(b - a, -h * dt, h * dt); this.gaz = yak(this.gaz, ig, ig > this.gaz ? 7 : 14); this.fren = yak(this.fren, ib, ib > this.fren ? 9 : 16);
    // direksiyon: girdi ön lastiğin kayma açısını ister; kaster etkisiyle tekerler kayma yönüne döner (kontra)
    const hd = clamp(g.dir, -1, 1), ay = Math.sign(hd) !== Math.sign(this.dirG) && hd ? 12 : Math.abs(hd) < Math.abs(this.dirG) ? 8 : 7.4 - 2.8 * yumusa(12, 50, hz); this.dirG = g.tus === false ? this.dirG + (hd - this.dirG) * (1 - Math.exp(-14 * dt)) : yak(this.dirG, hd, ay);
    const wy = w[0] * E[3] + w[1] * E[4] + w[2] * E[5], bf = Math.atan2(vs + wy * AR.zf, Math.max(avf, 2)) * Math.sign(vf || 1), kk = vf > 0 ? .86 * yumusa(4, 13, hz) : 0, geo = Math.atan(L * 21 / Math.max(hz * hz, 26)), sp = .166 * (1 - .25 * this.islak); let hed = this.dirG * (sp * 1.06 + (1 - kk) * geo + (1 - yumusa(4, 18, hz)) * .20) + kk * bf * (1 + .0 * hd); hed = clamp(hed, -.74, .74); this.dirA += clamp(hed - this.dirA, -7.5 * dt, 7.5 * dt);
    this.beta = hz > 3 && vf > 0 ? Math.atan2(vs, vf) : 0; const kayiyor = Math.abs(this.beta) > .16; this.drift = kayiyor ? Math.min(1, this.drift + dt * 3) : Math.max(0, this.drift - dt * 2.2);
    // vites
    this.gecis = Math.max(0, this.gecis - dt); const omS = (T[2].om + T[3].om) / 2, omY = Math.max(Math.abs(omS), 0), rv = o => omY * 9.549 * o * SONO; if (this.geri) { this.vites = 1; } else if (this.gecis <= 0 && this.yer > 1) { const gercek = Math.max(avf / AR.Rr, 0) * 9.549 * SONO; const r = rv(ORAN[this.vites]); if (this.vites < 7 && r > KESICI - 250 && gercek * ORAN[this.vites] > 5200 + (kayiyor ? 1600 : 0)) { this.vites++; this.gecis = .10; this.vitesY = 1; this.vitesN = (this.vitesN || 0) + 1; } else if (this.vites > 1) { const alt = gercek * ORAN[this.vites - 1]; const es = this.fren > .3 ? 6200 : this.gaz > .6 ? 5300 : 2900; if (alt < es && r < (this.gaz > .6 ? 4300 : this.fren > .3 ? 4600 : 2100)) { this.vites--; this.gecis = .09; this.vitesY = -1; this.vitesN = (this.vitesN || 0) + 1; } } }
    const G = (this.geri ? -3.4 : ORAN[this.vites]) * SONO, deb = Math.abs(omS * G) * 9.549, kalk = (this.gaz > .1 ? 2300 + 2600 * this.gaz : 900); const hr = clamp(Math.max(deb, deb < kalk && avf < 9 ? kalk : 900), 850, KESICI + 120); this.rpm += (hr - this.rpm) * (1 - Math.exp(-dt * (this.gecis > 0 ? 30 : 20))); const kes = this.rpm > KESICI || (this.geri && avf > 11) ? 0 : 1;
    // çekiş denetimi: patinajı sınırla, kayarken serbest bırak
    const sR = Math.max(T[2].sx, T[3].sx), izin = 1.25 + this.drift * 3.2 + (g.el ? 3 : 0); this.tcs = clamp(1 - (sR - izin) * .9, .12, 1); const motT = (this.gecis > 0 ? .15 : 1) * kes * this.gaz * tork(Math.max(this.rpm, 1500)) * this.tcs - (this.gaz < .04 ? 38 + this.rpm * .0085 : 0) * (avf > 1.5 ? 1 : 0) * (this.geri ? 0 : 1);
    // yer örnekleri
    for (const t of T) { const x = p[0] + E[0] * t.x + E[6] * t.z, z = p[2] + E[2] * t.x + E[8] * t.z, y = p[1] + E[1] * t.x + E[7] * t.z; t.wx = x; t.wz = z; const h = this.zem.h(x, z, y - .35); t.hd = h; t.tur = this.zem.tur(x, z); }
    this.gevsek = .27 * this.drift * this.gaz * yumusa(4, 9, hz) * (1 - yumusa(.50, .80, Math.abs(this.beta))); const N = Math.max(2, Math.ceil(dt / .0040)), h = dt / N; let kay = 0, ax0 = v[0], az0 = v[2]; const islak = 1 - this.islak * .24, hp = Math.hypot;
    for (let n = 0; n < N; n++) {
      if (n) E = this.eks(); const [lx, ly, lz, ux, uy, uz, fx, fy, fz] = E; let Fx = 0, Fy = -AR.m * g_, Fz = 0, Tx = 0, Ty = 0, Tz = 0, yer = 0; const V2 = v[0] * v[0] + v[1] * v[1] + v[2] * v[2], V = Math.sqrt(V2); const sr = .40 * V; Fx -= v[0] * sr; Fy -= v[1] * sr; Fz -= v[2] * sr;
      const fren = this.fren * 1; const drv = motT * G; const lsd = clamp((T[2].om - T[3].om) * 260, -900, 900);
      for (let i = 0; i < 4; i++) {
        const t = T[i], rx = lx * t.x + fx * t.z, ry = ly * t.x + fy * t.z, rz = lz * t.x + fz * t.z; t.ky += (t.hd - t.ky) * (1 - Math.exp(-h * (t.hd > t.ky ? 80 : 50))); const uzk = (p[1] + ry - t.ky) / Math.max(uy, .3); t.once = t.kmp; t.kmp = clamp(t.s0 + AR.h0 - uzk, 0, .24); t.uz = uzk; t.yer = t.kmp > 0 && uy > .1; const Iw = t.on ? 1.5 : 1.8 + .045 * G * G; const tT = (t.on ? .13 : .37) * drv - (i === 2 ? lsd : i === 3 ? -lsd : 0) * .5, bT = fren * (t.on ? 2700 : 1450) + (g.el && !t.on ? 3600 : 0);
        if (!t.yer) { t.yuk = 0; t.s = t.sx = t.sy = 0; t.om += h * tT / Iw; t.om -= Math.sign(t.om) * Math.min(Math.abs(t.om), h * (bT + 3) / Iw); continue; } yer++;
        const vy = clamp((t.kmp - t.once) / h, -4, 4); let Y = t.kmp * t.k + vy * t.c * (vy < 0 ? 1.25 : .85) + (t.kmp > .15 ? (t.kmp - .15) * 240000 : 0); t._y = clamp(Y, 0, 30000);
        // yer hızı
        const cy = uzk * .62 + .02, qx = rx - ux * cy, qy = ry - uy * cy, qz = rz - uz * cy, px = v[0] + w[1] * rz - w[2] * ry, pz = v[2] + w[0] * ry - w[1] * rx; const st = t.on ? this.dirA : 0, c = Math.cos(st), s = Math.sin(st); let ax = fx * c + lx * s, az = fz * c + lz * s; const l = hp(ax, az) || 1; ax /= l; az /= l; const bx = az, bz = -ax; /* b: teker solu */ const vl = px * ax + pz * az, vq = px * bx + pz * bz; const YZ = YUZEY[t.tur] || YUZEY.beton; const Fn = t.yuk = Math.max(0, t._y + (t.arb || 0)); let mu = YZ[0] * (t.tur === 'asfalt' || t.tur === 'beton' || t.tur === 'kaldirim' ? islak : 1); mu *= clamp(1.10 - .10 * Fn / (t.on ? Wf : Wr), .72, 1.12); if (!t.on) mu *= (1 - this.gevsek) * (g.el && V > 3 ? .76 : 1);
        const pay = Math.max(Math.abs(vl), 2.2), kx = .105, ky = .150 * (t.on ? 1 : .94); const sx = (t.om * t.R - vl) / pay / kx, sy = -vq / pay / ky; const S = hp(sx, sy); const M = mu * Fn, F = S > 1e-4 ? M * (t.on ? MF(S, Bf, Cf) : MF(S, Br, Cr)) / S : M * (t.on ? Bf * Cf : Br * Cr); let Fl = F * sx, Fq = F * sy * (t.on ? YAN : YAN - (YAN - 1.25) * Math.max(this.drift, g.el ? .9 : 0)); const yv = Math.min(1, V / 1.2); if (V < 1.2 && this.gaz < .05) { Fl = Fl * yv - vl * 3200 * (1 - yv) * (bT > 0 || !this.gaz ? 1 : .2); Fq = Fq * yv - vq * 3200 * (1 - yv); }
        t.sx = Math.abs(sx) * Math.sign(sx * (this.geri ? -1 : 1)); t.sy = Math.abs(sy); t.s = S; const kd = Math.max(0, S - 1.15) * Math.min(1, V / 4 + Math.abs(t.om * t.R) / 8); t.kay = kd; if (kd > kay) kay = kd;
        // teker dönüşü (yarı örtük)
        const dF = F * t.R / pay / kx; let om = t.om + h * (tT - Fl * t.R) / (Iw + h * dF * t.R); const kf = h * bT / (Iw + h * dF * t.R); const abs_ = !(g.el && !t.on) && sx < -1.15 && V > 3; om = Math.abs(om) <= kf ? 0 : om - Math.sign(om) * kf * (abs_ ? .15 : 1); if (abs_ && om * vl > 0 && Math.abs(om * t.R) < Math.abs(vl) * .82) om = vl * .86 / t.R; t.om = om;
        Fl -= Math.sign(vl) * Math.min(Math.abs(vl) * 300, 40 + YZ[1]); const X = ax * Fl + bx * Fq, Z = az * Fl + bz * Fq; Fx += X; Fz += Z; Fy += Fn; Tx += ry * Fn * 0 - rz * Fn + qy * Z; Ty += qz * X - qx * Z; Tz += rx * Fn - qy * X; t.cg = Fl; t.cs = Fq; if (n === N - 1) t.a += 0;
      }
      for (const [a, b, k] of [[0, 1, 24000], [2, 3, 15000]]) { const A = T[a], B = T[b], d = (A.kmp - B.kmp) * k; A.arb = A.yer ? d : 0; B.arb = B.yer ? -d : 0; }
      if (yer) { const df = 1.05 * V2; Fx -= ux * df; Fy -= uy * df; Fz -= uz * df; // yere basma + dengeleyici
        const wyy = w[0] * ux + w[1] * uy + w[2] * uz; const b = this.beta, fazla = Math.max(0, Math.abs(b) - .62); let M = 0; if (vf > 1.5 && !g.el && this.drift < .5) { const ist = this.dirG * Math.min(vf * .46, 21 / Math.max(vf, 5)); M += clamp((ist - wyy) * 5200, -7800, 7800) * yumusa(1.5, 5, vf) * (yer / 4) * Math.abs(this.dirG); } if (vf > 5) { M += Math.sign(b) * fazla * 9000; M -= wyy * (420 + 9 * V2 * .06 + 1500 * fazla); } Tx += ux * M; Ty += uy * M; Tz += uz * M; }
      else { // havada düz tut
        Tx -= w[0] * 700; Tz -= w[2] * 700; Tx += -uz * -1500 * .5; Tz += -ux * 1500 * .5; }
      for (let i = 0; i < 3; i++) v[i] += h * [Fx, Fy, Fz][i] / AR.m; const a = (Tx * lx + Ty * ly + Tz * lz) / AR.Ix, b = (Tx * ux + Ty * uy + Tz * uz) / AR.Iy, c = (Tx * fx + Ty * fy + Tz * fz) / AR.Iz, sn = Math.exp(-h * (yer ? .55 : .2)); w[0] = (w[0] + h * (lx * a + ux * b + fx * c)) * sn; w[1] = (w[1] + h * (ly * a + uy * b + fy * c)) * sn; w[2] = (w[2] + h * (lz * a + uz * b + fz * c)) * sn;
      if (uy < .5) { w[0] += h * uz * 0 + h * -uz * -9 * 0; const cx = uz * -1, cz = ux; w[0] += h * 8 * cx * -1 * -1; w[2] += h * 8 * cz * 1; }
      p[0] += h * v[0]; p[1] += h * v[1]; p[2] += h * v[2]; const q = this.q, [x, y, z, k] = q, o = .5 * h; q[0] += o * (w[0] * k + w[1] * z - w[2] * y); q[1] += o * (w[1] * k + w[2] * x - w[0] * z); q[2] += o * (w[2] * k + w[0] * y - w[1] * x); q[3] += o * (-w[0] * x - w[1] * y - w[2] * z); const ql = 1 / hp(q[0], q[1], q[2], q[3]); q[0] *= ql; q[1] *= ql; q[2] *= ql; q[3] *= ql; this.yer = yer;
    }
    for (const t of T) t.a = (t.a + t.om * dt) % 6283.18530718; this.kay = kay; E = this.eks(); this.E = E; this.vf = v[0] * E[6] + v[1] * E[7] + v[2] * E[8]; this.hiz = hp(v[0], v[2]); const iv = [(v[0] - ax0) / dt, (v[2] - az0) / dt], k = 1 - Math.exp(-dt * 9); this.ivme[0] += (iv[0] * E[6] + iv[1] * E[8] - this.ivme[0]) * k; this.ivme[1] += (iv[0] * E[0] + iv[1] * E[2] - this.ivme[1]) * k;
  }
}
