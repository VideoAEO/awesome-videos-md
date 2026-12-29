// One pen line loops once and writes the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const Q = p => { const p0 = at(0, 0), x = (p0[0] - 32) * S / 64, y = (p0[1] - 32) * S / 64, a = p * TAU * 1.05; return [L(178, x, p) + Math.sin(a) * 70 * (1 - p) ** .3 * (1 - p * p), L(-70, y, p) + (Math.cos(a) - 1) * -52 * (1 - p * p)]; };
export default { len: 1.35, draw(c, t) {
  const a = ioS(P(t, 0, .62)), z = ioS(P(t, .3, .86)), d = ioS(P(t, .56, 1.08)), f = o4(P(t, 1.0, 1.33)); if (f > 0) { c.globalAlpha = Math.min(1, f * 1.4); tile(c, S * L(.72, 1, f)); c.globalAlpha = 1; }
  if (z < 1) { c.strokeStyle = C.mid; c.lineWidth = S * .07; c.lineCap = c.lineJoin = 'round'; c.beginPath(); for (let i = 0; i <= 50; i++) { const [x, y] = Q(L(z, a, i / 50)); i ? c.lineTo(x, y) : c.moveTo(x, y); } if (a > z) c.stroke(); }
  if (d > 0) trace(c, S, d, mix(C.mid, '#ffffff', f));
} };
