// Little stickers pop up round the logo, then drop away and leave it.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const V = [[-1.12, -.62], [-.42, -1.08], [.5, -1.1], [1.2, -.55], [1.3, .35], [.72, 1.05], [-.2, 1.16], [-1.0, .72]], CO = ['#ffc233', '#ff6b5e', '#2fc98b', '#9a6bff', '#ff8ac2', '#33b8ff', '#ffc233', '#2fc98b'];
export default { len: 1.2, draw(c, t) {
  V.forEach(([x, y], i) => { const a = back(P(t, .12 + i * .035, .36 + i * .035), 2), g = iC(P(t, .74 + i * .02, 1.02 + i * .02)), s = 66 * a * (1 - g); if (s < 1) return; c.save(); c.translate(x * 118 * (1 - .8 * g), y * 104 * (1 - .8 * g)); c.rotate((rnd(i) - .5) * .7 + g * 1.5); shade(c, 'rgba(5,5,20,.35)', 12, 5); c.fillStyle = '#fff'; box(c, -s / 2, -s / 2, s, s, s * .34); c.fill(); shade(c, 'transparent'); c.fillStyle = CO[i]; const q = s * .84; box(c, -q / 2, -q / 2, q, q, q * .32); c.fill(); icon(c, i, s * .5, '#fff'); c.restore(); });
  const p = back(P(t, 0, .26), 1.5), b = ioC(P(t, .8, 1.18)); logo(c, L(104 * p, S, b));
} };
