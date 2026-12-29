// A glowing pointer flies in, flashes and becomes the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const hand = new Path2D('M-20 -34V30L-4 15L8 41L21 35L9 10H30Z');
export default { len: 1.0, draw(c, t) {
  const p = P(t, 0, .6), e = ioS(p), a = L(-.2, 2.6, e), r = 165 * (1 - e) ** .8, x = Math.cos(a) * r, y = -Math.sin(a) * r * .8, z = 1 + 1.5 * iC(P(t, .4, .62)), l = P(t, .56, 1.0), f = P(t, .5, .6) * (1 - P(t, .6, .95));
  if (t < .62) { c.save(); c.globalAlpha = P(t, 0, .1); for (let i = 6; i >= 0; i--) { const b = L(-.2, 2.6, ioS(cl(p - i * .035))), q = 165 * (1 - ioS(cl(p - i * .035))) ** .8; c.save(); c.globalAlpha *= i ? .1 : 1; c.translate(Math.cos(b) * q, -Math.sin(b) * q * .8); c.rotate(-.5 + 1.1 * e); c.scale(z, z); shade(c, C.sky, 34); c.fillStyle = i ? C.sky : '#fff'; c.fill(hand); c.restore(); } c.restore(); }
  if (f > 0) { const g = c.createRadialGradient(0, 0, 0, 0, 0, 175); g.addColorStop(0, `rgba(255,255,255,${f})`); g.addColorStop(.35, `rgba(255,255,255,${f * .75})`); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(-175, -175, 350, 350); }
  if (l > 0) { c.rotate(-1.1 * (1 - o4(l))); logo(c, S * back(l, 1.5)); }
} };
