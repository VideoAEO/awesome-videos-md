// A coloured card flips through a few icons and lands on the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const K = [['#ffc233', 3], ['#2fc98b', 1], ['#9a6bff', 2]];
export default { len: 1.2, draw(c, t) {
  const inn = back(P(t, 0, .24), 1.6), f = Math.min(3, ioS(P(t, .24, .54)) + ioS(P(t, .54, .84)) + ioS(P(t, .84, 1.17))), i = Math.floor(f + .5), a = (f - i) * Math.PI, hop = 1 + .1 * Math.sin(Math.PI * (f % 1));
  c.scale(inn * hop * Math.max(.02, Math.cos(a)), inn * hop); if (i < 3) { tile(c, S, K[i][0]); icon(c, K[i][1], 86, '#14182b'); } else logo(c, S); const d = Math.abs(Math.sin(a)); if (d > .02) { c.fillStyle = `rgba(0,0,20,${d * .28})`; box(c, -S / 2, -S / 2, S, S, corner(S)); c.fill(); }
} };
