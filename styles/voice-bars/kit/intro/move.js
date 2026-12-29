// Voice bars move like speech, then close up into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 15;
export default { len: 1.15, draw(c, t) {
  const inn = oC(P(t, 0, .25)), m = ioC(P(t, .52, .86)), f = o4(P(t, .8, 1.12)); if (f < 1) { c.globalAlpha = 1 - P(f, .5, 1); for (let i = 0; i < N; i++) { const u = i - 7, env = Math.exp(-((u / 5.2) ** 2)), v = 26 + 118 * env * (.45 + .55 * Math.abs(Math.sin(t * 9 + i * 1.3) * Math.cos(t * 5.5 - i * .7))), x = L(u * 22, u * S / N, m), w = L(11, S / N + .8, m), h = L(v * inn, S * .96, m); c.fillStyle = mix(i % 2 ? C.sky : C.mid, C.a, m); box(c, x - w / 2, -h / 2, w, h, L(5.5, 1, m)); c.fill(); } c.globalAlpha = 1; }
  if (f > 0) { c.globalAlpha = Math.min(1, f * 2); logo(c, S * L(.96, 1, f)); c.globalAlpha = 1; }
} };
