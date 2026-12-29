// A short curving chain of icon tiles snaps together into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const CO = ['white', 'sky', 'navy', 'mid', 'white', 'deep'];
export default { len: 1.1, draw(c, t) {
  const inn = oC(P(t, 0, .4)); for (let i = 6; i >= 0; i--) { const g = i ? ioC(P(t, .42 + (6 - i) * .035, .78 + (6 - i) * .035)) : 0, u = (i * .62 - .2) * inn + t * .7, r = L(L(300, 128, inn), 0, i ? g : 1), a = -.6 + u; if (i && g >= 1) continue; const z = L(76, 90, g); c.save(); c.globalAlpha = P(t, 0, .14); c.translate(Math.cos(a) * r * 1.05, Math.sin(a) * r * .9); c.rotate((a * .5 - .8) * (1 - g) * (i ? 1 : 0)); if (i) { shade(c, 'rgba(5,5,20,.4)', 18, 8); const k = CO[i - 1]; tile(c, z, C[k]); shade(c, 'transparent'); icon(c, i, z * .55, k == 'white' ? C.a : '#fff'); } else logo(c, L(90 * back(inn, 1), S, ioC(P(t, .7, 1.06)))); c.restore(); }
} };
