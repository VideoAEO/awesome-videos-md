// A bright ring of light spins, falls in on itself and leaves the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.05, draw(c, t) {
  const inn = P(t, 0, .3), fall = iC(P(t, .5, .84)), R = 92 * oC(inn) * (1 - fall), l = P(t, .8, 1.05);
  if (R > 1) { c.save(); c.rotate(-.35); c.globalAlpha = inn;
    for (let i = 0; i < 150; i++) { const r = R * (1.02 + .75 * rnd(i) ** 2), v = 5.5 / (r / 92 + .25), a = rnd(i + 400) * TAU + t * v + fall * 5, d = .16 + .3 * rnd(i + 900); c.strokeStyle = [C.white, C.pale, C.sky, C.mid][i % 4]; c.globalAlpha = inn * L(.9, .25, (r / R - 1) / .77); c.lineWidth = L(5, 1.6, rnd(i + 50)) * Math.max(.4, R / 92); c.beginPath(); c.ellipse(0, 0, r * 1.12, r * .94, 0, a, a + d); c.stroke(); }
    c.globalAlpha = 1; shade(c, C.sky, 40); c.fillStyle = '#04060f'; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); c.strokeStyle = C.white; c.lineWidth = 5 * Math.max(.3, R / 92); c.stroke(); c.restore(); }
  if (l > 0) { shade(c, C.sky, 60 * (1 - l)); logo(c, S * back(l, 1.6)); }
} };
