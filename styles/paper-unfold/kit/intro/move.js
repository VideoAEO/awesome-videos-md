// A folded sheet opens twice and shows the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const h = 75; // half the size of the logo
const part = (c, x, y, w, hh, col, dark = 0) => { c.save(); box(c, -h, -h, S, S, corner(S)); c.clip(); c.beginPath(); c.rect(x, y, w, hh); c.clip(); if (col) { c.fillStyle = col; c.fillRect(-h, -h, S, S); } else logo(c, S); if (dark > 0) { c.fillStyle = `rgba(0,0,30,${dark})`; c.fillRect(-h, -h, S, S); } c.restore(); };
export default { len: 1.05, draw(c, t) {
  const inn = back(P(t, 0, .25), 1.3), a = ioS(P(t, .22, .55)), b = ioS(P(t, .58, .93)); c.rotate(-.16 * (1 - ioS(P(t, .3, 1)))); c.scale(inn, inn); c.translate(-h / 2 * (1 - a), h / 2 * (1 - b));
  if (b > 0) { // the second fold: the back swings down and the logo is inside
    const k = Math.cos(Math.PI * b); part(c, -h, -h, S, h, '', .3 * Math.max(0, k)); c.save(); c.scale(1, Math.max(.004, Math.abs(k))); if (k > 0) part(c, -h, -h, S, h, C.sky, .25 * (1 - k)); else part(c, -h, 0, S, h, '', .3 * (1 + k)); c.restore();
  } else { // the first fold: a quarter opens into a half
    const k = Math.cos(Math.PI * a); part(c, 0, -h, h, h, C.sky); c.save(); c.scale(Math.max(.004, Math.abs(k)), 1); if (k > 0) part(c, 0, -h, h, h, C.pale, .2 * (1 - k)); else part(c, -h, -h, h, h, C.sky, .25 * (1 + k)); c.restore();
  }
} };
