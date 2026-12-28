// VOICE BARS: a loud waveform rushes in and closes up into the logo; the logo speaks and its bars become the name
import B from './brand.js';
import {
  W,
  H,
  cl,
  P,
  L,
  oC,
  iC,
  ioC,
  back,
  rr,
  line,
  NAME,
  TAG,
  ADDR,
  run,
  ioS,
  hash,
  mix,
  BLUE,
  TINT,
  PALE,
  logo,
  letters,
  card,
} from './common.js';

const S = {},
  INK = B.ink;
const LS = 1024,
  logoC = document.createElement('canvas');
logoC.width = logoC.height = LS;
logo(logoC.getContext('2d'), LS / 2, LS / 2, LS);
const PITCH = 34,
  BW = 18,
  NC = 11; // px between bars, bar width, bars that make up the logo
function stage(c) {
  const r = c.createRadialGradient(W / 2, H * 0.46, 0, W / 2, H / 2, 1200);
  r.addColorStop(0, '#ffffff');
  r.addColorStop(0.5, mix('#ffffff', BLUE, 0.022));
  r.addColorStop(1, mix('#ffffff', BLUE, 0.09));
  c.fillStyle = r;
  c.fillRect(0, 0, W, H);
}
// how loud bar i is at time t, 0..1. d = distance from the middle in bars
function voice(i, t) {
  const a = 0.5 + 0.5 * Math.sin(i * 0.55 - t * 13),
    b = 0.5 + 0.5 * Math.sin(i * 0.23 + t * 8.2 + 1),
    n = hash(i, Math.floor(t * 11)),
    n2 = hash(i, Math.floor(t * 11) + 1),
    k = ioS((t * 11) % 1);
  return cl(0.08 + 0.62 * a * b + 0.42 * L(n, n2, k) * (0.35 + 0.65 * b));
}
function bar(c, x, cy, w, h, col) {
  h = Math.max(h, w);
  c.fillStyle = col;
  rr(c, x - w / 2, cy - h / 2, w, h, w / 2);
  c.fill();
}
const tone = (k) => (k < 0.5 ? mix(BLUE, TINT, k * 2) : mix(TINT, PALE, k * 2 - 1));
// the logo cut into upright bars. open 0 = the plain logo, 1 = separate bars. amp(j) stretches bar j
function speak(c, cx, cy, s, open, amp, sh, mk = 1) {
  if (open <= 0.004) {
    logo(c, cx, cy, s, sh);
    return;
  }
  const p = s / NC,
    src = LS / NC;
  for (let j = 0; j < NC; j++) {
    const x = cx - s / 2 + (j + 0.5) * p,
      w = p * (1 - 0.52 * open) + 0.6 * (1 - open),
      h = s * amp(j);
    c.save();
    rr(c, x - w / 2, cy - h / 2, w, h, (w / 2) * cl(open * 2.2));
    c.clip();
    const z = w / p;
    c.drawImage(logoC, j * src + (src * (1 - z)) / 2, 0, src * z, LS, x - w / 2, cy - h / 2, w, h);
    if (mk < 1) {
      c.globalAlpha = 1 - mk;
      c.fillStyle = BLUE;
      c.fillRect(x - w / 2 - 1, cy - h / 2 - 1, w + 2, h + 2);
    }
    c.restore();
  }
}
S.intro = (c, t) => {
  stage(c);
  const cy = H / 2,
    s = 330,
    T = 1.12; // T = the bars land
  const n = 29;
  for (let i = -n; i <= n; i++) {
    const d = Math.abs(i),
      q = iC(P(t, 0.42 + (n - d) * 0.004, T - 0.02 - (n - d) * 0.0015));
    if (q >= 0.98 && d > 5) continue;
    if (t > T - 0.02) break;
    const ph = voice(i, t + 0.4),
      env = 0.35 + 0.65 * Math.exp(-(((d - 9 - 14 * Math.sin(t * 4.2)) / 13) ** 2));
    const h0 = ph * env * 860 + BW,
      tgt = (cl(i, -5, 5) * s) / NC,
      x = W / 2 + L(i * PITCH, tgt, q),
      h = d <= 5 ? L(h0, s, ioS(q)) : L(h0, 0, ioS(P(q, 0.05, 0.8)));
    bar(c, x, cy, L(BW, (s / NC) * 0.5, q) * (d <= 5 ? 1 : 1 - P(q, 0.75, 1)), h, tone(L(d / n, 0, q)));
  }
  // ring of sound leaving the logo
  if (t > T - 0.02)
    for (let i = 6; i <= n; i++)
      for (const sd of [-1, 1]) {
        const u = t - T - (i - 6) * 0.012,
          a = u > 0 ? Math.exp(-u * 7) * Math.min(1, u * 30) : 0,
          hh = a * (0.35 + 0.65 * hash(i, 3)) * 330 * (1 - (i - 6) / 34);
        const k = P(u, 0.0, 0.05) * (1 - P(u, 0.18, 0.42));
        if (k > 0.02) bar(c, W / 2 + sd * i * PITCH, cy, BW * k, hh, tone(i / n));
      }
  if (t > T - 0.02) {
    const u = t - T + 0.02,
      op = 1 - ioC(P(u, 0.06, 0.66)),
      A = Math.exp(-u * 3.6);
    speak(
      c,
      W / 2,
      cy,
      s,
      op,
      (j) => 1 + P(u, 0, 0.09) * A * 0.62 * Math.sin(u * 17 - Math.abs(j - 5) * 0.75) * (1 - ioS(P(u, 0.2, 0.58))),
      0.22 * P(u, 0.55, 1),
      ioS(P(u, 0, 0.08)),
    );
  }
};
S.outro = (c, t) => {
  stage(c);
  const k = card(),
    fs = k.fs,
    s1 = k.S,
    Y = H / 2 - 88,
    m = ioC(P(t, 0.86, 1.46));
  const s = L(340, s1, m),
    cx = L(W / 2, k.tx, m),
    cy = L(H / 2, Y, m),
    edge = cx + s / 2;
  const F0 = 1.5,
    F1 = 2.35,
    f = ioS(P(t, F0, F1)),
    end = k.x + k.w + 14; // the front that turns bars into letters
  // left-hand bars go out, then back into the logo
  const n = 27,
    go = oC(P(t, -0.05, 0.42)),
    inn = iC(P(t, 0.72, 1.06));
  for (let i = 1; i <= n; i++) {
    const kx = go * 1.15 - (i / n) * 0.75;
    const vis = cl(kx * 4) * (1 - inn);
    if (vis <= 0) continue;
    const h = voice(i + 3, t) * (1 - (i / n) * 0.55) * 700 * vis;
    bar(c, cx - s / 2 - 10 - (i - 0.2) * PITCH * (1 - inn * 0.98), cy, BW * cl(vis * 3), h, tone(i / n));
  }
  // right-hand bars: first across the screen, then drawn in to the length of the name, then pushed out letter by letter
  const span = L(n * PITCH, k.w, ioC(P(t, 0.8, 1.42))),
    nb = n;
  const x0 = edge + L(24, 46, m) + (k.w + 20) * f,
    x1 = edge + L(24, 46, m) + span;
  for (let i = 0; i < nb; i++) {
    const kx = go * 1.15 - (i / n) * 0.75,
      x = edge + L(24, 46, m) + ((i + 0.4) / nb) * span;
    const gone = P(x0 + 16 - x, 0, 26);
    const vis = cl(kx * 4) * (1 - gone);
    if (vis <= 0) continue;
    const loud = L(700 * (1 - (i / n) * 0.55), 300, m);
    bar(c, x, cy, L(BW, 13, m) * cl(vis * 2), voice(i + 3, t) * loud * vis, tone((i / n) * (1 - 0.4 * m)));
  }
  // letters: each starts as one tall bar and opens out
  const lt = letters(fs),
    base = Y + fs * 0.34,
    mid = Y + 2;
  for (const l of lt) {
    const c0 = k.x + l.x + l.w / 2,
      tt = F0 + ((F1 - F0) * Math.acos(1 - 2 * cl((l.x + l.w * 0.35) / (k.w + 20)))) / Math.PI,
      p = P(t, tt, tt + 0.34);
    if (p <= 0) continue;
    const sx = L(0.1, 1, back(oC(p), 0.6)),
      sy = L(1.75, 1, back(oC(p), 1.2));
    c.save();
    c.translate(c0, mid);
    c.scale(sx, sy);
    c.font = NAME(fs);
    c.fillStyle = mix(BLUE, INK, ioS(P(p, 0.35, 1)));
    c.fillText(l.ch, -l.w / 2 + -0, base - mid);
    c.restore();
  }
  const op = 1 - ioC(P(t, 0.62, 1.3)),
    A = 1 - ioS(P(t, 0.7, 1.12));
  speak(c, cx, cy, s, op * 0.95, (j) => 1 + A * 0.5 * (voice(j + 2, t) * 1.5 - 0.55), 0.2 * P(t, 1.3, 1.7));
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, 2.5, 3.1), INK, TAG(62));
  line(c, B.address, W / 2, H / 2 + 226, 44, P(t, 2.75, 3.35), B.link, ADDR(44));
};
run(S);
