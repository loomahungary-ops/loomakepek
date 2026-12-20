// Thousand Sunny ékszertartó – 3D látványterv (three.js)
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const META = window.SUNNY_META;
const GLB_B64 = window.SUNNY_GLB;

const col = (k) => new THREE.Color().setRGB(...META.colors[k], THREE.SRGBColorSpace);
const hex = (h) => new THREE.Color(h);

// ------------------------------------------------------------------ renderer
const app = document.getElementById('app');
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 0.95;
app.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = hex('#d9cfc4');
{
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.16;
}
const camera = new THREE.PerspectiveCamera(30, 1, 5, 5000);
const controls = new OrbitControls(camera, renderer.domElement);
controls.target.set(275, 225, 20);
controls.enableDamping = true;

// fal
const wall = new THREE.Mesh(new THREE.PlaneGeometry(2400, 1600), new THREE.MeshStandardMaterial({ color: '#d8cdbf', roughness: 0.95 }));
wall.position.set(275, 225, -27);
wall.receiveShadow = true;
scene.add(wall);

scene.add(new THREE.HemisphereLight('#fff6ea', '#5b4a3a', 0.8));
const key = new THREE.DirectionalLight('#fff1dc', 2.4);
key.position.set(-260, 720, 640);
key.target.position.set(275, 225, 0);
key.castShadow = true;
key.shadow.mapSize.set(4096, 4096);
Object.assign(key.shadow.camera, { left: -420, right: 420, top: 420, bottom: -420, near: 100, far: 2000 });
key.shadow.bias = -0.0004;
key.shadow.normalBias = 0.6;
scene.add(key, key.target);
const fill = new THREE.DirectionalLight('#cfe2ff', 0.5);
fill.position.set(900, 300, 500);
scene.add(fill);

// --------------------------------------------------- festett háttér (vászon)
function paintedBoardTexture() {
  const W = 2200, H = 1800, s = W / 550;
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  const Y = (y) => H - y * s, X = (x) => x * s;
  const horizon = 140;
  let gr = g.createLinearGradient(0, Y(450), 0, Y(horizon));
  gr.addColorStop(0, '#1d4f9a'); gr.addColorStop(0.6, '#3d7cc4'); gr.addColorStop(1, '#8dc0ea');
  g.fillStyle = gr; g.fillRect(0, 0, W, Y(horizon));
  gr = g.createLinearGradient(0, Y(horizon), 0, H);
  gr.addColorStop(0, '#2a6fb4'); gr.addColorStop(1, '#0b2f63');
  g.fillStyle = gr; g.fillRect(0, Y(horizon), W, H);
  // horizont-csík
  g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 3;
  g.beginPath(); g.moveTo(0, Y(horizon)); g.lineTo(W, Y(horizon)); g.stroke();
  // felhők
  const cloud = (cx, cy, sc) => {
    const puffs = [[0, 0, 22], [24, 6, 18], [-24, 4, 16], [12, 16, 16], [-10, 14, 14], [40, -2, 12], [-40, -2, 11]];
    g.fillStyle = 'rgba(205,220,238,0.95)';
    for (const [dx, dy, r] of puffs) { g.beginPath(); g.arc(X(cx + dx * sc + 2), Y(cy + dy * sc - 3), r * sc * s, 0, 7); g.fill(); }
    g.fillStyle = '#ffffff';
    for (const [dx, dy, r] of puffs) { g.beginPath(); g.arc(X(cx + dx * sc), Y(cy + dy * sc), r * sc * s * 0.92, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(205,220,238,0.9)'; g.fillRect(X(cx - 52 * sc), Y(cy - 4 * sc), 104 * sc * s, 6 * sc * s);
  };
  cloud(80, 405, 0.9); cloud(200, 425, 0.6); cloud(430, 425, 0.65); cloud(505, 230, 0.75);
  cloud(60, 205, 0.55); cloud(370, 405, 0.45); cloud(505, 150, 0.45);
  // tenger-ecsetvonások
  g.strokeStyle = 'rgba(160,205,245,0.55)'; g.lineWidth = 4;
  for (let y = 25; y < horizon - 5; y += 14) {
    g.beginPath();
    for (let x = 0; x <= 550; x += 4) {
      const yy = y + 2.5 * Math.sin(x / 13 + y);
      if (x === 0) g.moveTo(X(x), Y(yy)); else g.lineTo(X(x), Y(yy));
    }
    g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
{
  const shape = new THREE.Shape(META.outline.map(([x, y]) => new THREE.Vector2(x, y)));
  const geo = new THREE.ShapeGeometry(shape, 24);
  const uv = geo.attributes.uv, pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / 550, pos.getY(i) / 450);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: paintedBoardTexture(), roughness: 0.75 }));
  m.position.z = 0.05; m.receiveShadow = true;
  scene.add(m);
}

// ------------------------------------------------ alkatrész-színezési szabályok
const C = {
  orange: col('orange'), hullDark: hex('#b9561a'), red: col('red'), cream: col('cream'), gold: col('gold'),
  glass: hex('#1b3550'), black: col('black'), brown: hex('#4a2b17'), yellow: col('yellow'),
  white: col('white'), foam: col('foam'), seaDeep: hex('#1c5ea8'), seaMid: hex('#3c88cf'), seaLight: hex('#7cbcf0'),
  rope: hex('#c9a46c'), wood: col('wood'), woodDark: col('wood_dark'), boardEdge: hex('#7a5634'), muzzle: hex('#fff1cf'),
  pink: hex('#e5866f'), earIn: hex('#d9822b'),
};
const PORTHOLES = [[232, 142], [266, 142], [334, 142], [368, 142], [420, 150]];
const dist2 = (a, b, x, y) => Math.hypot(a - x, b - y);

function vertexColor(pid, x, y, z, n) {
  const hd = META.hull_depth;
  if (pid === 'P01' || pid === 'P02') {
    for (const [px, py] of PORTHOLES) {
      const d = dist2(px, py, x, y);
      if (d < 5.4 && z > 30 && z < hd + 0.5) return C.glass;
      if (d < 8.4 && z > hd - 6.5) return C.gold;
    }
    if (dist2(440, 205, x, y) < 14.3 && z > hd - 12.5) return (dist2(440, 205, x, y) < 9 ? C.red : C.yellow);
    if (y >= META.deck - 2.2 && y <= META.bulwark_top + 0.3 && x > 175 && x < 413 && z <= META.bulwark_depth + 0.3) return C.cream;
    if (y > 160 && y < 196 && z > hd + 0.6) return C.red;
    const t = THREE.MathUtils.clamp((y - 104) / 110, 0, 1);
    return C.hullDark.clone().lerp(C.orange, 0.35 + 0.65 * t);
  }
  if (pid === 'P03') {
    if (z < 25.5 && z > 21.5 && y < 246 && y > 226) return x > 356 && x < 368 ? C.brown : C.glass;
    if (y > 252.5) return C.woodDark;
    return C.cream;
  }
  if (pid === 'P04') {
    const [y0, h, R] = META.crow;
    const r = Math.hypot(x - META.mast[0], z - META.mast[1]);
    if (y > y0 + h + 0.2) {
      const a = Math.atan2(x - META.mast[0], z - META.mast[1]);
      return Math.floor((a + Math.PI) / (Math.PI / 6)) % 2 ? C.red : C.yellow;
    }
    if (y > y0 + h - 3.2 || y < y0 + 3.2) return C.woodDark;
    if (r < R - 0.4 && y > y0 + 6 && y < y0 + 17) return C.glass;
    return C.cream;
  }
  if (pid === 'P15') {
    const [lx, ly] = META.lion, fz = META.face_z;
    const dx = x - lx, dy = y - ly, dz = z - fz;
    if (Math.hypot(dx, dy + 2, dz - 26) < 6.0) return C.brown;
    for (const sx of [-1, 1]) {
      if (Math.hypot(dx - sx * 12, dy - 7, dz - 22.5) < 5.6) return C.black;
      if (Math.hypot(dx - sx * 24, dy - 24, dz - 7) < 9.3 && dz > 4) return C.earIn;
    }
    for (const sx of [-1, 1]) if (Math.hypot(dx - sx * 8, dy + 9, dz - 17) < 11.3 && dz > 15) return C.muzzle;
    return C.yellow;
  }
  if (pid.startsWith('P2') && ['P21', 'P22', 'P23'].includes(pid)) {
    if (z > 12.2) return C.foam;
    if (z > 8.2) return C.seaLight;
    if (z > 4.2) return C.seaMid;
    return C.seaDeep;
  }
  if (pid === 'P26') {
    const c = META.chest;
    if (z > c.z1 + 0.3) return C.gold;
    return C.wood;
  }
  if (pid === 'P27') {
    const c = META.chest;
    if ((x > c.x0 + 4.8 && x < c.x0 + 11.2) || (x > c.x1 - 11.2 && x < c.x1 - 4.8)) return C.gold;
    return C.wood;
  }
  if (pid === 'P08') return z > 40.2 ? C.rope : C.woodDark;
  if (pid === 'W01') return C.boardEdge;
  return null;
}

// --------------------------------------------------------- matricák / festés
function jollyRogerCanvas(w, h) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d');
  g.translate(w / 2, h / 2 + h * 0.06);
  const s = w / 120;
  g.scale(s, s);
  g.lineCap = 'round'; g.lineJoin = 'round';
  // csontok
  for (const a of [0.62, -0.62]) {
    g.save(); g.rotate(a);
    g.fillStyle = '#ffffff'; g.strokeStyle = '#111'; g.lineWidth = 2.2;
    const bone = () => {
      g.beginPath(); g.rect(-44, -4.5, 88, 9);
      for (const ex of [-44, 44]) for (const ey of [-5, 5]) { g.moveTo(ex + 6, ey); g.arc(ex, ey, 6, 0, 7); }
    };
    bone(); g.stroke(); bone(); g.fill();
    g.restore();
  }
  // koponya
  g.fillStyle = '#ffffff'; g.strokeStyle = '#111'; g.lineWidth = 2.4;
  g.beginPath(); g.arc(0, -4, 25, 0, Math.PI * 2); g.moveTo(-15, 12); g.rect(-15, 8, 30, 16); g.stroke(); g.fill();
  g.fillStyle = '#111';
  for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 10, -2, 6.5, 7.5, 0, 0, 7); g.fill(); }
  g.beginPath(); g.moveTo(0, 6); g.lineTo(-3, 11); g.lineTo(3, 11); g.fill();
  g.lineWidth = 1.6; g.strokeStyle = '#111';
  for (const tx of [-9, -3, 3, 9]) { g.beginPath(); g.moveTo(tx, 16); g.lineTo(tx, 24); g.stroke(); }
  // szalmakalap
  g.fillStyle = '#f5c842'; g.strokeStyle = '#111'; g.lineWidth = 2.2;
  g.beginPath(); g.ellipse(0, -20, 40, 7.5, 0, 0, 7); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(-21, -21); g.bezierCurveTo(-21, -46, 21, -46, 21, -21); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = '#d0261f'; g.beginPath(); g.rect(-21, -28, 42, 7); g.fill(); g.stroke();
  return c;
}

function sailDecal() {
  const S = META.sail;
  const tex = new THREE.CanvasTexture(jollyRogerCanvas(1024, 1024));
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const w = 100, h = 100, cx = (S.x0 + S.x1) / 2, cy = (S.y0 + S.y1) / 2 + 2;
  const geo = new THREE.PlaneGeometry(w, h, 48, 48);
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i) + cx, y = p.getY(i) + cy;
    const u = (x - S.x0) / (S.x1 - S.x0), v = Math.min(1, Math.max(0, (y - S.y0) / (S.y1 - S.y0)));
    const z = S.back + S.t + S.billow * Math.sin(Math.PI * u) * (0.55 + 0.45 * Math.sin(Math.PI * Math.min(1, v * 1.15)));
    p.setXYZ(i, x, y, z + 0.25);
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.8, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.receiveShadow = true;
  return m;
}

function mapDecal() {
  const d = META.scroll;
  const c = document.createElement('canvas'); c.width = 512; c.height = 1024;
  const g = c.getContext('2d');
  g.strokeStyle = 'rgba(120,80,40,0.55)'; g.lineWidth = 3;
  g.strokeRect(18, 18, 476, 988);
  g.strokeStyle = 'rgba(190,40,30,0.75)'; g.lineWidth = 7; g.setLineDash([18, 12]);
  g.beginPath(); g.moveTo(30, 820); g.bezierCurveTo(200, 700, 330, 600, 480, 300); g.stroke(); g.setLineDash([]);
  g.fillStyle = 'rgba(110,140,70,0.6)';
  for (const [x, y, r] of [[90, 780, 30], [250, 640, 22], [400, 420, 34], [150, 300, 26], [380, 150, 20]]) { g.beginPath(); g.ellipse(x, y, r * 1.4, r, 0.3, 0, 7); g.fill(); }
  g.strokeStyle = 'rgba(90,60,30,0.7)'; g.lineWidth = 4;
  g.beginPath(); g.arc(420, 900, 50, 0, 7); g.stroke();
  g.beginPath(); g.moveTo(420, 840); g.lineTo(420, 960); g.moveTo(360, 900); g.lineTo(480, 900); g.stroke();
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const geo = new THREE.PlaneGeometry(d.x1 - d.x0 - 6, d.y1 - d.y0 - 6);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.9, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.position.set((d.x0 + d.x1) / 2, (d.y0 + d.y1) / 2, META.panel_z + 0.1);
  return m;
}

// ------------------------------------------------------------- ékszerek
const jewelry = new THREE.Group();
const goldM = new THREE.MeshStandardMaterial({ color: '#e7c06a', metalness: 1, roughness: 0.25 });
const silverM = new THREE.MeshStandardMaterial({ color: '#dfe3e8', metalness: 1, roughness: 0.2 });
const pearlM = new THREE.MeshStandardMaterial({ color: '#fbf6ee', roughness: 0.25, metalness: 0.1 });
const rubyM = new THREE.MeshStandardMaterial({ color: '#b3122a', roughness: 0.1, metalness: 0.2 });
const blueM = new THREE.MeshStandardMaterial({ color: '#2a63c9', roughness: 0.1, metalness: 0.2 });

function addNecklaces() {
  const yTop = META.yard[0] + 7, zH = META.yard[1] + 9;
  const lens = [120, 165, 140, 150, 125, 170];
  META.hooks.forEach((x, i) => {
    const L = lens[i], spread = 7 + (i % 3) * 2, m = i % 2 ? silverM : goldM;
    const bottom = new THREE.Vector3(x + (i % 2 ? 1 : -1), yTop - L, zH + 2);
    for (const sx of [-1, 1]) {
      const curve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(x, yTop, zH), new THREE.Vector3(x + sx * spread * 0.6, yTop - L * 0.35, zH + 1),
        new THREE.Vector3(x + sx * spread * 0.55, yTop - L * 0.8, zH + 1.6), bottom]);
      jewelry.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 60, 0.45, 6), m));
    }
    let pend;
    if (i % 3 === 0) pend = new THREE.Mesh(new THREE.CylinderGeometry(5, 5, 1.2, 32).rotateX(Math.PI / 2), m);
    else if (i % 3 === 1) { pend = new THREE.Mesh(new THREE.SphereGeometry(3.4, 24, 16), pearlM); }
    else {
      const hs = new THREE.Shape(); hs.moveTo(0, -5); hs.bezierCurveTo(-7, 1, -4, 6, 0, 3); hs.bezierCurveTo(4, 6, 7, 1, 0, -5);
      pend = new THREE.Mesh(new THREE.ExtrudeGeometry(hs, { depth: 1.2, bevelEnabled: true, bevelSize: 0.4, bevelThickness: 0.4 }), m);
    }
    pend.position.copy(bottom).add(new THREE.Vector3(0, -4.5, 0));
    jewelry.add(pend);
  });
}

function addEarrings(holes, seedBase) {
  const z = META.panel_z;
  let k = seedBase;
  const rnd = () => ((k = (k * 9301 + 49297) % 233280) / 233280);
  for (let i = 0; i < holes.length; i += 2) {
    if (rnd() > 0.42) continue;
    const kind = Math.floor(rnd() * 4);
    for (const [x, y] of [holes[i], holes[i + 1]]) {
      if (kind === 0) { const s = new THREE.Mesh(new THREE.SphereGeometry(1.9, 16, 12), goldM); s.position.set(x, y, z + 1.2); jewelry.add(s); }
      else if (kind === 1) { const s = new THREE.Mesh(new THREE.SphereGeometry(2.8, 20, 14), pearlM); s.position.set(x, y - 7, z + 3); jewelry.add(s);
        const w = new THREE.Mesh(new THREE.TorusGeometry(2.6, 0.35, 6, 20, Math.PI * 1.3), goldM); w.position.set(x, y - 2, z + 1.5); w.rotation.set(0, Math.PI / 2, -0.4); jewelry.add(w); }
      else if (kind === 2) { const t = new THREE.Mesh(new THREE.TorusGeometry(6.5, 0.7, 10, 40), goldM); t.position.set(x, y - 6.3, z + 0.8); t.rotation.y = 0.25; jewelry.add(t); }
      else { const s = new THREE.Mesh(new THREE.OctahedronGeometry(2.2), blueM); s.position.set(x, y, z + 1.4); jewelry.add(s); }
    }
  }
}

function addRingsAndTreasure() {
  const y0 = META.shelf_top;
  META.cones.forEach((x, i) => {
    const r = new THREE.Mesh(new THREE.TorusGeometry(8.7, 1.25, 12, 48), i === 1 ? silverM : goldM);
    r.rotation.x = Math.PI / 2; r.position.set(x, y0 + 21 + i * 3, META.cone_z); jewelry.add(r);
    const gem = new THREE.Mesh(new THREE.OctahedronGeometry(2.6), i === 2 ? blueM : rubyM);
    gem.position.set(x, y0 + 22 + i * 3, META.cone_z + 10.5); jewelry.add(gem);
  });
  const t = META.tray;
  for (let b = 0; b < 2; b++) {
    const cx = t.x0 + 30 + b * 40, cz = (t.z0 + t.z1) / 2;
    for (let a = 0; a < 26; a++) {
      const ang = a / 26 * Math.PI * 2;
      const p = new THREE.Mesh(new THREE.SphereGeometry(2.3, 12, 10), b ? pearlM : new THREE.MeshStandardMaterial({ color: '#141414', roughness: 0.3 }));
      p.position.set(cx + Math.cos(ang) * 18, y0 + 4.6, cz + Math.sin(ang) * 14); jewelry.add(p);
    }
  }
  const c = META.chest;
  for (let i = 0; i < 26; i++) {
    const coin = new THREE.Mesh(new THREE.CylinderGeometry(4, 4, 1, 20), goldM);
    coin.position.set(c.x0 + 8 + (i * 37 % 46), y0 + c.h - 4 + (i % 4) * 1.6, c.z0 + 7 + (i * 13 % 26));
    coin.rotation.set((i % 5) * 0.3, 0, (i % 3) * 0.25); jewelry.add(coin);
  }
  for (let a = 0; a < 18; a++) {
    const p = new THREE.Mesh(new THREE.SphereGeometry(2, 10, 8), pearlM);
    p.position.set(c.x0 + 6 + a * 2.6, y0 + c.h + 1 - Math.sin(a / 17 * Math.PI) * 14 * (a > 9 ? 1 : 0.2), c.z1 + 1 + (a > 9 ? 2 : 0));
    jewelry.add(p);
  }
}

// kötélzet (valódi 1 mm-es pamut/juta zsinór)
function addRigging() {
  const m = new THREE.MeshStandardMaterial({ color: '#cdb48a', roughness: 0.9 });
  const [mx, mz] = META.mast, cy = META.crow[0];
  const lines = [
    [[150, 226, 20], [mx - 6, cy + 2, mz]],
    [[464, 254, 20], [mx + 6, cy + 2, mz]],
  ];
  for (const [a, b] of lines) {
    const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b);
    const mid = va.clone().lerp(vb, 0.5).add(new THREE.Vector3(0, -3, 0));
    const t = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(va, mid, vb), 40, 0.55, 6), m);
    t.castShadow = true; scene.add(t);
  }
}
addRigging();
addNecklaces();
addEarrings(META.jib_holes, 7);
addEarrings(META.scroll_holes, 31);
addRingsAndTreasure();
jewelry.traverse((o) => { if (o.isMesh) { o.castShadow = true; } });
scene.add(jewelry);

// -------------------------------------------------------------- modell
const pickables = [];
const bin = Uint8Array.from(atob(GLB_B64), (c) => c.charCodeAt(0)).buffer;
new GLTFLoader().parse(bin, '', (gltf) => {
  gltf.scene.updateMatrixWorld(true);
  const meshes = [];
  gltf.scene.traverse((o) => { if (o.isMesh) meshes.push(o); });
  for (const o of meshes) {
    let pid = o.name;
    let p = o.parent; while (!META.names[pid] && !META.names[pid?.split('_')[0]] && p) { pid = p.name; p = p.parent; }
    pid = META.names[pid] ? pid : pid.split('_')[0] === 'P24' ? 'P24' : pid;
    const geo = o.geometry.clone().applyMatrix4(o.matrixWorld);
    geo.computeVertexNormals();
    const pos = geo.attributes.position, nrm = geo.attributes.normal;
    const ck = META.part_colors[pid] || META.extra_colors[pid] || 'cream';
    const base = col(ck);
    const colors = new Float32Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++) {
      const c = vertexColor(pid, pos.getX(i), pos.getY(i), pos.getZ(i), nrm) || base;
      colors[i * 3] = c.r; colors[i * 3 + 1] = c.g; colors[i * 3 + 2] = c.b;
    }
    geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
    const metal = pid.startsWith('H') || pid === 'W05';
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: metal ? 0.3 : (pid.startsWith('W') ? 0.7 : 0.55), metalness: metal ? 1 : 0 });
    const m = new THREE.Mesh(geo, mat);
    m.castShadow = pid !== 'W01'; m.receiveShadow = true;
    m.userData.pid = pid;
    scene.add(m);
    if (pid !== 'W01') pickables.push(m);
  }
  scene.add(sailDecal());
  scene.add(mapDecal());
  setView(window.location.hash.slice(1) || 'front');
  document.body.dataset.ready = '1';
});

// --------------------------------------------------------- UI
const VIEWS = {
  front: { pos: [275, 225, 1080], target: [275, 225, 20] },
  angle: { pos: [-140, 380, 800], target: [275, 215, 20] },
  side: { pos: [880, 260, 520], target: [275, 215, 30] },
  lion: { pos: [40, 210, 330], target: [130, 180, 40] },
  sail: { pos: [330, 330, 420], target: [300, 300, 30] },
  shelf: { pos: [380, 180, 380], target: [380, 70, 40] },
};
function setView(name) {
  const v = VIEWS[name] || VIEWS.front;
  camera.position.set(...v.pos); controls.target.set(...v.target); controls.update();
}
window.setView = setView;
document.querySelectorAll('[data-view]').forEach((b) => b.addEventListener('click', () => setView(b.dataset.view)));
const jt = document.getElementById('jewelry');
if (jt) jt.addEventListener('change', () => { jewelry.visible = jt.checked; });
window.setJewelry = (v) => { jewelry.visible = v; if (jt) jt.checked = v; };

const tip = document.getElementById('tip');
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2();
renderer.domElement.addEventListener('pointermove', (e) => {
  const r = renderer.domElement.getBoundingClientRect();
  mouse.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mouse, camera);
  const hit = ray.intersectObjects(pickables, false)[0];
  if (hit && tip) {
    const pid = hit.object.userData.pid;
    tip.textContent = `${pid} · ${META.names[pid] || ''}`;
    tip.style.left = `${e.clientX - r.left + 14}px`; tip.style.top = `${e.clientY - r.top + 14}px`; tip.style.opacity = 1;
  } else if (tip) tip.style.opacity = 0;
});

function resize() {
  const w = app.clientWidth, h = app.clientHeight;
  renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
}
window.addEventListener('resize', resize); resize();
renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); });
