// Toy Orbit: glossy 3D icons orbit, get pulled into the middle, and the 3D logo spins out.
import * as THREE from 'three';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import B from './brand.js';
import { tint, W, H, cl, P, L, oC, oQ, oE, iC, ioC, back, lineWidth, fullMark, rr, corner, lock, name, line, TAG, ADDR, run } from './common.js';
function rgb(h) {
  const n = parseInt(h.slice(1), 16);
  return [n >> 16, (n >> 8) & 255, n & 255];
}
const mix = (k, to = 255) =>
  '#' +
  rgb(B.tile)
    .map((v) =>
      Math.round(L(v, to, k))
        .toString(16)
        .padStart(2, '0'),
    )
    .join('');
let R3;
function init3() {
  const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  r.setSize(W, H);
  r.shadowMap.enabled = true;
  r.shadowMap.type = THREE.VSMShadowMap;
  r.toneMapping = THREE.NoToneMapping;
  const sc = new THREE.Scene(),
    cam = new THREE.PerspectiveCamera(26, W / H, 0.1, 100);
  cam.position.set(0, 0, 17);
  // soft boxes for the reflections
  const es = new THREE.Scene();
  es.background = new THREE.Color(0.62, 0.7, 0.86);
  const bx = (x, y, z, w, h, i) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(i, i, i), side: 2 }));
    m.position.set(x, y, z);
    m.lookAt(0, 0, 0);
    es.add(m);
  };
  bx(0, 9, 4, 12, 5, 6);
  bx(-9, 2, 5, 3, 10, 3.2);
  bx(9, 3, 3, 2.5, 9, 4);
  bx(0, -8, 3, 14, 4, 0.7);
  bx(0, 2, -9, 14, 8, 0.9);
  const pm = new THREE.PMREMGenerator(r);
  sc.environment = pm.fromScene(es, 0.03).texture;
  sc.environmentIntensity = 0.62;
  const key = new THREE.DirectionalLight(0xffffff, 1.55);
  key.position.set(-3, 6.5, 13);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.radius = 22;
  key.shadow.blurSamples = 25;
  Object.assign(key.shadow.camera, { left: -9, right: 9, top: 6, bottom: -6, near: 1, far: 30 });
  key.shadow.bias = -0.0004;
  key.shadow.normalBias = 0.03;
  sc.add(key);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(40, 24), new THREE.ShadowMaterial({ color: mix(0.35, 0), opacity: 0.2 }));
  wall.position.z = -2.4;
  wall.receiveShadow = true;
  sc.add(wall);
  const M = (col, o = {}) => new THREE.MeshPhysicalMaterial({ color: col, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.08, ...o });
  const blue = M(B.tile, { roughness: 0.3, clearcoat: 0.4, specularIntensity: 0.5 }), // the tile. matchTile() below corrects it
    toy = M(B.tile, { roughness: 0.5, clearcoat: 0.3, clearcoatRoughness: 0.35, specularIntensity: 0.5 }), // icons: softer shine, so flat faces never flash white
    marks = (Array.isArray(B.mark) ? B.mark : [B.mark]).map((c) => M(c, { roughness: 0.32 })),
    white = M(0xffffff, { roughness: 0.32 }),
    sky = M(mix(0.45)),
    ink = M(mix(0.65, 0));
  const sh = (o) => {
    o.traverse((m) => {
      if (m.isMesh) {
        m.castShadow = true;
        m.receiveShadow = true;
      }
    });
    return o;
  };
  const cap = (a, b, rad, m) => {
    const A = new THREE.Vector3(...a),
      B = new THREE.Vector3(...b),
      d = B.clone().sub(A),
      me = new THREE.Mesh(new THREE.CapsuleGeometry(rad, d.length(), 12, 28), m);
    me.position.copy(A).addScaledVector(d, 0.5);
    me.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
    return me;
  };
  const ext = (s, d, b, m) => {
    const e = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 8, curveSegments: 32 });
    e.translate(0, 0, -d / 2);
    return new THREE.Mesh(e, m);
  };
  const rs = (w, h, q) => {
    const s = new THREE.Shape(),
      x = -w / 2,
      y = -h / 2;
    s.moveTo(x + q, y);
    s.lineTo(x + w - q, y);
    s.absarc(x + w - q, y + q, q, -Math.PI / 2, 0);
    s.lineTo(x + w, y + h - q);
    s.absarc(x + w - q, y + h - q, q, 0, Math.PI / 2);
    s.lineTo(x + q, y + h);
    s.absarc(x + q, y + h - q, q, Math.PI / 2, Math.PI);
    s.lineTo(x, y + q);
    s.absarc(x + q, y + q, q, Math.PI, 1.5 * Math.PI);
    return s;
  };
  const u = (v) => ((v - 32) / 64) * 3,
    logo = new THREE.Group();
  logo.add(ext(rs(3, 3, ((3 * B.corner) / 64) * 0.999), 0.42, 0.12, blue));
  const Z = 0.33,
    rad = ((B.width / 64) * 3) / 2; // the mark, front and back
  for (const side of [1, -1]) {
    B.lines.forEach((l, n) => {
      for (let i = 1; i < l.length; i++) logo.add(cap([u(l[i - 1][0]), -u(l[i - 1][1]), Z * side], [u(l[i][0]), -u(l[i][1]), Z * side], rad, marks[n % marks.length]));
    });
    if (B.shapes.length) {
      const d = new SVGLoader().parse('<svg xmlns="http://www.w3.org/2000/svg">' + B.shapes.map((p) => `<path d="${p}"/>`).join('') + '</svg>');
      d.paths.forEach((p, n) => {
        for (const s of SVGLoader.createShapes(p)) {
          const m = new THREE.Mesh(
            new THREE.ExtrudeGeometry(s, { depth: 2, bevelEnabled: true, bevelThickness: 0.5, bevelSize: 0.4, bevelOffset: -0.4, bevelSegments: 5, curveSegments: 24 }),
            marks[n % marks.length],
          );
          m.scale.set(3 / 64, -3 / 64, (3 / 64) * side);
          m.position.set(-1.5, 1.5, (Z - 0.06) * side);
          logo.add(m);
        }
      });
    }
  }
  sh(logo);
  sc.add(logo);
  const tri = (r) => {
    const s = new THREE.Shape(),
      n = 3,
      q = [];
    for (let i = 0; i < 3; i++) {
      const a = (i * 2 * Math.PI) / 3;
      q.push([Math.cos(a) * r, Math.sin(a) * r]);
    }
    const k = 0.22;
    for (let i = 0; i < 3; i++) {
      const p = q[i],
        a = q[(i + 2) % 3],
        b = q[(i + 1) % 3];
      const s1 = [L(p[0], a[0], k), L(p[1], a[1], k)],
        s2 = [L(p[0], b[0], k), L(p[1], b[1], k)];
      i ? s.lineTo(...s1) : s.moveTo(...s1);
      s.quadraticCurveTo(...p, ...s2);
    }
    s.closePath();
    return s;
  };
  const G = () => new THREE.Group(),
    ic = [];
  {
    const o = G();
    o.add(ext(rs(1.9, 1.25, 0.3), 0.26, 0.09, white));
    const p = ext(tri(0.36), 0.12, 0.05, toy);
    p.position.z = 0.24;
    o.add(p);
    ic.push(o);
  } // video
  {
    const o = G();
    const t = new THREE.Mesh(new THREE.TorusGeometry(0.46, 0.12, 24, 64), toy);
    const l = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.06, 48), M(mix(0.87), { roughness: 0.05 }));
    l.rotation.x = Math.PI / 2;
    o.add(t, l, cap([0.38, -0.38, 0], [0.8, -0.8, 0], 0.13, ink));
    o.children.forEach((c) => {
      c.position.x -= 0.15;
      c.position.y += 0.15;
    });
    ic.push(o);
  } // search
  {
    const o = G();
    const s = rs(1.5, 1.05, 0.36);
    o.add(ext(s, 0.24, 0.09, sky));
    const tl = new THREE.Shape();
    tl.moveTo(-0.42, -0.35);
    tl.lineTo(-0.46, -0.82);
    tl.lineTo(0.05, -0.4);
    tl.closePath();
    o.add(ext(tl, 0.2, 0.05, sky));
    for (const x of [-0.36, 0, 0.36]) {
      const d = new THREE.Mesh(new THREE.SphereGeometry(0.11, 24, 16), white);
      d.position.set(x, 0, 0.22);
      o.add(d);
    }
    ic.push(o);
  } // answer
  {
    const o = G();
    o.add(ext(rs(1.05, 1.4, 0.18), 0.16, 0.06, white));
    [
      [0.32, 0.6, ink],
      [0.08, 0.68, sky],
      [-0.14, 0.68, sky],
      [-0.36, 0.42, sky],
    ].forEach(([y, w, m]) => {
      o.add(cap([-0.34, y, 0.14], [-0.34 + w * 0.98, y, 0.14], 0.045, m));
    });
    ic.push(o);
  } // article
  {
    const o = G();
    [
      [-0.48, 0.7, sky],
      [0, 1.05, toy],
      [0.48, 1.45, ink],
    ].forEach(([x, h, m]) => {
      const e = ext(rs(0.34, h, 0.12), 0.26, 0.05, m);
      e.position.set(x, h / 2 - 0.72, 0);
      o.add(e);
    });
    ic.push(o);
  } // chart
  {
    const o = G();
    o.add(ext(tri(0.62), 0.34, 0.12, toy));
    ic.push(o);
  } // play
  ic.forEach((o) => {
    sh(o);
    sc.add(o);
  });
  const rings = [0, 1].map(() => {
    const m = new THREE.Mesh(new THREE.TorusGeometry(1, 0.018, 12, 160), new THREE.MeshBasicMaterial({ color: mix(0.15), transparent: true }));
    sc.add(m);
    return m;
  });
  R3 = { r, sc, cam, logo, ic, rings, wall };
  matchTile(blue);
  toy.color.copy(blue.color);
}
// The light makes plastic paler than the colour it is given. Look at the tile face on, then correct the
// material until it shows the brand colour, or the nearest paler shade of the same colour.
function matchTile(m) {
  const { r, sc, cam, logo, ic, rings } = R3;
  [...ic, ...rings].forEach((o) => (o.visible = false));
  logo.scale.setScalar(1);
  const x = document.createElement('canvas').getContext('2d', { willReadFrequently: true }),
    lin = (v) => (v / 255) ** 2.2,
    want = rgb(B.tile),
    now = want.map(lin),
    q = 1.3 / px(1);
  x.canvas.width = W;
  x.canvas.height = H;
  r.setClearColor(0, 0);
  let pale = 0;
  for (let n = 0; n < 10; n++) {
    x.clearRect(0, 0, W, H);
    r.render(sc, cam);
    x.drawImage(r.domElement, 0, 0);
    const d = [[0, -q], [q, 0], [0, q], [-q, 0]].map(([a, b]) => x.getImageData(W / 2 + a, H / 2 + b, 1, 1).data),
      got = want.map((_, i) => d.map((e) => e[i]).sort((a, b) => a - b)[1]);
    want.forEach((v, i) => {
      if (now[i] <= 0.001 && got[i] > v) pale = Math.max(pale, (got[i] - v) / (255 - v));
    });
    want.forEach((v, i) => (now[i] = cl(now[i] + (lin(L(v, 255, pale)) - lin(got[i])) * 0.8, 0, 1.6)));
    m.color.setRGB(...now);
  }
}
function bgC(c) {
  const r = c.createRadialGradient(W / 2, H * 0.42, 0, W / 2, H / 2, 1250);
  r.addColorStop(0, '#ffffff');
  r.addColorStop(0.45, mix(0.93));
  r.addColorStop(1, mix(0.74));
  c.fillStyle = r;
  c.fillRect(0, 0, W, H);
}
// parts: k = orbit size (1 = out, 0 = gone), ang = orbit turn
// behind = keep them behind the logo while they are close to it
function parts(k, ang, t, sc, behind = false) {
  const n = R3.ic.length;
  R3.ic.forEach((o, i) => {
    const kk = k(i);
    o.visible = kk > 0.012;
    if (!o.visible) return;
    const a = ang(i) + (i / n) * Math.PI * 2,
      rx = 5.25 * kk,
      ry = 2.75 * kk;
    o.position.set(Math.cos(a) * rx, Math.sin(a) * ry, behind ? L(-1.5, Math.sin(a + 1.1) * 1.7 * kk, ioC(P(kk, 0.74, 1))) : Math.sin(a + 1.1) * 1.7 * kk + (1 - kk) * 0.2);
    o.rotation.set(0.35 * Math.sin(t * 1.7 + i * 2), 0.55 * Math.sin(t * 1.4 + i) + (1 - kk) * 5, 0.22 * Math.sin(t * 1.1 + i * 3) + (1 - kk) * 2.2);
    o.scale.setScalar(sc * Math.min(1, kk * 1.25 + 0.05));
  });
}
function ring(i, p, z = -0.6) {
  const m = R3.rings[i];
  m.visible = p > 0 && p < 1;
  if (!m.visible) return;
  m.scale.set(L(1, 8.5, oC(p)), L(1, 8.5, oC(p)), 1);
  m.position.set(0, 0, z);
  m.material.opacity = 0.75 * (1 - p) ** 1.6;
}
function draw3(c) {
  const { r, sc, cam } = R3;
  sc.background = null;
  r.setClearColor(0, 0);
  r.render(sc, cam);
  c.drawImage(r.domElement, 0, 0);
}
const px = (v) => v / (H / (2 * 17 * Math.tan((13 * Math.PI) / 180))); // screen px to world units at z=0
const fl = document.createElement('canvas');
fl.width = W;
fl.height = H;
const fg = fl.getContext('2d');
function flat(c, cx, cy, S, a) {
  // the flat logo, faded in over the 3D one at the end
  if (a <= 0) return;
  fg.clearRect(0, 0, W, H);
  fg.save();
  fg.translate(cx, cy);
  fg.scale(S / 64, S / 64);
  fg.translate(-32, -32);
  fg.shadowColor = `rgba(${rgb(mix(0.35, 0))},.22)`;
  fg.shadowBlur = S * 0.28;
  fg.shadowOffsetY = S * 0.12;
  fg.fillStyle = B.tile;
  rr(fg, 0, 0, 64, 64, B.corner);
  fg.fill();
  fg.shadowColor = 'transparent';
  fullMark(fg);
  fg.restore();
  c.save();
  c.globalAlpha = a;
  c.drawImage(fl, 0, 0);
  c.restore();
}
function intro(c, t) {
  if (!R3) init3();
  bgC(c);
  const Tm = 1.12; // Tm = all parts meet
  parts(
    (i) => {
      const s = oC(P(t, -0.15 + i * 0.03, 0.42 + i * 0.03)),
        q = P(t, 0.52 + i * 0.035, Tm - 0.06 + i * 0.012);
      return s * (1 - iC(q) * 0.995) * (q >= 1 ? 0 : 1);
    },
    (i) => -1.2 + t * 1.5 + 3.2 * iC(P(t, 0.45, Tm)),
    t,
    1,
  );
  const s = P(t, Tm - 0.06, Tm + 0.62),
    L3 = R3.logo;
  L3.visible = s > 0;
  const b = back(oC(s), 0) * (1 + 0.16 * Math.sin(Math.PI * P(t, Tm + 0.02, Tm + 0.55)));
  L3.scale.setScalar(Math.max(0.001, b * 1.08));
  const q = 1 - oE(P(t, Tm - 0.06, Tm + 1.05));
  L3.rotation.set(q * 0.9, -q * Math.PI * 3, q * 0.5);
  L3.position.set(0, 0, 0);
  ring(0, P(t, Tm, Tm + 0.75));
  ring(1, P(t, Tm + 0.12, Tm + 0.95));
  // it ends as your flat logo, in your exact colour
  const f = P(t, Tm + 0.88, Tm + 1.2);
  R3.wall.material.opacity = 0.2 * (1 - P(t, Tm + 0.8, Tm + 1.2));
  L3.visible = s > 0 && f < 1;
  draw3(c);
  flat(c, W / 2, H / 2, (3 * 1.08) / px(1), f);
}
function outro(c, t) {
  if (!R3) init3();
  bgC(c);
  const k = lock(200, 176, 46),
    { S, fs } = k,
    Y = H / 2 - 88,
    Tb = 0.42,
    Tm = 1.85;
  const L3 = R3.logo;
  L3.visible = true;
  const e = oE(P(t, 0, 0.75)),
    q = 1 - e,
    m = ioC(P(t, Tm + 0.28, Tm + 0.95));
  const hit = Math.sin(Math.PI * P(t, Tm - 0.05, Tm + 0.35)) * Math.exp(-2.2 * P(t, Tm - 0.05, Tm + 0.35));
  const s0 = back(oC(P(t, -0.05, 0.55)), 0) * 1.0;
  const s = L(s0 * (1 + 0.35 * hit), S / (3 / px(1)), m);
  L3.scale.setScalar(Math.max(0.001, s));
  L3.rotation.set(q * 0.8 + 0.1 * Math.sin(t * 2) * (1 - m), -q * Math.PI * 2 + 0.28 * Math.sin((t - 0.5) * 2.1) * (1 - m), q * 0.4);
  L3.position.set(px(L(0, k.tx - W / 2, m)), -px(L(0, Y - H / 2, m)), 0);
  parts(
    (i) =>
      oQ(P(t, Tb - 0.12 + i * 0.03, Tb + 0.55 + i * 0.03)) *
      (1 - iC(P(t, 1.32 + i * 0.035, Tm - 0.06 + i * 0.015))) *
      (P(t, 1.32 + i * 0.035, Tm - 0.06 + i * 0.015) >= 1 ? 0 : 1),
    (i) => -0.9 + t * 0.75 + 2.2 * iC(P(t, 1.25, Tm)),
    t,
    1,
    true,
  );
  ring(0, P(t, Tb - 0.05, Tb + 0.75));
  ring(1, P(t, Tm, Tm + 0.8));
  const f = P(t, Tm + 0.85, Tm + 1.15);
  L3.visible = f < 1;
  R3.wall.material.opacity = 0.2 * (1 - P(t, Tm + 0.45, Tm + 0.95));
  const np = P(t, Tm + 0.62, Tm + 1.5);
  if (np > 0) name(c, k.x + (1 - m) * (W / 2 - k.tx), Y + fs * 0.34, fs, np, B.ink, { x: L(W / 2, k.tx, m), y: Y, s: 0 });
  draw3(c);
  flat(c, k.tx, Y, S, f);
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, Tm + 1.35, Tm + 1.95), B.ink, TAG(62));
  line(c, B.address, W / 2, H / 2 + (B.tagline ? 226 : 134), 44, P(t, Tm + 1.6, Tm + 2.2), B.link, ADDR(44));
}

run({ intro, outro });
