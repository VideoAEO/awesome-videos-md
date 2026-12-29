// Small points of light circle the logo and light it up as they pass.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.2, draw(c, t) {
  const on = ioS(P(t, .72, 1.08)), out = 1 - P(t, .85, 1.2); c.save(); c.globalAlpha = P(t, 0, .2); c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 3; c.fillStyle = 'rgba(8,12,34,.6)'; box(c, -S / 2, -S / 2, S, S, corner(S)); c.fill(); c.stroke(); mark(c, S, mix('#4b5575', '#ffffff', P(t, .2, .8))); c.globalAlpha = on; c.save(); shade(c, C.sky, 50 * out); tile(c, S); c.restore(); mark(c, S); c.restore();
  for (let i = 0; i < 6; i++) { const a0 = i / 6 * TAU, sp = 5.2 + (i % 3) * .5; for (let k = 16; k >= 0; k--) { const T = t - k * .012, a = a0 + T * sp, r = L(160, 104, ioS(P(T, 0, .7))) + (i % 2) * 14, x = Math.cos(a) * r, y = Math.sin(a) * r * .8; c.globalAlpha = P(t, 0, .15) * out * (k ? .32 * (1 - k / 17) : 1); if (c.globalAlpha <= 0) continue; c.save(); if (!k) shade(c, C.sky, 26); c.fillStyle = k ? C.pale : '#fff'; c.beginPath(); c.arc(x, y, k ? 5 * (1 - k / 20) : 7, 0, TAU); c.fill(); c.restore(); } }
  c.globalAlpha = 1;
} };
