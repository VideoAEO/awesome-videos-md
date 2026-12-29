// Water rises inside the tile, bubbles float up, and the mark comes up with it.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.2, draw(c, t) {
  const inn = back(P(t, 0, .25), 1.3), r = ioS(P(t, .12, .95)); c.save(); c.scale(inn, inn); c.save(); shade(c, 'rgba(5,5,20,.3)', 26 * (1 - r), 8 * (1 - r)); tile(c, S, '#ffffff'); c.restore(); c.save(); box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip();
  [[C.pale, .13, 9], [C.sky, .065, 11], [C.a, 0, 9]].forEach(([q, up, am], i) => { const y = L(S / 2 + 14, -S / 2 - 26, cl(r + up * (r > 0 ? 1 : 0))); c.fillStyle = q; c.beginPath(); c.moveTo(-90, 90); for (let x = -90; x <= 90; x += 6) c.lineTo(x, y + Math.sin(x * .045 + t * (7 + i) + i * 2) * am); c.lineTo(90, 90); c.fill(); });
  for (let i = 0; i < 9; i++) { const a = P(t, .26 + i * .045, .8 + i * .045); if (a <= 0 || a >= 1) continue; c.globalAlpha = .85 * (1 - a * a); c.fillStyle = '#fff'; c.beginPath(); c.arc((rnd(i) - .5) * 118 + 5 * Math.sin(t * 9 + i), L(80, -70, a), 3 + 5 * rnd(i + 30), 0, TAU); c.fill(); }
  c.globalAlpha = 1; c.restore(); const m = back(P(t, .48, 1.12), 1.1); if (t > .48) { c.save(); box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip(); c.translate(0, S * (1 - m)); c.rotate(.5 * (1 - m)); mark(c, S); c.restore(); } c.restore();
} };
