// PEN LINE: one line flies in, loops, writes the mark without lifting, then its ink floods out into the tile
import B from './brand.js';
import {
  W,
  H,
  cl,
  P,
  L,
  oC,
  ioC,
  rr,
  line,
  NAME,
  TAG,
  ADDR,
  run,
  ioS,
  mix,
  BLUE,
  TINT,
  shade,
  logo,
  letters,
  card,
  parts,
  lineWidth,
  fillMark,
  outline,
} from './common.js';

const S = {},
  INK = B.ink;
// what the pen writes: one route, or several strokes with the pen lifted in between
const U = 64,
  PW = B.lines.length ? B.width : 3,
  RTS = B.lines.length ? (B.pen && B.pen.length ? [B.pen] : B.lines) : outline(),
  RT0 = RTS[0][0],
  x0 = RT0[0],
  yb = RT0[1];
// the flight before the mark, in logo units. The mark is 64 units, the screen about 370 wide at the end
const FLY = {
  in: [
    [-215, 20],
    [-150, -30],
    [-70, -42],
    [5, -25],
    [52, 22],
    [38, 78],
    [-14, 92],
    [-46, 52],
    [-14, 4],
    [58, -24],
    [128, -14],
    [164, 16],
    [150, 42],
    [112, 50],
    [80, 50],
  ],
  out: [
    [225, -60],
    [165, 18],
    [95, 74],
    [10, 98],
    [-80, 84],
    [-122, 30],
    [-96, -26],
    [-34, -34],
    [-6, 4],
    [-34, 44],
    [-76, 30],
    [-62, -22],
    [10, -52],
    [96, -44],
    [142, -8],
    [136, 34],
    [106, 49],
    [80, 50],
  ],
};
function build(f) {
  const p = [...f.map((a) => [a[0] - 51 + x0, a[1] - 50 + yb]), RT0],
    q = [];
  const cr = (a, b, c, d, t) => 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3);
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[Math.max(0, i - 1)],
      b = p[i],
      c = p[i + 1],
      d = i == p.length - 2 ? [2 * c[0] - b[0], c[1]] : p[i + 2];
    for (let k = 0; k < 28; k++) q.push([cr(a[0], b[0], c[0], d[0], k / 28), cr(a[1], b[1], c[1], d[1], k / 28)]);
  }
  // even out the spacing, then iron the curve so the loop has no corners
  let e = [q[0]],
    need = 5;
  for (let i = 1, left = need; i < q.length; i++) {
    let a = q[i - 1],
      l = Math.hypot(q[i][0] - a[0], q[i][1] - a[1]);
    while (l >= left) {
      const k = left / l;
      a = [L(a[0], q[i][0], k), L(a[1], q[i][1], k)];
      e.push(a);
      l -= left;
      left = need;
    }
    left -= l;
  }
  e.push(RT0);
  for (let n = 0; n < 34; n++)
    e = e.map((v, i) => (i < 1 || i > e.length - 6 ? v : [(e[i - 1][0] + 2 * v[0] + e[i + 1][0]) / 4, (e[i - 1][1] + 2 * v[1] + e[i + 1][1]) / 4]));
  q.length = 0;
  for (let i = 0; i < e.length - 1; i++)
    for (let k = 0; k < 4; k++)
      q.push([
        cr((e[i - 1] || e[i])[0], e[i][0], e[i + 1][0], (e[i + 2] || e[i + 1])[0], k / 4),
        cr((e[i - 1] || e[i])[1], e[i][1], e[i + 1][1], (e[i + 2] || e[i + 1])[1], k / 4),
      ]);
  const nf = q.length;
  const lift = new Set();
  RTS.forEach((r, n) => {
    if (n) lift.add(q.length);
    for (let i = 0; i < r.length - 1; i++) {
      const m = r.length > 40 ? 1 : 24;
      for (let k = 0; k < m; k++) q.push([L(r[i][0], r[i + 1][0], k / m), L(r[i][1], r[i + 1][1], k / m)]);
    }
    q.push(r[r.length - 1]);
  });
  const s = [0];
  for (let i = 1; i < q.length; i++) s.push(s[i - 1] + (lift.has(i) ? 0.001 : Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1])));
  return { q, s, lift, fl: s[nf], len: s[s.length - 1] };
}
const PATH = { in: build(FLY.in), out: build(FLY.out) };
function pos(o, d) {
  d = cl(d, 0, o.len);
  let a = 0,
    b = o.s.length - 1;
  while (b - a > 1) {
    const m = (a + b) >> 1;
    o.s[m] <= d ? (a = m) : (b = m);
  }
  const k = (d - o.s[a]) / Math.max(1e-6, o.s[b] - o.s[a]);
  return [L(o.q[a][0], o.q[b][0], k), L(o.q[a][1], o.q[b][1], k), a];
}
function trace(c, o, d0, d1) {
  const A = pos(o, d0),
    E = pos(o, d1);
  c.beginPath();
  c.moveTo(A[0], A[1]);
  for (let i = A[2] + 1; i <= E[2]; i++) o.lift.has(i) ? c.moveTo(...o.q[i]) : c.lineTo(...o.q[i]);
  c.lineTo(E[0], E[1]);
  c.stroke();
}
// the pen starts fast, slows down for the mark and stops softly. T1 = flight ends, T2 = mark finished
function travel(o, t, T1, T2) {
  const m = o.len - o.fl,
    v1 = (1.9 * m) / (T2 - T1);
  if (t < T1) {
    const v0 = (2 * o.fl) / T1 - v1;
    return v0 * t + ((v1 - v0) * t * t) / (2 * T1);
  }
  const p = P(t, T1, T2);
  return o.fl + m * (1 - (1 - p) ** 1.9);
}
const HEAD = mix(BLUE, '#ffffff', 0.5);
function ink(c, o, d0, d1, w, k, hd = 1) {
  if (d1 <= d0) return;
  c.lineCap = c.lineJoin = 'round';
  c.save();
  c.shadowColor = shade(mix(BLUE, '#000000', 0.35), 0.28 * hd);
  c.shadowBlur = 26 * k;
  c.shadowOffsetY = 16 * k;
  c.strokeStyle = BLUE;
  c.lineWidth = w;
  trace(c, o, d0, d1);
  c.restore();
  c.lineWidth = w;
  const n = 30,
    R = Math.min(130, d1 - d0);
  for (let i = 0; i < n; i++) {
    const a = d1 - R + (R * i) / n;
    c.strokeStyle = mix(BLUE, HEAD, hd * ioS((i + 1) / n));
    trace(c, o, a, Math.min(d1, a + R / n + 0.01));
  }
}
const lay = document.createElement('canvas');
lay.width = W;
lay.height = H;
const lc = lay.getContext('2d');
function stage(c) {
  const r = c.createRadialGradient(W / 2, H * 0.44, 0, W / 2, H / 2, 1250);
  r.addColorStop(0, '#ffffff');
  r.addColorStop(0.55, '#f8f8f7');
  r.addColorStop(1, '#e9ecf2');
  c.fillStyle = r;
  c.fillRect(0, 0, W, H);
}
function pen(c, t, k, T1, T2, cx, cy, s) {
  const o = PATH[k],
    TF = T2 - 0.06,
    d1 = travel(o, t + 0.1 * (1 - P(t, 0, T1)), T1, T2),
    tail = o.fl * ioS(P(t, T1 * 0.34, T2 - 0.12)) ** 1.15;
  const e = ioS(P(t, 0.0, T1 * 1.02)),
    h = pos(o, d1),
    z = L(1.75, 1, e),
    fx = L(L(h[0], U / 2, 0.45), U / 2, e),
    fy = L(L(h[1], U / 2, 0.55), U / 2, e),
    q = (s / U) * z;
  if (t < TF + 0.62) {
    const f = P(t, TF, TF + 0.46),
      pop = 1 + 0.07 * Math.sin(Math.PI * P(t, TF + 0.05, TF + 0.5));
    c.save();
    c.translate(cx, cy);
    c.scale(q * pop, q * pop);
    c.translate(-fx, -fy);
    if (f <= 0) ink(c, o, tail, d1, PW * (1 + 1.7 * (1 - ioS(P(t, T1 * 0.1, T1 * 1.08)))), 1, 1 - ioS(P(t, T2 - 0.32, TF)));
    else {
      const g1 = ioC(f),
        w = L(PW, U * 0.95, g1);
      c.save();
      if (f > 0.5) {
        c.shadowColor = shade(mix(BLUE, '#000000', 0.35), 0.22 * P(f, 0.5, 1));
        c.shadowBlur = s * 0.28;
        c.shadowOffsetY = s * 0.12;
      }
      // ink spreads out from the line and stops at the edge of the tile
      lc.setTransform(1, 0, 0, 1, 0, 0);
      lc.clearRect(0, 0, W, H);
      lc.setTransform(c.getTransform());
      lc.save();
      rr(lc, 0, 0, U, U, B.corner);
      lc.clip();
      lc.lineCap = lc.lineJoin = 'round';
      lc.strokeStyle = BLUE;
      lc.lineWidth = w;
      trace(lc, o, o.fl, o.len);
      lc.restore();
      c.setTransform(1, 0, 0, 1, 0, 0);
      c.drawImage(lay, 0, 0);
      c.restore();
      c.lineCap = c.lineJoin = 'round';
      c.strokeStyle = B.mark;
      c.lineWidth = lineWidth * oC(P(f, 0.12, 0.62));
      if (f > 0.12) trace(c, o, o.fl, o.len);
      fillMark(c, oC(P(f, 0.2, 0.7)));
    }
    c.restore();
  } else logo(c, cx, cy, s, 0.22);
  return TF;
}
// ---- the name, written with the same pen. Middle line of each letter, in parts of the font size, y up. [brush width, strokes]
const el = (x, y, a, b) => {
  const r = [];
  for (let i = 0; i <= 30; i++) {
    const k = Math.PI / 2 + (i / 30) * Math.PI * 2.06;
    r.push([x + a * Math.cos(k), y + b * Math.sin(k)]);
  }
  return r;
};
const arc = (x, y, a, b, k0, k1) => {
  const r = [];
  for (let i = 0; i <= 20; i++) {
    const k = L(k0, k1, i / 20);
    r.push([x + a * Math.cos(k), y + b * Math.sin(k)]);
  }
  return r;
};
const PI = Math.PI,
  SK = {
    V: [
      0.2,
      [
        [0.08, 0.72],
        [0.31, -0.03],
        [0.55, 0.72],
      ],
    ],
    i: [
      0.2,
      [
        [0.11, 0.56],
        [0.11, -0.03],
      ],
      [
        [0.09, 0.64],
        [0.13, 0.64],
      ],
    ],
    d: [
      0.19,
      [...arc(0.26, 0.262, 0.17, 0.215, 0.25 * PI, 1.75 * PI), [0.4, 0.1]],
      [
        [0.46, 0.76],
        [0.46, -0.04],
      ],
    ],
    e: [0.17, [[0.1, 0.285], [0.47, 0.29], ...arc(0.275, 0.262, 0.19, 0.22, 0.1 * PI, 1.8 * PI)]],
    o: [0.2, el(0.283, 0.263, 0.19, 0.21)],
    A: [
      0.19,
      [
        [0.07, -0.04],
        [0.32, 0.7],
        [0.575, -0.04],
      ],
      [
        [0.12, 0.175],
        [0.52, 0.175],
      ],
    ],
    E: [
      0.19,
      [
        [0.54, 0.6],
        [0.115, 0.6],
        [0.115, 0.06],
        [0.54, 0.06],
      ],
      [
        [0.115, 0.333],
        [0.5, 0.333],
      ],
    ],
    O: [0.21, el(0.33, 0.33, 0.225, 0.275)],
  };
const box = document.createElement('canvas');
box.width = box.height = 360;
const bx = box.getContext('2d');
function sub(a, p0, p1) {
  const T = a.reduce((s, v, i) => (i ? s + Math.hypot(v[0] - a[i - 1][0], v[1] - a[i - 1][1]) : 0), 0);
  let s = 0,
    st = false;
  bx.beginPath();
  for (let i = 1; i < a.length; i++) {
    const l = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]),
      u = cl((p0 * T - s) / l),
      v = cl((p1 * T - s) / l);
    if (v > u) {
      const f = (k) => [L(a[i - 1][0], a[i][0], k), L(a[i - 1][1], a[i][1], k)];
      if (!st) {
        bx.moveTo(...f(u));
        st = true;
      }
      bx.lineTo(...f(v));
    }
    s += l;
  }
  bx.stroke();
}
function writeName(c, x, base, fs, t, T0, T1) {
  const lt = letters(fs),
    n = lt.length,
    step = (T1 - T0) / (n + 1.2),
    ox = 60,
    oy = 270;
  lt.forEach((l, i) => {
    const a = T0 + i * step,
      D = step * 2.6;
    if (t <= a) return;
    const sk = SK[l.ch] || [
      1.1,
      [
        [0, 0.4],
        [l.w / fs, 0.3],
      ],
    ];
    c.font = NAME(fs);
    if (t > a + D * 1.5) {
      c.fillStyle = INK;
      c.fillText(l.ch, x + l.x, base);
      return;
    }
    bx.setTransform(1, 0, 0, 1, 0, 0);
    bx.globalCompositeOperation = 'source-over';
    bx.clearRect(0, 0, 360, 360);
    bx.setTransform(fs, 0, 0, -fs, ox, oy);
    bx.lineCap = bx.lineJoin = 'round';
    bx.lineWidth = sk[0];
    sk.slice(1).forEach((st, j) => {
      const p = P(t, a + j * D * 0.45, a + D * (sk.length > 2 ? 0.75 : 1) + j * D * 0.3),
        e = oC(p) * 0.35 + p * 0.65;
      if (p <= 0) return;
      bx.strokeStyle = INK;
      sub(st, 0, e);
      const tail = 0.55 * (1 - P(t, a + D * 0.8, a + D * 1.45));
      if (tail > 0.01) {
        for (let k = 0; k < 10; k++) {
          bx.strokeStyle = k < 5 ? mix(INK, BLUE, (k + 1) / 5) : mix(BLUE, HEAD, (k - 4) / 5);
          sub(st, Math.max(0, e - tail * (1 - k / 10)), e);
        }
      }
    });
    bx.setTransform(1, 0, 0, 1, 0, 0);
    bx.globalCompositeOperation = 'destination-in';
    bx.font = NAME(fs);
    bx.fillText(l.ch, ox, oy);
    c.drawImage(box, x + l.x - ox, base - oy);
  });
}
S.intro = (c, t) => {
  stage(c);
  pen(c, t, 'in', 1.0, 1.72, W / 2, H / 2, 330);
};
S.outro = (c, t) => {
  stage(c);
  const k = card(),
    fs = k.fs,
    s1 = k.S,
    Y = H / 2 - 88,
    T2 = 1.66,
    m = ioC(P(t, T2 + 0.34, T2 + 0.92));
  const N0 = T2 + 0.72;
  writeName(c, k.x, Y + fs * 0.34, fs, t, N0, N0 + 0.8);
  pen(c, t, 'out', 0.98, T2, L(W / 2, k.tx, m), L(H / 2, Y, m), L(330, s1, m));
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, N0 + 0.95, N0 + 1.55), INK, TAG(62));
  line(c, B.address, W / 2, H / 2 + 226, 44, P(t, N0 + 1.2, N0 + 1.8), B.link, ADDR(44));
};
run(S);
