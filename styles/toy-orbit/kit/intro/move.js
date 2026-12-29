// Small icons circle the logo, get pulled in, and the logo spins round once.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
const CO = ['#33b8ff', '#ffffff', '#ffc233', '#ff6b5e', '#ffffff'];
export default { len: 1.25, draw(c, t) {
  const inn = back(P(t, 0, .3), 1.3), pull = iC(P(t, .5, .82)), it = CO.map((q, i) => { const a = i / 5 * TAU + t * 3.4 + pull * 2.2, r = 158 * inn * (1 - pull); return { q, i, x: Math.cos(a) * r, y: Math.sin(a) * r * .5, z: Math.sin(a) }; }).sort((a, b) => a.z - b.z);
  const one = o => { const s = 60 * inn * (1 + .28 * o.z) * (1 - pull * .8); if (s < 3 || pull >= 1) return; c.save(); c.translate(o.x, o.y); shade(c, 'rgba(5,5,20,.35)', 16, 8); c.fillStyle = o.q; c.beginPath(); c.roundRect(-s / 2, -s / 2, s, s, s * .3); c.fill(); shade(c, 'transparent'); icon(c, o.i, s * .58, o.q == '#ffffff' ? C.a : '#fff'); c.restore(); };
  it.filter(o => o.z < 0).forEach(one); const sp = o4(P(t, .72, 1.22)), s = L(84 * inn, S, back(P(t, .72, 1.1), 1.4)), k = Math.cos(TAU * sp); const w = P(t, .8, 1.15); if (w > 0 && w < 1) { c.strokeStyle = C.pale; c.globalAlpha = 1 - w; c.lineWidth = 5; c.beginPath(); c.arc(0, 0, 80 + 65 * oC(w), 0, TAU); c.stroke(); c.globalAlpha = 1; }
  c.save(); c.scale(Math.abs(k) < .03 ? .03 : Math.abs(k), 1); if (k < 0) tile(c, s, C.deep); else logo(c, s); c.restore(); it.filter(o => o.z >= 0).forEach(one);
} };
