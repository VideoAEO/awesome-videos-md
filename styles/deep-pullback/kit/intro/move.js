// The view starts inside the logo and pulls back until it is small.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: .95, draw(c, t) {
  const p = o4(P(t, 0, .9)), k = L(3.4, 1, p), rot = -.7 * (1 - p), win = L(.55, 1, oC(P(t, 0, .22))); c.save(); c.rotate(rot);
  for (let i = 3; i > 0; i--) { const z = S * (1 + i * .27 * ioS(P(t, 0, .3)) * (1 - ioC(P(t, .32, .92 - i * .04)))); if (z > S + .5) { c.globalAlpha = .9 * win; tile(c, z, [C.mid, C.sky, C.pale][i - 1]); } }
  c.globalAlpha = Math.min(1, t * 12); c.save(); box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip(); logo(c, S * k); c.restore(); c.restore();
} };
