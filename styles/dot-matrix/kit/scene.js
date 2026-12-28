// DOT MATRIX: a wall of flip dots ripples, spells the logo, then the dots swell and join into the real thing
import B from './brand.js';
import { W, H, cl, P, L, oC, ioC, rr, line, NAME, TAG, ADDR, grain, run, ioS, hash, mix, rgb, BLUE, TINT, PALE, shade, logo, card, lock } from './common.js';

const S = {},
  INK = B.ink;
const D = 20,
  COL = 96,
  ROW = 54,
  TN = 32; // px between dots, dots across and down, dots along one side of the logo
const BG = '#0a0c12',
  OFF = '#1a1e29';
let G = [];
function read() {
  const n = TN,
    cv = document.createElement('canvas');
  cv.width = cv.height = n * 8;
  const x = cv.getContext('2d', { willReadFrequently: true });
  logo(x, n * 4, n * 4, n * 8);
  const d = x.getImageData(0, 0, n * 8, n * 8).data;
  for (let j = 0; j < n; j++)
    for (let i = 0; i < n; i++) {
      let r = 0,
        gg = 0,
        b = 0,
        a = 0;
      for (let v = 1; v < 7; v++)
        for (let u = 1; u < 7; u++) {
          const o = ((j * 8 + v) * n * 8 + i * 8 + u) * 4,
            k = d[o + 3];
          r += d[o] * k;
          gg += d[o + 1] * k;
          b += d[o + 2] * k;
          a += k;
        }
      if (a / 36 < 128) {
        G.push(null);
        continue;
      }
      r /= a;
      gg /= a;
      b /= a;
      const lum = (r + gg + b) / 3,
        base = rgb(BLUE),
        FAR = 0.6 * Math.hypot(...base.map((v) => 255 - v)),
        far = Math.hypot(r - base[0], gg - base[1], b - base[2]);
      G.push(far > FAR ? (BLUE !== '#ffffff' && lum > 110 ? '#ffffff' : `rgb(${r | 0},${gg | 0},${b | 0})`) : BLUE);
    }
}
function back0(c) {
  c.fillStyle = BG;
  c.fillRect(0, 0, W, H);
}
// one flip dot: u 0 = dark side, 1 = lit side, in between it is turning edge-on
function dot(c, x, y, r, u, col, off = OFF, a = 1) {
  const k = Math.abs(Math.cos(Math.PI * u));
  c.globalAlpha = a;
  c.fillStyle = u > 0.5 ? col : off;
  c.beginPath();
  c.ellipse(x, y, r, Math.max(0.6, r * k), 0, 0, 7);
  c.fill();
}
const tri = (x, y) => Math.max(y * 0.72, -y * 0.42 + Math.abs(x) * 0.88); // distance that grows in triangles, like the mark
const sm = (v, a, b) => ioS(P(v, a, b));
function wallIn(i, j, t) {
  const x = ((i - COL / 2 + 0.5) * D) / 24,
    y = ((j - ROW / 2 + 0.5) * D) / 24 - 3,
    d = tri(x, y),
    w = Math.sin(d * 0.36 - t * 13 + 1.2);
  return { u: sm(w, -0.1, 0.5), col: w > 0.93 ? '#ffffff' : mix(BLUE, PALE, cl(d / 40) * 0.8) };
}
function wallOut(i, j, t) {
  const x = ((i - COL / 2 + 0.5) * D) / 960,
    y = ((j - ROW / 2 + 0.5) * D) / 960,
    d = x * 0.9 + y * 0.5,
    w = Math.sin(d * 8.5 - t * 12 + Math.sin(y * 6 + t * 3) * 0.9);
  return { u: sm(w, -0.25, 0.3), col: w > 0.9 ? '#ffffff' : mix(BLUE, TINT, 0.5 + 0.5 * Math.sin(d * 4 + t * 5)) };
}
// board: wall pattern until each dot's own switch time, then a stutter, then its place in the logo
function board(c, t, wall, T0, T1, big) {
  for (let j = 0; j < ROW; j++)
    for (let i = 0; i < COL; i++) {
      const X = (i + 0.5) * D,
        Y = H / 2 + (j - ROW / 2 + 0.5) * D,
        li = i - (COL - TN) / 2,
        lj = j - (ROW - TN) / 2,
        inL = li >= 0 && li < TN && lj >= 0 && lj < TN,
        tg = inL ? G[lj * TN + li] : null;
      const dist = (Math.hypot(i - COL / 2, (j - ROW / 2) * 1.2) * D) / 1100;
      const ts = tg ? T0 + (lj / TN) * (T1 - T0) + hash(i, j) * 0.13 : T0 - 0.1 + (1 - dist) * 0.0 + dist * 0.22 + hash(i, j) * 0.12;
      let o = wall(i, j, t),
        u,
        col = o.col,
        fade = 1;
      if (t < ts) {
        u = o.u;
      } else {
        const p = P(t, ts, ts + 0.11),
          f = wall(i, j, ts).u;
        if (tg) {
          const st = hash(j, i) < 0.35 ? P(t, ts + 0.13, ts + 0.19) * (1 - P(t, ts + 0.21, ts + 0.27)) : 0;
          u = L(f, 1, p) * (1 - st);
          col = p < 0.5 ? o.col : tg;
          if (f > 0.5 && p < 1) u = 1 - Math.sin(p * Math.PI) * 0.5;
        } else {
          u = f * (1 - p);
          fade = 1 - ioS(P(t, ts + 0.12, ts + 0.5));
        }
      }
      if (fade <= 0) continue;
      dot(c, X, Y, D * 0.4 * (tg && t > ts ? big : 1), u, col, OFF, fade);
    }
  c.globalAlpha = 1;
}
// dots grow until they touch while the true logo comes up behind them
function join(c, t, T, cx, cy, s) {
  const p = P(t, T, T + 0.34),
    k = s / (TN * D);
  if (p >= 1) {
    logo(c, cx, cy, s);
    return;
  }
  c.globalAlpha = ioS(P(p, 0.3, 0.58));
  logo(c, cx, cy, s);
  c.globalAlpha = 1;
  c.save();
  rr(c, cx - s / 2, cy - s / 2, s, s, (s * B.corner) / 64);
  c.clip();
  c.globalAlpha = 1;
  const a = 1 - P(p, 0.6, 1);
  for (let j = 0; j < TN; j++)
    for (let i = 0; i < TN; i++) {
      const q = G[j * TN + i];
      if (q) dot(c, cx + (i - TN / 2 + 0.5) * D * k, cy + (j - TN / 2 + 0.5) * D * k, D * k * L(0.4, 0.74, ioC(p)), 1, q, OFF, a);
    }
  c.restore();
  c.globalAlpha = 1;
}
function word(c, x, y, s) {
  c.font = NAME(s);
  c.letterSpacing = -0.04 * s + 'px';
  c.fillStyle = '#ffffff';
  c.fillText(B.name, x, y);
  c.letterSpacing = '0px';
}
function glow(c, cx, cy, s, a) {
  if (a <= 0) return;
  const r = c.createRadialGradient(cx, cy, s * 0.3, cx, cy, s * 2.4);
  r.addColorStop(0, `rgba(${rgb(BLUE).join()},${0.36 * a})`);
  r.addColorStop(0.35, `rgba(${rgb(BLUE).join()},${0.15 * a})`);
  r.addColorStop(0.7, `rgba(${rgb(BLUE).join()},${0.035 * a})`);
  r.addColorStop(1, `rgba(${rgb(BLUE).join()},0)`);
  c.fillStyle = r;
  c.fillRect(cx - s * 2.5, cy - s * 2.5, s * 5, s * 5);
}
S.intro = (c, t) => {
  back0(c);
  const TJ = 1.5;
  if (t < TJ) {
    board(c, t, wallIn, 0.62, 1.1, 1 + 0.0 * t);
  } else {
    const m = ioC(P(t, TJ + 0.06, TJ + 0.62)),
      pop = 1 + 0.05 * Math.sin(Math.PI * P(t, TJ, TJ + 0.3));
    const s = L(TN * D, 330, m) * pop;
    glow(c, W / 2, H / 2, s, P(t, TJ + 0.1, TJ + 0.7) * 0.8);
    join(c, t, TJ, W / 2, H / 2, s);
  }
  grain(c, t, 0.045);
};
let ND = null;
function nameDots(fs, p) {
  if (ND) return ND;
  const w = lock(0, fs, 0).w,
    cv = document.createElement('canvas');
  cv.width = Math.ceil(w / p) * 8 + 8;
  cv.height = Math.ceil((fs * 1.1) / p) * 8;
  const x = cv.getContext('2d', { willReadFrequently: true });
  x.scale(8 / p, 8 / p);
  x.font = NAME(fs);
  x.letterSpacing = -0.04 * fs + 'px';
  x.fillStyle = '#fff';
  x.fillText(B.name, 0, fs * 0.86);
  const d = x.getImageData(0, 0, cv.width, cv.height).data;
  ND = [];
  for (let j = 0; j < cv.height / 8; j++)
    for (let i = 0; i < cv.width / 8; i++) {
      let a = 0;
      for (let v = 0; v < 8; v += 2) for (let u = 0; u < 8; u += 2) a += d[((j * 8 + v) * cv.width + i * 8 + u) * 4 + 3];
      ND.push([i, j, a / 16 > 125]);
    }
  ND.rows = cv.height / 8;
  return ND;
}
S.outro = (c, t) => {
  back0(c);
  const TJ = 1.36,
    k = card(),
    fs = k.fs,
    s1 = k.S,
    Y = H / 2 - 88;
  if (t < TJ) {
    board(c, t + 0.35, wallOut, 0.93, 1.36, 1);
  }
  const p = (D * s1) / (TN * D),
    m = ioC(P(t, TJ + 0.05, TJ + 0.72)),
    nd = nameDots(fs, p),
    N0 = TJ + 0.42,
    N1 = N0 + 0.5,
    NJ = N1 + 0.17,
    base = Y + fs * 0.34,
    nj = P(t, NJ, NJ + 0.3);
  const tx = L(W / 2, k.tx, m),
    ty = L(H / 2, Y, m),
    ts1 = L(TN * D, s1, m) * (1 + 0.05 * Math.sin(Math.PI * P(t, TJ, TJ + 0.3)));
  if (t >= TJ) glow(c, tx, ty, ts1, P(t, TJ + 0.1, TJ + 0.7) * 0.8);
  if (t > N0 && nj < 1) {
    const a = 1 - P(nj, 0.5, 1);
    for (const [i, j, on] of nd) {
      const x = k.x + (i + 0.5) * p,
        y = base - fs * 0.86 + (j + 0.5) * p,
        ts = N0 + (j / nd.rows) * 0.42 + hash(i, j) * 0.14 + i * 0.0007;
      const inn = P(t, ts - 0.12, ts);
      if (inn <= 0) continue;
      let u = on ? P(t, ts, ts + 0.08) : 0;
      if (on && hash(j, i) < 0.35) u *= 1 - P(t, ts + 0.1, ts + 0.15) * (1 - P(t, ts + 0.17, ts + 0.22));
      if (!on && hash(i + 9, j) < 0.16) u = P(t, ts, ts + 0.06) * (1 - P(t, ts + 0.12, ts + 0.18));
      if (!on && u <= 0) continue;
      dot(c, x, y, p * L(0.4, 0.72, on ? ioC(nj) : 0), u, on ? '#ffffff' : TINT, OFF, on ? a : inn * (1 - P(t, NJ - 0.25, NJ)));
    }
    c.globalAlpha = 1;
  }
  if (nj > 0) {
    c.globalAlpha = ioS(P(nj, 0.2, 0.9));
    word(c, k.x, base, fs);
    c.globalAlpha = 1;
  }
  if (t >= TJ) join(c, t, TJ, tx, ty, ts1); // the logo always sits on top of the name
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, NJ + 0.12, NJ + 0.72), '#ffffff', TAG(62));
  line(c, B.address, W / 2, H / 2 + 226, 44, P(t, NJ + 0.37, NJ + 0.97), PALE, ADDR(44));
  grain(c, t, 0.045);
};
read();
run(S);
