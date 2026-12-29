// Tiny glowing chips light up in the shape of the logo, then melt into flat colour.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 15;
export default { len: 1.1, draw(c, t) {
  const melt = ioS(P(t, .72, 1.05)), q = S / N; c.save(); c.scale(L(.86, 1, oC(P(t, 0, .5))), L(.86, 1, oC(P(t, 0, .5)))); c.globalAlpha = P(t, 0, .12); tile(c, S, C.dark); c.save(); box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip();
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const k = what((x + .5) / N * 64, (y + .5) / N * 64); if (!k) continue; const d = .06 + (x + y) / N * .24 + rnd(x + y * N) * .1, on = P(t, d, d + .14), fl = 1 - P(t, d + .1, d + .4), z = q * L(.62, 1.04, melt), col = k == 2 ? '#ffffff' : C.a;
    c.save(); c.translate((x + .5) * q - S / 2, (y + .5) * q - S / 2); c.fillStyle = mix(mix(C.dark, col, on * (k == 2 ? .95 : .55 + .45 * melt)), '#ffffff', on * fl * .6); shade(c, col, on * 8 * (1 - melt)); box(c, -z / 2, -z / 2, z, z, L(2.5, 0, melt)); c.fill(); c.restore(); }
  c.restore(); c.globalAlpha = ioS(P(t, .84, 1.1)); logo(c, S); c.restore();
} };
