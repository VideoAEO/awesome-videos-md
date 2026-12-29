// A small search bar shrinks to a dot of light that draws the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.3, draw(c, t) {
  const inn = oC(P(t, 0, .2)), m = ioC(P(t, .22, .46)), dr = ioS(P(t, .46, 1.02)), w = L(290 * inn, 18, m), h = L(64, 18, m), p0 = at(0, 0), hx = (p0[0] - 32) * S / 64, hy = (p0[1] - 32) * S / 64, f = o4(P(t, .94, 1.28));
  if (f > 0) { c.save(); shade(c, C.sky, 40 * (1 - f)); c.globalAlpha = Math.min(1, f * 1.5); tile(c, S * L(.7, 1, f)); c.restore(); }
  if (t < .5) { c.save(); c.translate(hx * m, hy * m); c.globalAlpha = inn; shade(c, C.sky, 34); c.fillStyle = mix('#0c1330', '#ffffff', P(m, .6, 1)); c.strokeStyle = C.sky; c.lineWidth = 3.5; box(c, -w / 2, -h / 2, w, h, h / 2); c.fill(); c.stroke(); shade(c, 'transparent'); c.globalAlpha = inn * (1 - P(m, 0, .3)); c.translate(-w / 2 + 38, 0); icon(c, 3, 32, '#fff'); c.fillStyle = '#fff'; c.fillRect(30, -13, 3, 26); c.restore(); }
  if (dr > 0) { c.save(); shade(c, C.sky, 26 * (1 - f)); trace(c, S, dr); c.restore(); }
} };
