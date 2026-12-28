// Deep Pullback: the view starts inside the logo and pulls back until the whole logo is there.
import B from './brand.js';
import { W, H, cl, P, L, oC, oQ, oE, iC, ioC, back, lineWidth, fullMark, rr, corner, lock, name, line, TAG, ADDR, grain, run } from './common.js';
function rgb(h) {
  const n = parseInt(h.slice(1), 16);
  return [n >> 16, (n >> 8) & 255, n & 255];
}
const mix = (k, to = 255) =>
  '#' +
  rgb(B.tile)
    .map((v) =>
      Math.round(L(v, to, k))
        .toString(16)
        .padStart(2, '0'),
    )
    .join('');
const RINGS = [
  [1.34, mix(0.33)],
  [1.82, mix(0.56)],
  [2.5, mix(0.73)],
  [3.5, mix(0.86)],
  [4.9, mix(0.93)],
]; // size, colour
const START = [32, 25.4]; // where the view begins, in the logo's 64 box: a spot of tile colour right next to the mark
const BLOBS = [
  [20, 30, 26, mix(0.35), 1.7, 0],
  [46, 40, 24, mix(0.3, 0), 1.3, 2],
  [34, 48, 17, mix(0.55), 2.1, 4],
  [30, 24, 20, mix(0.12, 0), 1.1, 1],
]; // soft moving light inside the tile;
function core(c, t, cx, cy, S, D) {
  // D = pull back length
  c.fillStyle = '#faf8f7';
  c.fillRect(0, 0, W, H);
  const p = P(t, 0, D),
    e = 1 - (1 - p) ** 3.4,
    z = Math.exp(L(Math.log(30), 0, e)),
    rot = L(-1.15, 0, 1 - (1 - p) ** 2.6);
  const fx = L(START[0], 32, P(e, 0.3, 0.95)),
    fy = L(START[1], 32, P(e, 0.3, 0.95)); // look at the A first, end on the middle
  const settle = P(t, D * 0.62, D + 0.25);
  const mx = cx,
    my = cy,
    s = (S * z) / 64;
  c.save();
  c.translate(mx, my);
  c.rotate(rot);
  c.scale(s, s);
  c.translate(-fx, -fy);
  for (let i = RINGS.length - 1; i >= 0; i--) {
    const col = ioC(P(t, D * 0.5 + (4 - i) * 0.035, D * 0.86 + (4 - i) * 0.05));
    const k = L(RINGS[i][0], 0.96, col),
      q = 64 * k;
    c.save();
    c.translate(32, 32);
    c.rotate((1 - col) * (i + 1) * 0.13 * (1 - p));
    c.fillStyle = RINGS[i][1];
    rr(c, -q / 2, -q / 2, q, q, corner(q));
    c.fill();
    c.restore();
  }
  // living gradient inside the tile, calms down to the flat logo blue
  const v = 1 - P(e, 0.55, 0.95);
  c.save();
  const pop = 1 + 0.05 * Math.sin(Math.PI * P(t, D * 0.9, D + 0.22));
  c.translate(32, 32);
  c.scale(pop, pop);
  c.translate(-32, -32);
  if (settle > 0.5) {
    c.shadowColor = `rgba(${rgb(mix(0.35, 0))},${0.28 * P(t, D * 0.85, D + 0.3)})`;
    c.shadowBlur = S * 0.3;
    c.shadowOffsetY = S * 0.13;
  }
  rr(c, 0, 0, 64, 64, B.corner);
  c.fillStyle = B.tile;
  c.fill();
  c.shadowColor = 'transparent';
  c.clip();
  if (v > 0) {
    BLOBS.forEach(([x, y, r, col, w, f]) => {
      const X = x + Math.sin(t * w * 2 + f) * 5,
        Y = y + Math.cos(t * w * 2.3 + f) * 5,
        G = c.createRadialGradient(X, Y, 0, X, Y, r);
      G.addColorStop(0, col);
      G.addColorStop(1, col + '00');
      c.globalAlpha = v * 0.9;
      c.fillStyle = G;
      c.fillRect(0, 0, 64, 64);
    });
    c.globalAlpha = 1;
  }
  fullMark(c);
  c.restore();
  c.restore();
  return v;
}
function intro(c, t) {
  const v = core(c, t, W / 2, H / 2, 330, 1.75);
  grain(c, t, 0.13 * v);
}
function outro(c, t) {
  const k = lock(200, 176, 46),
    { S, fs } = k,
    D = 1.75,
    m = ioC(P(t, 1.62, 2.3)),
    Y = H / 2 - 88;
  const v = core(c, t, L(W / 2, k.tx, m), L(H / 2, Y, m), L(300, S, m), D);
  const np = P(t, 1.78, 2.75);
  if (np > 0) {
    name(c, k.x + (1 - m) * (W / 2 - k.tx), L(H / 2, Y, m) + fs * 0.34, fs, np, B.ink, { x: L(W / 2, k.tx, m), y: L(H / 2, Y, m), s: L(300, S, m) });
  }
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, 2.7, 3.3), B.ink, TAG(62));
  line(c, B.address, W / 2, H / 2 + (B.tagline ? 226 : 134), 44, P(t, 2.95, 3.55), B.link, ADDR(44));
  grain(c, t, 0.13 * v);
}

run({ intro, outro });
