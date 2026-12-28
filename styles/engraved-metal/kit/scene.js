// Engraved Metal: a light sweeps over a dark metal plate and shows the engraved logo. The metal takes on
// the brand colour and becomes the flat logo. The plate itself is filmed in Blender (plate.py). This page adds
// the background, the flat logo and the words.
import B from './brand.js';
import { W, H, P, L, oC, ioC, ioS, logo, shade, lock, name, line, TAG, ADDR, grain, run } from './common.js';
const LAST = { intro: 130, outro: 124 }; // last frame filmed in Blender. After that the logo is flat
let plate = null;
async function each(n, t) { // fetch the plate picture for this frame
  plate = null; const f = Math.round(t * 60); if (f > LAST[n]) return;
  const r = await fetch(`plate/${n}/${String(f).padStart(4, '0')}.png`); if (!r.ok) throw new Error(`plate/${n} frame ${f} is missing: run plate.py first`);
  plate = await createImageBitmap(await r.blob());
}
const night = shade(B.tile, -.94), deep = shade(B.tile, -.55);
function bg(c, light, own, x, y) { // light: how bright the lamp is behind the plate. own: the glow of the finished logo
  c.fillStyle = night; c.fillRect(0, 0, W, H);
  c.globalAlpha = .34 * light; let r = c.createRadialGradient(W * .5, H * .1, 0, W * .5, H * .3, 1250); r.addColorStop(0, '#5a6a92'); r.addColorStop(1, '#5a6a9200'); c.fillStyle = r; c.fillRect(0, 0, W, H);
  c.globalAlpha = .5 * own; r = c.createRadialGradient(x, y, 0, x, y, 760); r.addColorStop(0, deep); r.addColorStop(1, deep.replace('rgb', 'rgba').replace(')', ',0)')); c.fillStyle = r; c.fillRect(0, 0, W, H); c.globalAlpha = 1;
}
function put(c, a, x, y, s) { if (plate) c.drawImage(plate, 0, 0, W, H); if (a > 0) { c.globalAlpha = a; logo(c, x, y, s); c.globalAlpha = 1; } }

function intro(c, t) {
  const own = ioS(P(t, 1.55, 2.3)); bg(c, .35 + .65 * Math.sin(Math.PI * P(t, -.2, 1.2)), own, W / 2, H / 2);
  put(c, P(t, 2.0, 2.15), W / 2, H / 2, 330); grain(c, 0, .04);
}
function outro(c, t) {
  const k = lock(200, 176, 46), S = k.S, fs = k.fs, Y = H / 2 - 88, m = ioC(P(t, 2.08, 2.68)), x = L(W / 2, k.tx, m), y = L(H / 2, Y, m);
  bg(c, .3 + .7 * Math.sin(Math.PI * P(t, -.1, 1)), ioS(P(t, 1.5, 2.3)), x, y);
  const np = P(t, 2.24, 3.1), nx = k.x + (1 - m) * (W / 2 - k.tx);
  if (np > 0) { // the light runs over the name too
    const q = L(nx - 500, nx + k.w + 200, ioS(P(t, 2.35, 3.35))), r = c.createLinearGradient(q, 0, q + 480, 0); r.addColorStop(0, '#ffffff'); r.addColorStop(1, '#69738c'); name(c, nx, Y + fs * .34, fs, np, r, { x, y, s: L(300, S, m) });
  }
  put(c, P(t, 1.93, 2.06), x, y, L(300, S, m));
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, 3.0, 3.6), '#ffffff', TAG(62)); line(c, B.address, W / 2, H / 2 + 226, 44, P(t, 3.25, 3.85), '#ffffff', ADDR(44)); grain(c, 0, .04);
}
run({ intro, outro }, { each });
