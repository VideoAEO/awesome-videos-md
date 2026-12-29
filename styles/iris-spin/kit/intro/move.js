// Eight small panels spin shut and become the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 8;
export default { len: .7, draw(c, t) {
  const p = P(t, 0, .7), e = ioC(p), q = L(70, S * .72, e), a = P(p, .72, 1); c.save(); c.globalAlpha = Math.min(1, p * 5);
  for (let i = 0; i < N; i++) { c.save(); c.rotate(i / N * TAU - 2.6 * (1 - e)); c.translate(L(150, 0, e), q * .2 * (1 - a)); tile(c, q, [C.a, C.mid, C.sky, C.mid][i % 4]); c.restore(); }
  c.restore(); c.rotate(-.5 * (1 - oC(a))); if (a > 0) logo(c, S * L(.55, 1, oC(a)));
} };
