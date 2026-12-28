import B from './brand.js';
import { W, H, cl, P, L, oC, iC, ioC, ioS, back, ring, C, drawLogo, corner, lock, name, words, run as start } from './common.js';
const TAU = Math.PI * 2;
// the water line: two long swells and one short one that all travel; crests are a little sharper than troughs
function surf(x, t, o) {
  const X = x / W;
  const a = TAU * (X * 0.85 - t * 0.62 * o.dir + o.ph),
    b = TAU * (X * 1.7 - t * 0.95 * o.dir + o.ph * 2.3),
    d = TAU * (X * 3.1 + t * 0.7 * o.dir + o.ph);
  return o.y + o.tilt * (X - 0.5) - o.amp * (Math.sin(a + 0.35 * Math.sin(a)) * 0.62 + Math.sin(b) * 0.27 + Math.sin(d) * 0.08);
}
function water(c, t, o, col) {
  c.beginPath();
  c.moveTo(-10, H + 10);
  for (let x = -10; x <= W + 12; x += 12) c.lineTo(x, surf(x, t, o));
  c.lineTo(W + 10, H + 10);
  c.closePath();
  c.fillStyle = col;
  c.fill();
}
let sd = 11;
const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
const BUB = Array.from({ length: 64 }, (_, i) => {
  return { x: 40 + ((i * 0.61803 + 0.13) % 1) * (W - 80), r: 8 + R() ** 2.6 * 62, t: (i / 64) * 1.15, v: R(), ph: R() * 7, w: 8 + R() * 18 };
}).map((b) => ({ ...b, v: 880 + b.r * 7 + b.v * 90 }));
function bubble(c, x, y, r, col, hl) {
  c.fillStyle = col;
  c.beginPath();
  c.arc(x, y, r, 0, TAU);
  c.fill();
  c.strokeStyle = hl;
  c.lineWidth = Math.max(1.6, r * 0.1);
  c.lineCap = 'round';
  c.beginPath();
  c.arc(x, y, r * 0.68, Math.PI * 1.02, Math.PI * 1.42);
  c.stroke();
  c.beginPath();
  c.arc(x, y, r * 0.68, Math.PI * 1.56, Math.PI * 1.6);
  c.stroke();
}
function bubbles(c, t, o, t0, box) {
  for (const b of BUB) {
    const u = t - t0 - b.t;
    if (u < 0) continue;
    const y = H + 70 - u * b.v,
      x = b.x + Math.sin(u * 5 + b.ph) * b.w;
    if (y < -80) continue;
    const s = surf(x, t, o),
      pop = P(s - y + b.r, -30, 110);
    if (pop >= 1) continue; // shrink away as they meet the air
    const near = box ? 1 - P(Math.max(Math.abs(x - box.x), Math.abs(y - box.y)) - box.s / 2 - b.r, -20, 60) : 0,
      k = (1 - near * (box ? box.k : 0)) * (1 - pop);
    if (k < 0.05) continue;
    bubble(c, x, y, b.r * k * back(P(u, 0, 0.25), 1.5), '#fff', C.accent);
  }
}
// drops that hang from the tile, stretch and fall
function drips(c, x, y, S, t, t0) {
  c.fillStyle = B.tile;
  [
    [-0.2, 0, 20, 1],
    [0.05, 0.07, 27, 1.1],
    [0.25, 0.17, 15, 0.9],
  ].forEach(([k, d, r, v]) => {
    const u = t - t0 - d;
    if (u < 0) return;
    const R = corner(S),
      px = x + k * S,
      e = Math.max(0, Math.abs(k * S) - (S / 2 - R)),
      b = y + S / 2 - R + Math.sqrt(R * R - e * e),
      g = P(u, 0, 0.22),
      fall = Math.max(0, u - 0.22),
      Y = b - r + g * r * 2.1 + 900 * v * fall * fall * 3.8;
    if (Y > H + 60) return;
    if (fall <= 0.05) {
      const n = 1 - P(fall, 0, 0.05);
      c.beginPath();
      c.moveTo(px - r * 1.7 * n - 0.1, b - 9);
      c.quadraticCurveTo(px - r * 0.55 * n, b, px - r * 0.7, Y);
      c.lineTo(px + r * 0.7, Y);
      c.quadraticCurveTo(px + r * 0.55 * n, b, px + r * 1.7 * n + 0.1, b - 9);
      c.fill();
    }
    c.beginPath();
    const st = 1 + Math.min(0.5, fall * 1.4);
    c.ellipse(px, Y, r / Math.sqrt(st), r * st, 0, 0, TAU);
    c.fill();
  });
}
// levels: where each layer of water stands. lag makes the pale layers arrive first and leave last
function level(t, T, lead) {
  const up = P(t - lead, T.up0, T.up1),
    dn = P(t + lead * 1.2, T.dn0, T.dn1);
  return dn > 0 ? L(-330, H + 330, ioC(dn) * 0.5 + ioS(dn) * 0.5) : L(H + T.st, -330, L(up, ioS(up), 0.6));
}
function wash(c, t, T, dir, end) {
  c.fillStyle = C.light;
  c.fillRect(0, 0, W, H);
  const mk = (lead, ph, amp) => {
    const m = P(t - lead, T.up0, T.up1),
      n = P(t + lead * 1.2, T.dn0, T.dn1);
    return {
      y: level(t, T, lead),
      amp: amp * (1 - 0.25 * n),
      dir,
      ph,
      tilt: dir * T.tilt * (n > 0 ? -Math.sin(Math.PI * n) * 0.8 : Math.sin(Math.PI * cl(m * 0.8 + 0.15))),
    };
  };
  const b = mk(0, 0.12, 150),
    layers = [
      [mk(-0.17, 0.55, 125), C.pale],
      [mk(-0.085, 0.33, 140), C.sky],
    ];
  for (const [o, col] of layers) water(c, t, o, col);
  water(c, t, b, C.accent);
  const r = P(t, T.m0, T.m1);
  if (r > 0) {
    const y = end.y + (1 - back(r, 1.15)) * 820 + 10 * Math.sin(t * 5) * (1 - P(t, T.dn0 + 0.2, T.dn1)),
      hit = T.dn0 + (T.dn1 - T.dn0) * 0.62,
      w = ring(t, hit, 2.4, 4.6),
      rot = 0.34 * Math.sin((t - T.m0) * 4.2) * (1 - ioS(P(t, T.m0 + 0.2, hit)));
    const calm = t > hit + 1.15,
      s = end.s * L(1.9, 1, ioC(P(t, T.m0 + 0.3, hit)));
    if (t > T.dn0) drips(c, W / 2, H / 2, 330, t, hit - 0.02);
    if (calm) drawLogo(c, end.x, end.y, s, {});
    else {
      const o = { rot, sx: 1 - 0.045 * w, sy: 1 + 0.055 * w };
      if (t > T.dn0 - 0.05 || B.accent) drawLogo(c, end.x, y, s, o); // the tile is the same blue as the water, so it only shows once the water drops
      bubbles(c, t, b, T.b0, { x: end.x, y, s: s * 0.85, k: 1 });
      drawLogo(c, end.x, y, s, { ...o, part: 'mark' });
    }
  } else bubbles(c, t, b, T.b0);
  return b;
}
function intro(c, t) {
  wash(c, t, { up0: -0.36, up1: 0.62, st: 260, b0: -0.12, m0: 0.34, m1: 0.98, dn0: 0.86, dn1: 1.76, tilt: 300 }, 1, { x: W / 2, y: H / 2, s: 330 });
}
function outro(c, t) {
  const fs = 176,
    S = 200,
    k = lock(S, fs, 46),
    m = ioC(P(t, 2.06, 2.72)),
    x = L(W / 2, k.tx, m),
    y = L(H / 2, H / 2 - 88, m);
  const T = { up0: -0.34, up1: 0.7, st: 240, b0: -0.06, m0: 0.44, m1: 1.1, dn0: 1.0, dn1: 1.94, tilt: 620 };
  wash(c, t, T, -1, { x, y, s: L(330, S, m) });
  name(c, k.x + x - k.tx, y + fs * 0.34, fs, P(t, 2.22, 3.14), B.ink, { x, y, s: L(330, S, m) });
  words(c, t, 3.0, false);
}

start({ intro, outro });
