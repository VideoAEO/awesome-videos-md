import B from './brand.js';
import { W, H, cl, P, L, oC, iC, ioC, ioS, back, ring, C, mix, drawLogo, corner, lock, name, words, run as start } from './common.js';
const N = 8,
  TAU = Math.PI * 2;
// one ring of panels. Every panel is the logo tile's own shape, made huge.
// r(i) gap from the middle to the panel edge, q panel size, fold 0 = open ring, 1 = all panels stacked into one tile
function ringOf(c, r, q, rot, col, edge, fold = 0, off = 0.27) {
  const pan = (i) => {
    const a = (i / N) * TAU,
      n = (Math.round(a / (Math.PI / 2)) * Math.PI) / 2,
      th = L(a, n, fold) + rot;
    const d = L(r(i) + q / 2, 0, fold),
      o = L(q * off, 0, fold);
    c.save();
    c.rotate(th);
    c.translate(d, o);
    c.beginPath();
    c.roundRect(-q / 2, -q / 2, q, q, corner(q));
    const g = c.createLinearGradient(-q / 2, 0, -q / 2 + q * 0.55, q * 0.1);
    const s = 1 - fold;
    g.addColorStop(0, edge.hi);
    g.addColorStop(1, col);
    c.fillStyle = col;
    c.fill();
    if (s > 0) {
      c.globalAlpha = s;
      c.fillStyle = g;
      c.fill();
    }
    c.restore();
  };
  if (fold > 0.6) {
    for (let i = 0; i < N; i++) pan(i);
    return;
  }
  // each panel tucks under the next all the way round: paint wedge by wedge, changing the order where a panel is out of sight
  for (let k = 0; k < N; k++) {
    const a = (k / N) * TAU + rot;
    c.save();
    c.beginPath();
    c.moveTo(-3 * Math.cos(a), -3 * Math.sin(a));
    const R = 2600,
      e = 0.012;
    for (let j = 0; j <= 4; j++) {
      const b = a - TAU / N / 2 - e + ((TAU / N + 2 * e) * j) / 4;
      c.lineTo(Math.cos(b) * R, Math.sin(b) * R);
    }
    c.closePath();
    c.clip();
    for (let j = 1; j <= N; j++) pan((k + N / 2 + j) % N);
    c.restore();
  }
}
// colour of each ring of panels, first to last, with its lighter edge
const NAVY = [C.navy, { hi: C.deep }],
  SKY = [C.sky, { hi: C.pale }],
  PALE = [C.pale2, { hi: '#ffffff' }],
  TILE = [B.tile, { hi: mix(B.tile, '#ffffff', 0.3) }];
const LAY = [SKY, NAVY, PALE, NAVY, TILE];
// the closing part: rings follow each other in, each one shrinking away as the next covers it
function close(c, t, dir, T) {
  const v = 4.1,
    gap = 0.235,
    rot = dir * L(-2.5, 0, P(t, -0.6, T));
  for (let l = 0; l < LAY.length; l++) {
    const t0 = -0.34 + l * gap,
      last = l == LAY.length - 1;
    const r = (i) => {
      const u = t - t0 - (i / N) * 0.1;
      return u < 0 ? 3000 : last ? L(1250, 0, P(u, 0, T - t0 - 0.1) ** 0.8) : 1250 * Math.exp(-v * u);
    };
    if (t < t0) continue;
    const q = last ? 2300 : Math.max(8, 1250 * Math.exp(-v * (t - t0 - 0.05)) * 2.9);
    if (!last && q < 14) continue;
    ringOf(c, r, q, rot * (1 + 0.12 * l) + l * 0.35 * dir, LAY[l][0], LAY[l][1]);
  }
}
const TC = 1.02;
function intro(c, t) {
  c.fillStyle = C.light;
  c.fillRect(0, 0, W, H);
  c.save();
  c.translate(W / 2, H / 2);
  if (t < TC) close(c, t, 1, TC);
  else {
    const p = P(t, TC + 0.02, TC + 0.62),
      s = back(P(t, TC + 0.02, TC + 0.72), 1.25) * 330,
      done = t > TC + 0.95,
      q = 1 - oC(P(t, TC, TC + 0.95));
    drawLogo(c, 0, 0, Math.max(2, s), done ? {} : { rot: -q * 2.6, sh: `rgba(20,30,70,${0.3 * (1 - P(t, TC + 0.5, TC + 0.94))})` });
    if (p < 1) ringOf(c, (i) => 1300 * p ** 1.55, 2300, 2.2 * L(p, ioS(p), 0.4) + 4 * 0.35, B.tile, TILE[1]);
  }
  c.restore();
}
function outro(c, t) {
  c.fillStyle = C.light;
  c.fillRect(0, 0, W, H);
  const fs = 176,
    S = 200,
    k = lock(S, fs, 46),
    T2 = TC + 0.72,
    m = ioC(P(t, T2 + 0.2, T2 + 0.86)),
    x = L(W / 2, k.tx, m),
    y = L(H / 2, H / 2 - 88, m);
  name(c, k.x + x - k.tx, y + fs * 0.34, fs, P(t, T2 + 0.36, T2 + 1.28), B.ink, { x, y, s: L(330, S, m) });
  c.save();
  c.translate(x, y);
  if (t < TC) close(c, t, -1, TC);
  else {
    const p = P(t, TC, T2),
      f = L(p, ioS(p), 0.7),
      q = Math.exp(L(Math.log(2150), Math.log(330), f));
    if (p < 1) {
      const turn = -4 * 0.35 - (Math.PI * 1.5 - 4 * 0.35) * L(p, ioS(p), 0.75); // ends square, so the mark lines up with the tile
      ringOf(c, (i) => 0, q, turn, B.tile, TILE[1], ioC(P(p, 0.12, 0.98)));
      const a = P(p, 0.42, 0.9);
      if (a > 0) drawLogo(c, 0, 0, q * oC(a), { part: 'mark', rot: Math.PI * 1.5 + turn });
    } else {
      const w = ring(t, T2 - 0.02, 2.6, 6);
      const s = L(330, S, m) * (1 + 0.07 * w);
      drawLogo(c, 0, 0, s, {});
    }
  }
  c.restore();
  words(c, t, T2 + 1.15, false);
}

start({ intro, outro });
