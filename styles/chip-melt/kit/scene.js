// Chip Melt, the finish: the melted logo is already flat, so it shrinks to size on a dark page and the name follows.
import B from './brand.js';
import { W, H, P, L, cl, oC, ioC, back, lock, name, line, TAG, ADDR, grain, run, film3, logo, mix } from './common.js';
const BIG = 760, INK = mix(B.tile, '#05070f', .96);
function page(c, a, x, y) { // near black, with the brand colour glowing behind the logo
  c.save(); c.globalAlpha = a; c.fillStyle = INK; c.fillRect(0, 0, W, H); const r = c.createRadialGradient(x, y, 0, x, y, 1000); r.addColorStop(0, B.tile + '4a'); r.addColorStop(.45, B.tile + '1a'); r.addColorStop(1, B.tile + '00'); c.fillStyle = r; c.fillRect(0, 0, W, H); c.restore();
}
function intro(c, t) {
  const F = 1.48, m = ioC(P(t, F, F + .56)), s = L(BIG, 330, m) * (1 - .05 * Math.sin(Math.PI * P(t, F + .36, F + .86)) * (1 - P(t, F + .36, F + .86)));
  c.drawImage(film3, 0, 0); page(c, ioC(P(t, F - .08, F + .3)), W / 2, H / 2);
  const a = P(t, F - .1, F); if (a > 0) { c.save(); c.globalAlpha = a; logo(c, W / 2, H / 2, s, .6 * P(t, F, F + .4), B.tile); c.restore(); } grain(c, t, .05);
}
function outro(c, t) {
  const F = 1.88, S = 200, fs = 176, k = lock(S, fs, 46), Y = H / 2 - 88, m = ioC(P(t, F, F + .72)), s = L(BIG, S, m), x = L(W / 2, k.tx, ioC(P(t, F + .14, F + .8))), y = L(H / 2, Y, m), sh = x - k.tx;
  c.drawImage(film3, 0, 0); page(c, ioC(P(t, F - .08, F + .3)), W / 2, L(H / 2, Y + 60, m));
  const np = P(t, F + .46, F + 1.32); if (np > 0) name(c, k.x + sh, Y + fs * .34, fs, np, '#fff', { x, y, s });
  const a = P(t, F - .1, F); if (a > 0) { c.save(); c.globalAlpha = a; logo(c, x, y, s, .5 * P(t, F, F + .4), B.tile); c.restore(); }
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, F + 1.15, F + 1.75), '#fff', TAG(62));
  line(c, B.address, W / 2, H / 2 + 226, 44, P(t, F + 1.4, F + 2), mix(B.tile, '#ffffff', .62), ADDR(44)); grain(c, t, .05);
}
run({ intro: { draw: intro, last: 1.58 }, outro: { draw: outro, last: 1.98 } }, { contrast: 1.06, glow: .6, from: .66, size: 12 });
