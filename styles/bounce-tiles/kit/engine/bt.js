// Bounce Tiles move engine. One scene per move, chosen by #hash. render(t) draws time t (seconds) exactly.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const MOVE = (location.hash || '#lift').slice(1);
const W = 1280, H = 720;

// ---------- words (timings per move live in MOVES below) ----------
const wordsEl = document.getElementById('words');
function setWords(cfg, t) {
  if (!cfg) { wordsEl.innerHTML = ''; return; }
  wordsEl.style.top = (cfg.y * H - 20) + 'px';
  if (!wordsEl.dataset.built) {
    wordsEl.innerHTML = cfg.words.map(w => `<span>${w}</span>`).join('');
    wordsEl.dataset.built = 1;
  }
  const spans = wordsEl.children;
  cfg.words.forEach((w, i) => {
    const on = cfg.on[i], off = cfg.off ? cfg.off[i] : 1e9;
    let o = 0;
    if (t >= on - 0.16) o = 0.3 * clamp((t - (on - 0.16)) / 0.08);   // waits dim
    if (t >= on) o = 0.3 + 0.7 * ease(clamp((t - on) / 0.2));        // lights in 6 frames
    if (t >= off) o = 0.3 + 0.7 * (1 - clamp((t - off) / 0.1));       // dims
    if (t >= off + 0.1) o = 0.3 * (1 - clamp((t - off - 0.1) / 0.12)); // leaves
    spans[i].style.opacity = o.toFixed(3);
  });
}

// ---------- helpers ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const easeOut = x => 1 - Math.pow(1 - x, 3);
const easeBack = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, x) => a + (b - a) * x;
function keys(k, t) { // piecewise smooth through [time,value] pairs
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) if (t <= k[i][0]) {
    const x = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]);
    return lerp(k[i - 1][1], k[i][1], ease(x));
  }
  return k[k.length - 1][1];
}
function keysLin(k, t) {
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) if (t <= k[i][0]) {
    const x = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]);
    return lerp(k[i - 1][1], k[i][1], x);
  }
  return k[k.length - 1][1];
}
function rnd(i) { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

// ---------- renderer ----------
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false);
renderer.setPixelRatio(1);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, W / H, 0.1, 200);

function bgTexture(top = '#2a1446', mid = '#130a26', bot = '#0a0518') {
  const c = document.createElement('canvas'); c.width = 4; c.height = 512;
  const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, top); gr.addColorStop(.45, mid); gr.addColorStop(1, bot);
  g.fillStyle = gr; g.fillRect(0, 0, 4, 512);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx;
}
scene.background = bgTexture();

// ---------- tile material: heat drives colour and glow ----------
const PAL = `
vec3 s2l(vec3 c){return pow(c,vec3(2.2));}
vec3 pal(float h){
  vec3 a=s2l(vec3(28.,22.,64.)/255.), b=s2l(vec3(64.,61.,194.)/255.), c=s2l(vec3(106.,83.,215.)/255.), d=s2l(vec3(184.,74.,225.)/255.), e=s2l(vec3(255.,114.,255.)/255.);
  if(h<.35) return mix(a,b,smoothstep(0.,.35,h));
  if(h<.6) return mix(b,c,smoothstep(.35,.6,h));
  if(h<.82) return mix(c,d,smoothstep(.6,.82,h));
  return mix(d,e,smoothstep(.82,1.,h));
}`;
function tileMaterial(opts = {}) {
  const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: opts.rough ?? 0.55, metalness: 0.08 });
  m.onBeforeCompile = sh => {
    sh.uniforms.uGlow = { value: opts.glow ?? 1.4 };
    sh.uniforms.uBase = { value: opts.base ?? 0.0 };
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float aHeat; varying float vHeat; varying vec3 vObjN;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvHeat=aHeat; vObjN=normal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vHeat; varying vec3 vObjN; uniform float uGlow; uniform float uBase;' + PAL)
      .replace('#include <color_fragment>', '#include <color_fragment>\nfloat hh=clamp(max(vHeat,uBase),0.,1.); float top=smoothstep(.5,.9,vObjN.y); diffuseColor.rgb=pal(hh)*mix(.55,1.,top);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance=pal(hh)*(hh*hh*uGlow)*mix(.45,1.,top) + pal(.3)*.02;');
  };
  return m;
}
function tiles(n, geo, mat) {
  const m = new THREE.InstancedMesh(geo, mat, n);
  const heat = new THREE.InstancedBufferAttribute(new Float32Array(n), 1);
  heat.setUsage(THREE.DynamicDrawUsage);
  m.geometry = geo.clone(); m.geometry.setAttribute('aHeat', heat);
  m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  m.frustumCulled = false; m.heat = heat; scene.add(m); return m;
}
const _o = new THREE.Object3D();
function place(mesh, i, x, y, z, rx = 0, ry = 0, rz = 0, s = 1, sy = 1) {
  _o.position.set(x, y, z); _o.rotation.set(rx, ry, rz); _o.scale.set(s, s * sy, s); _o.updateMatrix();
  mesh.setMatrixAt(i, _o.matrix);
}

// ---------- ball, halo, trail ----------
function haloTex() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  let gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.12, 'rgba(235,228,255,.9)'); gr.addColorStop(.3, 'rgba(170,150,255,.28)');
  gr.addColorStop(.55, 'rgba(140,110,255,.08)'); gr.addColorStop(1, 'rgba(120,90,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = 'rgba(220,210,255,.35)'; g.lineWidth = 5; g.beginPath(); g.arc(128, 128, 60, 0, 7); g.stroke();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const ball = new THREE.Group();
const core = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16), new THREE.MeshStandardMaterial({ color: 0xd9d2ff, emissive: 0xb8acff, emissiveIntensity: 1.25, roughness: .25 }));
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloTex(), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
halo.scale.setScalar(4.6);
ball.add(core, halo); scene.add(ball);
const ballLight = new THREE.PointLight(0x8f86ff, 6, 7, 1.6); ball.add(ballLight);
function setBall(p, r = 0.13, haloS = 4.6) { ball.position.copy(p); core.scale.setScalar(r); halo.scale.setScalar(r * haloS * 2.1); }

const TRAIL_N = 400;
const trailGeo = new THREE.BufferGeometry();
trailGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(TRAIL_N * 3), 3));
trailGeo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(TRAIL_N * 4), 4));
const trail = new THREE.Line(trailGeo, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false }));
trail.frustumCulled = false; scene.add(trail);
function setTrail(pts, alphaFn) { // pts: array of Vector3, newest last
  const P = trailGeo.attributes.position.array, C = trailGeo.attributes.color.array;
  const n = Math.min(pts.length, TRAIL_N);
  for (let i = 0; i < n; i++) {
    const p = pts[pts.length - n + i]; P.set([p.x, p.y, p.z], i * 3);
    const a = alphaFn ? alphaFn(i / Math.max(1, n - 1)) : 0.7; C.set([1.6, 1.55, 1.8, a], i * 4);
  }
  trailGeo.setDrawRange(0, n); trailGeo.attributes.position.needsUpdate = true; trailGeo.attributes.color.needsUpdate = true;
}

// ---------- lights ----------
scene.add(new THREE.AmbientLight(0x463c66, 0.4));
const key = new THREE.DirectionalLight(0xb4acd8, 0.3); key.position.set(-3, 8, 5); scene.add(key);
const rim = new THREE.DirectionalLight(0x8a80d8, 0.8); rim.position.set(2, 3, -8); scene.add(rim);

// ---------- post ----------
const composer = new EffectComposer(renderer);
composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
let bokeh = null;
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.55, 0.45, 0.72);
function addBokeh(focus, aperture, maxblur) {
  bokeh = new BokehPass(scene, camera, { focus, aperture, maxblur }); composer.addPass(bokeh);
}

// ================= MOVES =================
const MOVES = {};
const G = 1.06; // tile pitch

// ---- 1. lift: floor tiles rise into a stepped heap under the ball while the camera trucks past ----
MOVES.lift = () => {
  const N = 26, R = 3, tileGeo = new RoundedBoxGeometry(1, 0.5, 1, 3, 0.05);
  const m = tiles(N * N, tileGeo, tileMaterial({ glow: 1.6 }));
  scene.fog = new THREE.FogExp2(0x0d0720, 0.085);
  camera.fov = 44;
  const CAM = [[0, -6.4], [0.35, -5.2], [1.35, -0.2], [2.2, 1.2], [3.2, 6.4]]; // camera x
  const words = { y: 0.345, words: ['Small', 'Moves', 'Add', 'Up'], on: [0.12, 0.5, 0.82, 1.12], off: [2.35, 2.48, 2.62, 2.9] };
  return { dur: 3.2, words, render(t) {
    const cx = keys(CAM, t);
    camera.position.set(cx, 3.5, 5.8); camera.lookAt(cx, 1.05, -4.5);
    let k = 0, top = 0;
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const x = (i - N / 2 + .5) * G, z = (j - N / 2 + .5) * G - 2 * G;
      const di = Math.abs(i - N / 2 + .5) - .5, dj = Math.abs(j - N / 2 + .5) - .5;
      const d = Math.max(Math.round(di), Math.round(dj));
      let y = 0, h = 0.04 + 0.03 * rnd(k);
      if (d <= R) {
        const start = 0.22 + (N / 2 - i) * 0.055 + rnd(k) * 0.05; // domino from the right
        const p = clamp((t - start) / 0.42);
        const target = (R + 1 - d) * 0.42;
        y = target * easeBack(p) - (1 - p) * 0.0;
        h = p * [.86, .64, .5, .38][d];
        if (d === 0) top = y;
      }
      const tip = d <= R ? (1 - easeOut(clamp((t - (0.22 + (N / 2 - i) * 0.055 + rnd(k) * 0.05)) / 0.42))) : 0;
      place(m, k, x, y - 0.25, z, 0, 0, tip * 0.9); m.heat.array[k] = h; k++;
    }
    m.instanceMatrix.needsUpdate = true; m.heat.needsUpdate = true;
    const hop = Math.abs(Math.sin(t * Math.PI / 0.39)) * 0.07;
    const bx = 0, bz = -2 * G;
    setBall(new THREE.Vector3(bx, Math.max(top, 0) + 0.25 + 0.14 + hop, bz), 0.14);
    ball.visible = t > 0.5; ballLight.intensity = 2.2;
    const bp0 = ball.position; const pts = []; for (let i = 0; i <= 20; i++) pts.push(new THREE.Vector3(bp0.x + i * 0.6, bp0.y, bp0.z)); setTrail(pts, u => 0.55 * (1 - u));
  } };
};

// ---- 2. petals: a fanned ring of discs; the ball runs round inside and each petal it passes flares pink ----
MOVES.petals = () => {
  const N = 36, R = 1.85, geo = new THREE.CylinderGeometry(0.5, 0.5, 0.045, 40, 1);
  geo.rotateX(Math.PI / 2);          // disc faces +z
  geo.scale(0.52, 1.02, 1);           // oval: long along y (radial after placement)
  const m = tiles(N, geo, tileMaterial({ glow: 3.0, base: 0.53, rough: .35 }));
  camera.fov = 32; camera.position.set(0, 0, 9.4); camera.lookAt(0, 0, 0);
  scene.fog = null;
  const CX = -0.25;                    // ring sits a touch left of centre
  // ball angle in degrees (0 = right, negative = clockwise)
  const ANG = [[0.55, 10], [0.95, -38], [1.3, -82], [1.9, -118], [2.4, -158], [2.7, -186], [3.0, -238], [3.3, -275]];
  const words = { y: 0.5, words: ['Everything', 'Comes', 'Around'], on: [0.08, 0.36, 0.9], off: [2.0, 2.15, 2.4] };
  const START = 10 * Math.PI / 180;
  return { dur: 3.3, words, render(t) {
    const spin = -t * 5 * Math.PI / 180;
    const ba = t >= 0.55 ? keysLin(ANG, t) * Math.PI / 180 : null;
    const trav = ba === null ? -1 : START - ba;
    for (let i = 0; i < N; i++) {
      const a = i / N * Math.PI * 2 + spin;
      let h = 0, flare = 0;
      if (ba !== null) {
        let rel = START - a; rel = ((rel % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
        const since = trav - rel;
        if (since > -0.45) {
          h = since < 0 ? 1 + since / 0.45 : Math.exp(-since / 1.0);
          flare = since < 0 ? 1 + since / 0.45 : Math.exp(-since / 0.7);
        }
      }
      // twist: petals face the camera on the lower right, turn edge-on on the upper left
      const phi = (0.08 + 0.92 * (0.5 + 0.5 * Math.cos(a + 0.55))) * Math.PI / 2 * 0.95 + flare * 0.25;
      const rad = new THREE.Vector3(Math.cos(a), Math.sin(a), 0), tan = new THREE.Vector3(-Math.sin(a), Math.cos(a), 0), n = new THREE.Vector3(0, 0, 1);
      const yAx = rad.clone();                                   // oval's long axis
      const zAx = tan.clone().multiplyScalar(Math.cos(phi)).add(n.clone().multiplyScalar(Math.sin(phi))); // disc normal
      const xAx = new THREE.Vector3().crossVectors(yAx, zAx);
      const M = new THREE.Matrix4().makeBasis(xAx, yAx, zAx);
      _o.quaternion.setFromRotationMatrix(M);
      _o.rotateY(flare * 0.5);
      const r = R + flare * 0.22;
      _o.position.set(CX + Math.cos(a) * r, Math.sin(a) * r, flare * 0.3);
      _o.scale.setScalar(1 + flare * 0.15); _o.updateMatrix(); m.setMatrixAt(i, _o.matrix);
      m.heat.array[i] = 0.53 + 0.47 * clamp(h);
    }
    m.instanceMatrix.needsUpdate = true; m.heat.needsUpdate = true;
    let bp;
    const inR = R * 0.86;
    if (t < 0.55) { // swoop in from the top right
      const x = clamp((t - 0.1) / 0.45); 
      const a0 = new THREE.Vector3(3.9, 2.45, 0.5), a1 = new THREE.Vector3(CX + Math.cos(START) * inR, Math.sin(START) * inR, 0.45);
      bp = a0.clone().lerp(a1, x * x);
    } else bp = new THREE.Vector3(CX + Math.cos(ba) * inR, Math.sin(ba) * inR, 0.45);
    setBall(bp, 0.11); ball.visible = t > 0.05; ballLight.intensity = 1.2;
    setTrail([]);
  } };
};

// ---- 3. stairs: two lanes of steps climb away; the ball rolls up the gap leaving a line ----
MOVES.stairs = () => {
  const N = 26, geo = new RoundedBoxGeometry(0.95, 0.16, 0.95, 3, 0.05);
  const m = tiles(N * 2, geo, tileMaterial({ glow: 1.7 }));
  camera.fov = 38; scene.fog = new THREE.FogExp2(0x120a26, 0.028);
  const SL = Math.atan2(0.42, 1.1); // ramp slope
  const BALL = [[0.0, -1.2], [0.1, 0.4], [0.36, 7.5], [0.8, 12.5], [1.4, 15.2], [2.0, 16.2]]; // ball position in steps
  const words = { y: 0.5, words: ['Climb', 'With', 'Intent'], on: [0.04, 0.32, 0.95], off: [9, 9, 9] };
  const step = i => new THREE.Vector3(0, i * 0.42, -i * 1.1);
  const bc = document.createElement('canvas'); bc.width = 64; bc.height = 256; const bg = bc.getContext('2d');
  const gr = bg.createLinearGradient(0, 0, 64, 0); gr.addColorStop(0, 'rgba(200,190,255,0)'); gr.addColorStop(.5, 'rgba(235,230,255,1)'); gr.addColorStop(1, 'rgba(200,190,255,0)');
  bg.fillStyle = gr; bg.fillRect(0, 0, 64, 256);
  const fade = bg.createLinearGradient(0, 0, 0, 256); fade.addColorStop(0, 'rgba(0,0,0,0)'); fade.addColorStop(1, 'rgba(0,0,0,.85)');
  bg.globalCompositeOperation = 'destination-out'; bg.fillStyle = fade; bg.fillRect(0, 0, 64, 256);
  const bt = new THREE.CanvasTexture(bc);
  const bgeo = new THREE.PlaneGeometry(0.07, 1); bgeo.rotateX(-Math.PI / 2); bgeo.rotateY(Math.PI);
  const beam = new THREE.Mesh(bgeo, new THREE.MeshBasicMaterial({ map: bt, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.55, side: THREE.DoubleSide }));
  scene.add(beam);
  return { dur: 2.0, words, render(t) {
    camera.position.set(0, 1.9 + t * 0.1, 4.2); camera.lookAt(0, 3.4, -13);
    const bi = keys(BALL, t);
    let k = 0;
    for (let i = 0; i < N; i++) for (const s of [-1, 1]) {
      const p = step(i);
      const fly = i < 6 ? clamp((t + 0.02 - i * 0.04) / 0.4) : 1; // the near steps fly up into place, one after another
      const off = 1 - easeOut(fly);
      const d = i - bi;
      let h = d < 0 ? 0.35 + 0.6 * Math.exp(d / 2.2) : 0.3 + 0.62 * Math.exp(-d / 1.1);
      h = Math.max(h, off * 0.9);
      place(m, k, s * (0.62 + off * 0.8), p.y - off * 1.6, p.z + off * 0.8, SL - off * 0.9, 0, s * off * 0.35, 1);
      m.heat.array[k] = clamp(h); k++;
    }
    m.instanceMatrix.needsUpdate = true; m.heat.needsUpdate = true;
    const bp = step(bi); bp.y += 0.22;
    setBall(bp, 0.12); ballLight.intensity = 2.0;
    const pts = []; for (let i = 0; i <= 40; i++) { const q = step(lerp(-3, bi, i / 40)); q.y += 0.22; pts.push(q); }
    setTrail(pts, u => 0.2 + 0.65 * u);
    const p0 = step(-3), p1 = step(bi); p0.y += 0.12; p1.y += 0.12;
    beam.position.copy(p0).add(p1).multiplyScalar(0.5); beam.lookAt(p1);
    beam.scale.set(1, 1, p0.distanceTo(p1));
  } };
};

// ---- 4. wave: side-on row of tiles; a crest travels under the ball as it glides left ----
MOVES.wave = () => {
  const N = 34, geo = new RoundedBoxGeometry(1, 0.3, 1, 3, 0.04);
  const m = tiles(N, geo, tileMaterial({ glow: 1.7 }));
  camera.fov = 30; scene.fog = null;
  const words = { y: 0.31, words: ['Ride', 'the', 'Next', 'Rise'], on: [-1, -1, -1, -1], off: [1.0, 1.1, 1.3, 1.5] };
  return { dur: 1.6, words, render(t) {
    camera.position.set(0, 2.0, 10.0); camera.lookAt(0, 0.8, 0);
    const xb = lerp(3.0, -6.6, t / 1.6);
    const A = 1.0, S = 1.9;
    const hgt = x => A * Math.exp(-Math.pow((x - xb - 0.35) / S, 2));
    for (let i = 0; i < N; i++) {
      const x = (i - N / 2) * G;
      const y = hgt(x), slope = (hgt(x + .1) - hgt(x - .1)) / .2;
      place(m, i, x, y - 0.6, 0, 0, 0, Math.atan(slope) * 0.35);
      m.heat.array[i] = clamp(0.12 + y / A * 0.78);
    }
    m.instanceMatrix.needsUpdate = true; m.heat.needsUpdate = true;
    const bp = new THREE.Vector3(xb, A - 0.6 + 0.48, 0.1);
    setBall(bp, 0.17, 4.2); ballLight.intensity = 3;
    const pts = []; for (let i = 0; i <= 30; i++) pts.push(new THREE.Vector3(xb + i / 30 * 9, bp.y, 0.1));
    setTrail(pts, u => 0.7 * (1 - u));
  } };
};

// ---- 5. orbit: a loose ring of small mixed blocks circles the phrase; the ball drifts through ----
MOVES.orbit = () => {
  const N = 40, R = 5.2;
  const geos = [new RoundedBoxGeometry(1, 1, 1, 2, 0.1), new THREE.SphereGeometry(0.6, 20, 12), new THREE.OctahedronGeometry(0.72), new THREE.CylinderGeometry(.55, .55, .45, 20)];
  const ms = geos.map(g => tiles(N, g, tileMaterial({ glow: 1.1 })));
  addBokeh(11.5, 0.012, 0.01);
  const band = tiles(60, new RoundedBoxGeometry(1, 1, 1, 2, .1), tileMaterial({ glow: 0.2 }));
  camera.fov = 32; scene.fog = new THREE.FogExp2(0x140a28, 0.035);
  const CAM = [[0, -4.6], [1.0, 0.2], [2.9, 2.6]];
  const words = { y: 0.5, words: ['Stay', 'in', 'Motion'], on: [0.05, 0.62, 0.8], off: [2.3, 2.45, 9] };
  return { dur: 2.9, words, render(t) {
    const cx = keys(CAM, t);
    const cy = keys([[0, 3.0], [1.0, 2.5], [1.8, 0.35], [2.9, 2.4]], t);
    camera.position.set(cx, cy, 11.6); camera.lookAt(cx, 0, 0);
    bokeh.uniforms.focus.value = camera.position.length();
    const spin = 0.2 + t * 0.22;
    for (let g = 0; g < 4; g++) {
      for (let i = 0; i < N; i++) {
        const idx = i * 4 + g, own = idx < N;          // shape type by index
        const a = idx / N * Math.PI * 2 + spin;
        const vis = (idx % 4 === g) && idx / 4 < N ? 1 : 0;
        const ai = Math.floor(idx / 4) / N * Math.PI * 2 + spin + g * 0; 
        const x = Math.cos(ai) * R, z = Math.sin(ai) * R, y = (rnd(idx + 9) - .5) * 0.3;
        const s = (idx % 4 === g ? 0.26 * (0.85 + rnd(idx + 3) * 0.4) : 0);
        place(ms[g], i, x, y, z, t * 1.1 + idx, t * 0.8 + idx * 2, 0, (Math.floor(idx / 4) % 4 === g) ? 0.26 * (0.85 + rnd(idx + 3) * 0.4) : 0);
        const front = z / R * 0.5 + 0.5;
        ms[g].heat.array[i] = clamp(0.5 + 0.38 * front + (rnd(idx + 5) - .5) * 0.25);
      }
      ms[g].instanceMatrix.needsUpdate = true; ms[g].heat.needsUpdate = true;
    }
    for (let i = 0; i < 60; i++) {
      const x = (Math.floor(i / 2) - 15) * 1.25 + (rnd(i) - .5) * .4, z = -9 - rnd(i) * 0.6;
      place(band, i, x, (i % 2 ? -1.77 : -3.54) + (rnd(i + 2) - .5) * .3, z, rnd(i) * 3, rnd(i + 1) * 3 + t * .4, 0, 0.3 + rnd(i + 4) * .15);
      band.heat.array[i] = 0.28 + rnd(i + 7) * 0.1;
    }
    band.instanceMatrix.needsUpdate = true; band.heat.needsUpdate = true;
    const bp = new THREE.Vector3(0, 0.05, 0);
    setBall(bp, 0.11); ballLight.intensity = 1.5;
    const pts = []; for (let i = 0; i <= 30; i++) pts.push(new THREE.Vector3(i / 30 * 4.2, 0.05, 0));
    setTrail(pts, u => 0.75 * (1 - u));
  } };
};

// ---- 6. impact: a tilted floor; every landing lights a pool, the last one punches a stepped pit ----
MOVES.impact = () => {
  const N = 30, geo = new RoundedBoxGeometry(1, 0.6, 1, 3, 0.05);
  const m = tiles(N * N, geo, tileMaterial({ glow: 1.5 }));
  camera.fov = 36; scene.fog = new THREE.FogExp2(0x0e0822, 0.035);
  addBokeh(9.5, 0.006, 0.006);
  // landings [time, x, z]; flights between them
  const LAND = [[-0.25, -6.2, 1.2, 3.2], [0.32, -3.0, 1.6, 0], [1.6, -0.6, 0.2, 0], [2.42, 0.4, -0.2, 0]];
  const APEX = [0, 4.6, 2.6];
  const words = { y: 0.47, words: ['Land', 'Every', 'Beat'], on: [0.02, 0.18, 0.55], off: [1.85, 2.15, 9] };
  function ballAt(t) {
    for (let i = 0; i < LAND.length - 1; i++) {
      const [t0, x0, z0, y0] = LAND[i], [t1, x1, z1] = LAND[i + 1];
      if (t <= t1) {
        const u = clamp((t - t0) / (t1 - t0));
        const ap = i === 0 ? 0 : APEX[i];
        const y = i === 0 ? lerp(y0, 0, u * u) : 4 * ap * u * (1 - u);
        return new THREE.Vector3(lerp(x0, x1, u), y, lerp(z0, z1, u));
      }
    }
    const [tl, xl, zl] = LAND[LAND.length - 1];
    const u = clamp((t - tl) / 0.35);
    return new THREE.Vector3(xl, -1.0 * easeOut(u), zl);
  }
  return { dur: 2.8, words, render(t) {
    const cx = keys([[0, -1.6], [1.6, -0.2], [2.8, 0.4]], t);
    camera.position.set(cx - 4.2, 7.6 - t * 0.35, 6.6); camera.lookAt(cx + 0.3, 0, -0.4);
    camera.rotation.z += 0; // keep
    bokeh.uniforms.focus.value = camera.position.distanceTo(new THREE.Vector3(cx, 0, 0));
    const bp = ballAt(t);
    const pit = LAND[3]; const pitP = clamp((t - pit[0]) / 0.3);
    let k = 0;
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const x = (i - N / 2) * G + 0.3, z = (j - N / 2) * G;
      let h = 0.03;
      for (let L = 1; L < LAND.length; L++) {
        const [tl, xl, zl] = LAND[L]; const since = t - tl; if (since < 0) continue;
        const d = Math.hypot(x - xl, z - zl);
        h = Math.max(h, 0.82 * Math.exp(-d * d / 1.0) * Math.exp(-since / 0.55), 0.4 * Math.exp(-d * d / 6) * Math.exp(-since / 0.9));
      }
      // glow follows the ball's light even in the air
      const db = Math.hypot(x - bp.x, z - bp.z);
      h = Math.max(h, 0.25 * Math.exp(-db * db / 8) * clamp(1 - bp.y / 5));
      let y = -0.3;
      const dx = Math.abs(x - pit[1]), dz = Math.abs(z - pit[2]);
      const dc = Math.max(Math.round(dx / G), Math.round(dz / G));
      if (dc <= 3 && t > pit[0]) { y -= (4 - dc) * 0.5 * easeOut(pitP); h = Math.max(h * 0.6, (dc === 0 ? 0.95 : 0.75 - dc * 0.15) * clamp(1 - (t - pit[0]) / 1.5)); }
      place(m, k, x, y, z); m.heat.array[k] = h; k++;
    }
    m.instanceMatrix.needsUpdate = true; m.heat.needsUpdate = true;
    const bb = bp.clone(); bb.y += 0.18;
    setBall(bb, 0.15); ballLight.intensity = 6; ballLight.distance = 11;
    const pts = []; for (let i = 0; i <= 160; i++) { const s = lerp(Math.max(-0.25, t - 1.4), t, i / 160); const q = ballAt(s); q.y += 0.18; pts.push(q); }
    setTrail(pts, u => 0.12 + 0.5 * u);
  } };
};

// ---- end card ----
MOVES.end = () => {
  ball.visible = false; trail.visible = false;
  const words = { y: 0.47, words: ['made', 'by', 'tessly.studio'], on: [0.15, 0.4, 0.62], off: [9, 9, 9] };
  return { dur: 2.2, words, render(t) {} };
};

const mv = MOVES[MOVE]();
composer.addPass(bloom);
composer.addPass(new OutputPass());
window.DUR = mv.dur;
window.render = t => {
  setWords(mv.words, t);
  mv.render(t);
  camera.updateProjectionMatrix();
  composer.render();
  return true;
};
window.READY = true;
