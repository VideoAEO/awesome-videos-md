// Small petals open in a ring like a flower, then close into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.1, draw(c, t) {
  c.save(); c.scale(.8, .8); const shut = ioC(P(t, .6, .98)); for (let r = 3; r >= 0; r--) { const n = 8 + r * 3; for (let i = 0; i < n; i++) { const o = back(P(t, .04 + r * .07 + i / n * .06, .36 + r * .07 + i / n * .06), 1.3) * (1 - shut), a = i / n * TAU + r * .4 + (1 - o) * -.9 + t * .3, d = (38 + r * 36) * o, l = (46 + r * 7) * o; if (o <= .02) continue; c.save(); c.rotate(a); c.translate(d, 0); c.fillStyle = [C.pale, C.sky, C.mid, C.a][r]; c.strokeStyle = 'rgba(4,20,90,.22)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(-l * .6, 0); c.quadraticCurveTo(l * .1, -l * .62, l * .75, 0); c.quadraticCurveTo(l * .1, l * .62, -l * .6, 0); c.fill(); c.stroke(); c.restore(); } }
  c.restore(); const a = P(t, .1, .4), b = ioC(P(t, .6, 1.08)); if (a > 0) { c.rotate(-.4 * (1 - b)); logo(c, L(54 * back(a, 1.5), S, b)); }
} };
