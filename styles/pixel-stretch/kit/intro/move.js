// Chunky bars stretch in, snap together and turn into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 8, CO = ['deep', 'a', 'mid', 'a', 'sky', 'mid', 'pale', 'a'];
export default { len: 1.1, draw(c, t) {
  const h = S / N, f = P(t, .8, .84), z = P(t, .84, 1.1);
  c.save(); if (t > .62) { box(c, -S / 2, -S / 2, S, S, corner(S) * P(t, .66, .84)); c.clip(); }
  if (z == 0) for (let y = 0; y < N; y++) { const s = y % 2 ? 1 : -1, d = y * .02, a = o4(P(t, d, .3 + d)), b = ioC(P(t, .32 + d, .6 + d)), far = s * L(150, 0, a), x0 = L(Math.min(far, far - s * 140 * a) , -S / 2, b), x1 = L(Math.max(far, far - s * 140 * a), S / 2, b); c.fillStyle = mix(C[CO[y]], C.a, P(t, .56, .7)); c.globalAlpha = Math.min(1, a * 4); box(c, x0, y * h - S / 2 - .4, Math.max(1, x1 - x0), h + .8, L(6, y == 0 || y == N - 1 ? 8 : 0, b)); c.fill(); }
  const n = z < .01 ? 13 : 0, q = S / 13; c.globalAlpha = 1; if (t > .6 && n) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (what((x + .5) / n * 64, (y + .5) / n * 64) == 2 && t > .62 + (n - y) * .013) { c.fillStyle = '#fff'; c.fillRect(x * q - S / 2 - .3, y * q - S / 2 - .3, q + .6, q + .6); }
  c.restore(); if (f > 0) { const k = 1 + .06 * Math.sin(Math.PI * z); c.scale(k, k); c.globalAlpha = z > 0 ? 1 : 0; logo(c, S); c.globalAlpha = 1; }
} };
