// A small dot swells into a big circle, then shrinks into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: .95, draw(c, t) {
  const up = back(P(t, 0, .46), 1.1), m = ioC(P(t, .5, .95)), s = L(250 * up, S, m), r = L(s / 2, corner(S), m); c.save(); shade(c, 'rgba(5,5,20,.3)', 40 * (1 - m), 12 * (1 - m)); c.fillStyle = C.a; box(c, -s / 2, -s / 2, s, s, r); c.fill(); c.restore();
  const w = oC(P(t, .1, .42)); if (w > 0 && m < .3) { c.globalAlpha = .5 * (1 - P(m, 0, .3)); c.strokeStyle = C.pale; c.lineWidth = 6 * (1 - w); if (w < 1) { c.beginPath(); c.arc(0, 0, 125 * up * w, 0, TAU); c.stroke(); } c.globalAlpha = 1; }
  const a = P(t, .24, .5); if (a > 0) { c.globalAlpha = Math.min(1, a * 3); mark(c, L(330 * back(a, 1), S, m)); }
} };
