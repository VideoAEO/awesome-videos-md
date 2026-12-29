// A grid of dots flips on until it spells the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 17;
export default { len: 1.1, draw(c, t) {
  const f = ioS(P(t, .72, 1.05)), q = S / N; c.save(); c.globalAlpha = P(t, 0, .1); if (f > 0) { box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip(); }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const k = what((x + .5) / N * 64, (y + .5) / N * 64); if (!k) continue; const d = .04 + Math.hypot(x - 8, y - 8) * .035 + rnd(x * 31 + y) * .12, g = P(t, d, d + .2), turn = Math.abs(Math.cos(Math.PI * g)), z = q * L(.8, 1.5, f) / 2; c.fillStyle = g < .5 ? '#10162b' : k == 2 ? '#fff' : C.a; c.beginPath(); c.ellipse((x + .5) * q - S / 2, (y + .5) * q - S / 2, z, z * Math.max(.08, turn), 0, 0, TAU); c.fill(); }
  c.restore(); c.globalAlpha = f; logo(c, S); c.globalAlpha = 1;
} };
