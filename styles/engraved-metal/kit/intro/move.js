// Light sweeps over a small metal plate with the logo cut into it, then the colour comes up.
import { S, C, P, L, cl, iC, oC, o4, ioC, ioS, back, TAU, mix, box, corner, tile, shade, trace, mark, logo, what, at, rnd, icon, parts } from './intro.js';
export default { len: 1.15, draw(c, t) {
  const inn = o4(P(t, 0, .35)), sw = L(-1.3, 1.5, ioS(P(t, .08, .85))), col = ioS(P(t, .78, 1.12)); c.save(); c.globalAlpha = Math.min(1, t * 9); c.scale(L(.8, 1, inn), L(.8, 1, inn)); c.save(); shade(c, 'rgba(0,0,0,.5)', 30 * (1 - col), 10 * (1 - col)); tile(c, S, '#2b2f38'); c.restore();
  c.save(); box(c, -S / 2, -S / 2, S, S, corner(S)); c.clip(); const g = c.createLinearGradient((sw - .9) * S / 1.2, -S / 2, (sw + .5) * S / 1.2, S / 2); g.addColorStop(0, '#3a3f4a'); g.addColorStop(.45, '#8d95a3'); g.addColorStop(.56, '#ffffff'); g.addColorStop(.68, '#8d95a3'); g.addColorStop(1, '#2b2f38'); c.fillStyle = g; c.fillRect(-S / 2, -S / 2, S, S);
  c.globalAlpha *= .1; for (let y = -75; y < 75; y += 2) { c.fillStyle = rnd(y + 99) > .5 ? '#fff' : '#000'; c.fillRect(-S / 2, y, S, 1.2); } c.restore();
  c.save(); c.translate(1.6, 2); mark(c, S, 'rgba(255,255,255,.55)'); c.translate(-3, -3.6); mark(c, S, '#0b0d12'); c.translate(1.4, 1.6); mark(c, S, '#1d2027'); c.restore();
  c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 2; box(c, -S / 2 + 1, -S / 2 + 1, S - 2, S - 2, corner(S) - 1); c.stroke(); c.globalAlpha = col; logo(c, S); c.restore();
} };
