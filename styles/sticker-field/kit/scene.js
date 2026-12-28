// Sticker Field: the logo pulls back into a huge field of small 3D stickers, then only the logo is left.
// To use your own objects, change the two lists. Each name is one picture strip in stickers/.
import B from './brand.js';
import { W, H, cl, P, L, oQ, ioC, ioS, back, logo, shade, lock, name, line, TAG, ADDR, grain, run } from './common.js';
const NEAR = ['video_camera', 'bulb', 'mic', 'envelope', 'magnifier', 'bubble', 'rocket', 'clapper', 'headphones', 'paper_plane', 'megaphone', 'trophy']; // round the logo, seen up close
const REST = ['cactus', 'gift', 'telly', 'donut', 'globe', 'pencil', 'camera', 'star3', 'sneaker', 'lamp', 'calendar', 'boat', 'icecream', 'laptop', 'key', 'ball', 'mug', 'film_reel', 'flower', 'padlock', 'bars', 'umbrella', 'clock', 'mushroom', 'gamepad', 'books', 'pin', 'lighthouse', 'coin', 'avocado', 'scissors', 'cloud', 'notebook', 'palette', 'phone', 'heart3', 'bell', 'dice'];
const COLS = 13, ROWS = 9, GX = 236, GY = 204, BOX = 232, SMALL = 116; // grid, spacing, sticker box and logo size when the zoom is 1
const IM = {}, F = [];
const chance = (a, b) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
async function load() {
  const near = [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [1, -1], [-1, 1], [-2, 0], [2, 0], [-2, -1], [2, 1]]; let seen = 0, off = 0;
  for (let r = -(ROWS >> 1); r <= ROWS >> 1; r++) for (let c = -(COLS >> 1); c <= COLS >> 1; c++) {
    if (!r && !c) continue; const n = near.findIndex(v => v[0] == c && v[1] == r);
    F.push({ c, r, n: n >= 0 ? NEAR[n] : REST[(Math.abs(c) < 5 && Math.abs(r) < 3 ? seen++ : 7 + 5 * off++) % REST.length] /* no repeats in the part you see */, d: Math.hypot(c * GX, r * GY) / GX, a: chance(c, r), b: chance(r + 9, c - 4) });
  }
  await Promise.all([...NEAR, ...REST].map(async n => { IM[n] = await createImageBitmap(await (await fetch(`stickers/${n}.webp`)).blob()); }));
}
function bg(c) { const r = c.createRadialGradient(W / 2, H * .45, 0, W / 2, H / 2, 1200); r.addColorStop(0, shade(B.tile, .97)); r.addColorStop(1, shade(B.tile, .86)); c.fillStyle = r; c.fillRect(0, 0, W, H); }
// one sticker. yaw -1 to 1 turns it left or right: each strip holds 17 pictures of the object turning
function sticker(c, n, x, y, s, yaw, rot, a = 1) {
  if (s < 4 || a <= 0 || x < -s * .6 || x > W + s * .6 || y < -s * .6 || y > H + s * .6) return;
  const im = IM[n], h = im.height, k = cl(yaw, -1, 1) * 8 + 8, i = Math.min(15, Math.floor(k)), f = k - i;
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = a; c.imageSmoothingQuality = 'high';
  c.shadowColor = 'rgba(28,48,96,.26)'; c.shadowBlur = s * .07; c.shadowOffsetY = s * .045; c.drawImage(im, i * h, 0, h, h, -s / 2, -s / 2, s, s); c.shadowColor = 'transparent';
  if (f > .02) { c.globalAlpha = a * f; c.drawImage(im, (i + 1) * h, 0, h, h, -s / 2, -s / 2, s, s); } c.restore();
}
// the camera: zoom z, field point (px, py) in the middle, tilt leans the far rows away, roll turns it, e spreads the field
function put(f, o) {
  const e = o.e || 1, x = (f.c * GX * e - o.px) * o.z, y = (f.r * GY * e - o.py) * o.z, cr = Math.cos(o.roll), sr = Math.sin(o.roll), X = x * cr - y * sr, Y = x * sr + y * cr;
  const k = 1500 / Math.max(300, 1500 - Y * Math.sin(o.tilt)); return [W / 2 + X * k, H / 2 + Y * Math.cos(o.tilt) * k, k * o.z];
}
const wave = (d, t, t0) => { const p = P(t, t0 + d / 9, t0 + d / 9 + .36); return Math.sin(Math.PI * p) * (1 - p * .35); }; // a hop that runs outwards from the logo

function intro(c, t) {
  bg(c); const p = ioC(P(t, -.12, .8)), fly = P(t, 1.26, 1.74), z = Math.exp(L(Math.log(4.1), 0, p)) * (1 - .05 * ioS(P(t, .7, 1.4)));
  const o = { z, px: 0, py: 0, tilt: L(.62, 0, p), roll: L(-.2, 0, p), e: 1 + 9 * fly ** 2.6 };
  if (fly < 1) for (const f of F) {
    const [x, y, k] = put(f, o), w = wave(f.d, t, .62);
    sticker(c, f.n, x, y - w * 26 * k, BOX * k * (1 + .34 * w) * (1 + 1.5 * fly ** 2), .62 * Math.sin(t * 2.6 + f.a * 6.3) + .3 * w - (1 - p) * .5, (f.b - .5) * .24 + .12 * w, 1 - P(fly, .86, 1));
  }
  const s = L(SMALL * z * (1 + .16 * wave(0, t, .62)), 330, ioC(P(t, 1.3, 1.78))) * (1 + .07 * Math.sin(Math.PI * P(t, 1.7, 1.98)));
  logo(c, W / 2, H / 2, s, { sh: .26, rot: o.roll }); grain(c, 0, .03);
}
function outro(c, t) {
  bg(c); const k = lock(200, 176, 46), S = k.S, fs = k.fs, Y = H / 2 - 88, m = ioC(P(t, 2.02, 2.62));
  const p = ioC(P(t, -.3, .92)), o = { z: Math.exp(L(Math.log(2.1), 0, p)), px: L(-520, 0, p), py: L(-250, 0, p), tilt: L(.5, 0, p), roll: L(.17, 0, p) }, [lx, ly, lk] = put({ c: 0, r: 0 }, o);
  let taken = 0; // every sticker is pulled behind the logo, nearest first, and the logo grows as it takes them
  for (const f of back2front) {
    const t0 = .98 + f.d * .052 + f.a * .1, q = P(t, t0, t0 + .42); if (q >= 1) { taken++; continue; }
    const [x, y, kk] = put(f, o), u = q < .25 ? -.09 * Math.sin(Math.PI * q / .25) : ((q - .25) / .75) ** 2.4, w = wave(f.d, t, .5), a = u * 1.1 * (f.a > .5 ? 1 : -1) * (1 - u), dx = x - lx, dy = y - ly, ca = Math.cos(a), sa = Math.sin(a);
    sticker(c, f.n, lx + (dx * ca - dy * sa) * (1 - u), ly + (dx * sa + dy * ca) * (1 - u) - w * 20, BOX * kk * (1 + .26 * w) * L(1, .42, cl(u)), .62 * Math.sin(t * 2.6 + f.a * 6.3) - 1.2 * u * (f.a - .5), (f.b - .5) * .24 + u * (f.b - .5) * 4);
  }
  const pop = .13 * Math.sin(Math.PI * P(t, 1.86, 2.16)), s = L(L(SMALL * lk, 300, ioS(taken / F.length)) * (1 + pop), S, m);
  const np = P(t, 2.18, 3.05); if (np > 0) name(c, k.x + (1 - m) * (W / 2 - k.tx), Y + fs * .34, fs, np, B.ink, { x: L(lx, k.tx, m), y: L(ly, Y, m), s });
  logo(c, L(lx, k.tx, m), L(ly, Y, m), s, { sh: .24, rot: o.roll });
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, 2.95, 3.55), B.ink, TAG(62)); line(c, B.address, W / 2, H / 2 + 226, 44, P(t, 3.2, 3.8), B.link, ADDR(44)); grain(c, 0, .03);
}
let back2front = [];
run({ intro, outro }, { load: async () => { await load(); back2front = [...F].sort((a, b) => b.d - a.d); }, blur: (n, t) => n == 'intro' ? (t > 1.25 && t < 1.78 ? 24 : t < .8 ? 14 : 6) : t > .95 && t < 2 ? 28 : t < .95 ? 12 : 6 });
