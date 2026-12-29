// A pointer clicks a small play button and the button becomes the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const hand = new Path2D('M0 0V46L11 36L19 54L28 50L20 33H35Z');
export default { len: 1.15, draw(c, t) {
  const inn = back(P(t, 0, .3), 1.2), press = Math.sin(Math.PI * P(t, .56, .74)), m = ioC(P(t, .68, 1.0)), k = 1 - .1 * press, w = L(230, S, m), h = L(104, S, m), on = P(t, .62, .7), a = oC(P(t, .82, 1.15));
  c.save(); c.scale(inn * k, inn * k); c.fillStyle = mix('#ffffff', C.a, on); shade(c, 'rgba(5,5,20,.35)', 34 * (1 - m), 12 * (1 - m)); box(c, -w / 2, -h / 2, w, h, L(52, corner(S), m)); c.fill(); shade(c, 'transparent');
  c.globalAlpha = 1 - P(m, .2, .6); c.fillStyle = mix(C.a, '#ffffff', on); c.beginPath(); c.moveTo(-18, -25); c.lineTo(26, 0); c.lineTo(-18, 25); c.closePath(); c.fill(); c.globalAlpha = a; c.scale(L(.6, 1, a), L(.6, 1, a)); mark(c, S); c.restore();
  const r = P(t, .64, 1.05); if (r > 0 && r < 1) { c.save(); c.globalAlpha = .7 * (1 - r); c.strokeStyle = C.pale; c.lineWidth = 5; const z = oC(r) * 46; box(c, -w / 2 - z, -h / 2 - z, w + 2 * z, h + 2 * z, L(52, corner(S), m) + z); c.stroke(); c.restore(); }
  const g = ioS(P(t, .1, .54)), o = P(t, .84, 1.05); c.save(); c.globalAlpha = P(t, .1, .2) * (1 - o); c.translate(L(190, 46, g) + 30 * o, L(170, 16, g) + 40 * o); c.scale(1 - .12 * press, 1 - .12 * press); c.fillStyle = '#0c1020'; c.strokeStyle = '#fff'; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke(hand); c.fill(hand); c.restore();
} };
