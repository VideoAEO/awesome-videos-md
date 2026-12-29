// The logo runs in pulling colour stripes, which catch up and vanish into it.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const CO = ['white', 'pale', 'sky', 'mid', 'deep'];
export default { len: 1.05, draw(c, t) {
  const e = o4(P(t, 0, .7)), x = L(700, 0, e), sq = 1 + .12 * Math.sin(Math.PI * P(t, .55, .95)) * (1 - P(t, .55, .95)), h = S * .74 / 5; // it comes in from the right-hand edge of the picture
  CO.forEach((k, i) => { const g = ioC(P(t, .34 + i * .045, .8 + i * .045)), far = L(760, x, g); if (far - x < 2) return; c.fillStyle = C[k]; const y = (i - 2.5) * h; c.beginPath(); c.roundRect(x, y - .3, far - x, h + .6, [0, h / 2, h / 2, 0]); c.fill(); });
  c.translate(x, 0); c.rotate(-.5 * (1 - e)); c.scale(sq, 2 - sq); logo(c, S);
} };
