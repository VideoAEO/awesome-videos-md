// Small balls fly together and settle into the logo.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const N = 11, D = []; 
export default { len: 1.05, draw(c, t) {
  if (!D.length) for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const k = what((x + .5) / N * 64, (y + .5) / N * 64); if (k) { const i = x + y * N, a = rnd(i) * TAU, r = 90 + 90 * rnd(i + 200); D.push({ k, i, x: (x + .5) * S / N - S / 2, y: (y + .5) * S / N - S / 2, X: Math.cos(a) * r, Y: Math.sin(a) * r, r: 4 + 9 * rnd(i + 77) }); } }
  const f = ioS(P(t, .83, 1.05)); c.save(); if (f > 0) { box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip(); }
  for (const d of D) { const g = P(t, .16 + rnd(d.i + 5) * .2, .62 + rnd(d.i + 5) * .2), e = ioC(g), s = back(P(t, rnd(d.i + 9) * .14, .2 + rnd(d.i + 9) * .14), 2), r = L(d.r * s, S / N * .56, e), a = .5 * (1 - e), x = L(d.X, d.x, e), y = L(d.Y, d.y, e); if (r <= .3) continue;
    const X = x * Math.cos(a) - y * Math.sin(a), Y = x * Math.sin(a) + y * Math.cos(a), col = d.k == 2 ? '#ffffff' : [C.a, C.mid, C.sky][d.i % 3], g2 = c.createRadialGradient(X - r * .35, Y - r * .4, 0, X, Y, r); g2.addColorStop(0, mix(mix(col, '#ffffff', .6), d.k == 2 ? '#ffffff' : C.a, e)); g2.addColorStop(1, mix(d.k == 2 ? C.pale : col, d.k == 2 ? '#ffffff' : C.a, e)); c.fillStyle = g2; c.beginPath(); c.arc(X, Y, r, 0, TAU); c.fill(); }
  c.restore(); c.globalAlpha = f; logo(c, S); c.globalAlpha = 1;
} };
