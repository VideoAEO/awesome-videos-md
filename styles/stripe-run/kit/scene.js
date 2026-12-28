import B from './brand.js';
import { W, H, cl, P, L, oC, iC, ioC, ioS, back, ring, C, drawLogo, corner, lock, name, words, run as start } from './common.js';
const STRIPES = [C.white, C.pale, C.sky, C.mid, C.deep];
const S = 330,
  RIB = S * 0.8,
  LW = RIB / 5; // tile size, ribbon width, one stripe
// a path is a list of points 8 px apart, built from a heading that turns smoothly
function path(lead, turnLen, h0, h1, run) {
  const st = 8,
    a = [];
  let x = 0,
    y = 0;
  const n = Math.round((lead + turnLen + run) / st);
  for (let i = 0; i <= n; i++) {
    const s = i * st,
      h = L(h0, h1, ioS(cl((s - lead) / turnLen)));
    a.push([x, y, h]);
    x += Math.cos(h) * st;
    y += Math.sin(h) * st;
  }
  const e = a[n];
  a.forEach((p) => {
    p[0] -= e[0];
    p[1] -= e[1];
  });
  a.st = st;
  a.len = n * st;
  a.t0 = lead;
  a.t1 = lead + turnLen;
  return a;
}
const at = (a, s) => {
  const q = cl(s / a.st, 0, a.length - 1.001),
    i = Math.floor(q),
    k = q - i,
    A = a[i],
    C = a[i + 1];
  return [L(A[0], C[0], k), L(A[1], C[1], k), L(A[2], C[2], k)];
};
const LOOP = path(5200, 2500, 0, -Math.PI * 2, 620),
  TURN = path(5200, 1500, Math.PI, 0, 640);
function lane(c, a, s0, s1, o) {
  c.beginPath();
  let first = 1;
  const put = (s) => {
    const p = at(a, s),
      x = p[0] - Math.sin(p[2]) * o,
      y = p[1] + Math.cos(p[2]) * o;
    first ? c.moveTo(x, y) : c.lineTo(x, y);
    first = 0;
  };
  put(s0);
  for (let s = Math.ceil(s0 / 16) * 16; s < s1; s += 16) if (s > s0) put(s);
  put(s1);
  c.stroke();
}
function ribbon(c, a, head, tail, flip) {
  const mid = (a.t0 + a.t1) / 2;
  c.lineJoin = 'round';
  const seg = (lo, hi) => {
    for (let i = 0; i < 5; i++) {
      const s0 = Math.max(tail(i), lo),
        s1 = Math.min(head, hi);
      if (s1 - s0 < 2) continue;
      c.lineCap = tail(i) > lo ? 'round' : 'butt';
      c.strokeStyle = STRIPES[flip ? 4 - i : i];
      c.lineWidth = LW + 0.8;
      lane(c, a, s0, s1, (i - 2) * LW);
    }
  };
  seg(0, mid + 4);
  const s0 = Math.max(mid + 260, tail(2) + 60);
  if (head > s0) {
    c.save();
    c.strokeStyle = 'rgba(4,8,30,.5)';
    c.lineWidth = RIB + 10;
    c.filter = 'blur(22px)';
    c.lineCap = 'butt';
    lane(c, a, s0, head, 0);
    c.restore();
  }
  seg(mid, 1e9);
}
// phase 1: five stripe ends race across the full screen
const LAG = [0.16, 0.1, 0, 0.06, 0.13];
function race(c, t, dir) {
  const h = H / 5;
  for (let i = 0; i < 5; i++) {
    const p = P(t, -0.24 + LAG[i], 0.3 + LAG[i] * 0.6),
      x = (W + h) * p ** 1.7;
    if (x <= 0) continue;
    c.fillStyle = STRIPES[i];
    c.beginPath();
    const y = i * h;
    if (dir > 0) c.roundRect(-h, y, x + h, h + 1, [0, h / 2, h / 2, 0]);
    else c.roundRect(W - x, y, x + h, h + 1, [h / 2, 0, 0, h / 2]);
    c.fill();
  }
}
function run(c, t, a, T, flip, end) {
  // T: {sw switch, stop, eat0, eat1}
  c.fillStyle = C.dark;
  c.fillRect(0, 0, W, H);
  if (t < T.sw) {
    race(c, t, flip ? -1 : 1);
    return;
  }
  const z0 = H / RIB,
    start = a.t0 - 260,
    p = P(t, T.sw - 0.02, T.stop),
    head = L(start, a.len, 1 - (1 - p) ** 1.9 * (1 - 0.25 * p));
  const tail = (i) => {
    const q = P(t, T.eat0 + LAG[i] * 0.9, T.eat1 - (0.16 - LAG[i]) * 0.35);
    return L(head - 5000, a.len + 4, q <= 0 ? 0 : ioC(q) * 0.35 + iC(q) * 0.65);
  };
  const h = at(a, head),
    dir = flip ? -1 : 1,
    q = ioC(P(t, T.sw, T.sw + 0.5)),
    r = ioS(P(t, T.sw + 0.55, T.eat1));
  const z = L(Math.exp(L(Math.log(z0), Math.log(T.z || 0.74), q)), 1, r) * end.z;
  const mid = T.mid,
    hx = h[0] - dir * (L(300, 0, Math.min(1, q * (dir < 0 ? 3.2 : 1))) + 120 * (1 - P(t, T.sw, T.sw + 0.13)) ** 1.5),
    hy = h[1];
  const fx = L(L(hx, mid[0], q * 0.75), 0, r),
    fy = L(L(hy, mid[1], q * 0.85), 0, r);
  const hit = T.eat1 - 0.03,
    kick = ring(t, hit, 3, 6);
  c.save();
  c.translate(end.x + 22 * Math.exp(-(t - hit) * 7) * (t > hit ? 1 - Math.exp(-(t - hit) * 60) : 0), end.y);
  c.scale(z, z);
  c.translate(-fx, -fy);
  if (tail(2) < head - 6) ribbon(c, a, head, tail, flip);
  const v = P(t, T.sw, T.sw + 0.25) * (1 - P(t, T.stop - 0.55, T.stop));
  const still = t > hit + 0.9;
  drawLogo(
    c,
    h[0],
    h[1],
    S,
    still ? {} : { rot: h[2], sx: 1 + 0.1 * v + 0.11 * kick, sy: 1 - 0.06 * v - 0.11 * kick, sh: `rgba(4,8,30,${0.55 * (1 - P(t, hit, hit + 0.4))})` },
  );
  c.restore();
}
function intro(c, t) {
  run(c, t, LOOP, { sw: 0.4, stop: 1.5, eat0: 0.62, eat1: 1.76, mid: [-560, -330], z: 0.7 }, false, { x: W / 2, y: H / 2, z: 1 });
}
function outro(c, t) {
  const fs = 176,
    s = 200,
    k = lock(s, fs, 46),
    m = ioC(P(t, 1.96, 2.62)),
    x = L(W / 2, k.tx, m),
    y = L(H / 2, H / 2 - 70, m);
  run(c, t, TURN, { sw: 0.4, stop: 1.42, eat0: 0.58, eat1: 1.68, mid: [-190, -330], z: 0.68 }, true, { x, y, z: L(1, s / S, m) });
  name(c, k.x + x - k.tx, y + fs * 0.34, fs, P(t, 2.12, 3.04), '#fff', { x, y, s: L(S, s, m) });
  words(c, t, 2.89, true);
}

start({ intro, outro });
