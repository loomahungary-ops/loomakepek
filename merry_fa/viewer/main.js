// Going Merry ékszertartó – 3D látványterv (three.js)
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const META = window.SUNNY_META;
const GLB_B64 = window.SUNNY_GLB;
const [BW, BH, BT, BR] = META.board;
const SH = META.ship;
const toOld = (x, y, z) => [(x - SH.tx) / SH.s, (y - SH.ty) / SH.s, z / SH.s];
const SHIP_IDS = new Set(['M01','M02','M03','M04','M05','M06','M07','M10','M11','M12','M13','M14','M30','M31','M32','M33','M34','M35','M36']);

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
controls.target.set(BW / 2, BH / 2, 15);
controls.enableDamping = true;

// fal
function tileTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 1024;
  const g = c.getContext('2d');
  g.fillStyle = '#cfccc6'; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(${Math.random() < 0.5 ? '255,255,255' : '90,90,90'},0.04)`; g.fillRect(Math.random() * 1024, Math.random() * 1024, 3, 3); }
  g.fillStyle = '#e9e6e0'; g.fillRect(0, 0, 1024, 6); g.fillRect(0, 0, 6, 1024);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2400 / 300, 1600 / 300);
  t.colorSpace = THREE.SRGBColorSpace; return t;
}
const wall = new THREE.Mesh(new THREE.PlaneGeometry(2400, 1600), new THREE.MeshStandardMaterial({ map: tileTexture(), roughness: 0.35 }));
wall.position.set(BW / 2, BH / 2, -BT - 1.05);
wall.receiveShadow = true;
scene.add(wall);

scene.add(new THREE.HemisphereLight('#fff6ea', '#5b4a3a', 0.8));
const key = new THREE.DirectionalLight('#fff1dc', 2.4);
key.position.set(-200, 520, 520);
key.target.position.set(BW / 2, BH / 2, 0);
key.castShadow = true;
key.shadow.mapSize.set(4096, 4096);
Object.assign(key.shadow.camera, { left: -360, right: 360, top: 360, bottom: -360, near: 100, far: 2000 });
key.shadow.bias = -0.0004;
key.shadow.normalBias = 0.6;
scene.add(key, key.target);
const fill = new THREE.DirectionalLight('#cfe2ff', 0.5);
fill.position.set(900, 300, 500);
scene.add(fill);

// ----------------------------------------------------------- festett falap
function paintedBoardTexture() {
  const W = 1800, H = 1200, s = W / BW;
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  const Y = (y) => H - y * s, X = (x) => x * s;
  const horizon = 122;
  let gr = g.createLinearGradient(0, Y(BH), 0, Y(horizon));
  gr.addColorStop(0, '#2f6fc0'); gr.addColorStop(0.55, '#5c9ad8'); gr.addColorStop(1, '#a9d3f3');
  g.fillStyle = gr; g.fillRect(0, 0, W, Y(horizon));
  gr = g.createLinearGradient(0, Y(horizon), 0, H);
  gr.addColorStop(0, '#2b78c2'); gr.addColorStop(1, '#0d3a78');
  g.fillStyle = gr; g.fillRect(0, Y(horizon), W, H);
  const cloud = (cx, cy, sc) => {
    const puffs = [[0, 0, 22], [24, 6, 18], [-24, 4, 16], [12, 16, 16], [-10, 14, 14], [40, -2, 12], [-40, -2, 11]];
    g.fillStyle = 'rgba(200,218,238,0.95)';
    for (const [dx, dy, r] of puffs) { g.beginPath(); g.arc(X(cx + dx * sc + 2), Y(cy + dy * sc - 3), r * sc * s, 0, 7); g.fill(); }
    g.fillStyle = '#ffffff';
    for (const [dx, dy, r] of puffs) { g.beginPath(); g.arc(X(cx + dx * sc), Y(cy + dy * sc), r * sc * s * 0.92, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(200,218,238,0.9)'; g.fillRect(X(cx - 52 * sc), Y(cy - 4 * sc), 104 * sc * s, 6 * sc * s);
  };
  cloud(130, 280, 0.5); cloud(290, 286, 0.45); cloud(205, 150, 0.3); cloud(110, 248, 0.32); cloud(300, 250, 0.36);
  // tenger: ecsetvonások + habos hullámok
  for (let y = 12; y < horizon - 4; y += 9) {
    g.strokeStyle = `rgba(150,200,245,${0.25 + 0.3 * (y / horizon)})`; g.lineWidth = 3;
    g.beginPath();
    for (let x = 0; x <= BW; x += 3) {
      const yy = y + 2.2 * Math.sin(x / 11 + y * 1.7);
      if (x === 0) g.moveTo(X(x), Y(yy)); else g.lineTo(X(x), Y(yy));
    }
    g.stroke();
  }
  for (let row = 0; row < 3; row++) {
    const yb = 104 - row * 22, per = 46 - row * 6;
    for (let x0 = -per + row * 13; x0 < BW + per; x0 += per) {
      g.fillStyle = 'rgba(255,255,255,0.92)';
      g.beginPath();
      g.moveTo(X(x0), Y(yb));
      g.quadraticCurveTo(X(x0 + per * 0.45), Y(yb + 10 - row * 2), X(x0 + per * 0.62), Y(yb + 3));
      g.quadraticCurveTo(X(x0 + per * 0.5), Y(yb + 4), X(x0 + per * 0.55), Y(yb));
      g.closePath(); g.fill();
      g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 2.5;
      g.beginPath(); g.moveTo(X(x0 + per * 0.62), Y(yb + 3)); g.quadraticCurveTo(X(x0 + per * 0.85), Y(yb - 1), X(x0 + per * 1.1), Y(yb + 1)); g.stroke();
    }
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
{
  const r = BR, shp = new THREE.Shape();
  shp.moveTo(r, 0); shp.lineTo(BW - r, 0); shp.quadraticCurveTo(BW, 0, BW, r); shp.lineTo(BW, BH - r);
  shp.quadraticCurveTo(BW, BH, BW - r, BH); shp.lineTo(r, BH); shp.quadraticCurveTo(0, BH, 0, BH - r);
  shp.lineTo(0, r); shp.quadraticCurveTo(0, 0, r, 0);
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(shp, { depth: BT - 0.2, bevelEnabled: true, bevelSize: 0.6, bevelThickness: 0.6, bevelSegments: 3, curveSegments: 16 }),
    new THREE.MeshStandardMaterial({ color: '#c9a77c', roughness: 0.7 }));
  body.position.z = -BT + 0.6 - 0.6; body.castShadow = true; body.receiveShadow = true; scene.add(body);
  const geo = new THREE.ShapeGeometry(shp, 24);
  const uv = geo.attributes.uv, pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / BW, pos.getY(i) / BH);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: paintedBoardTexture(), roughness: 0.8 }));
  m.position.z = 0.05 + 0.4; m.receiveShadow = true; scene.add(m);
}

// ------------------------------------------------ alkatrész-színezési szabályok
const C = {
  hull: col('hull'), hullDark: hex('#7a4a26'), red: col('red'), cream: col('cream'), gold: col('gold'),
  glass: hex('#1b3550'), black: col('black'), brown: hex('#4a2b17'), yellow: col('yellow'),
  white: col('white'), seaDeep: hex('#1c5ea8'), seaMid: hex('#3c88cf'), seaLight: hex('#7cbcf0'),
  rope: hex('#c9a46c'), wood: col('wood'), woodDark: col('wood_dark'), boardEdge: hex('#7a5634'), muzzle: hex('#fff1cf'),
  pink: hex('#e5866f'), earIn: hex('#d9822b'), orange: hex('#f08a1c'), leaf: hex('#3f7f2c'), pot: hex('#a8542d'),
};
const ORANGES = [];
for (const [tx, ty] of META.trees) for (const [dx, dy] of [[0, 0], [-4.5, 2.5], [4.5, 2], [-2.5, -4.5], [3, -4], [-6, -2], [6.2, -1.5], [1.5, 5.5]]) {
  ORANGES.push([tx + dx, ty + 22 + dy, 10 + Math.sqrt(9.5 ** 2 - dx * dx - dy * dy) - 0.45]);
}
function vertexColor(pid, X, Y, Z) {
  let [x, y, z] = SHIP_IDS.has(pid) ? toOld(X, Y, Z) : [X, Y, Z];
  const hd = META.hull_depth;
  if (pid === 'M35' || pid === 'M36') {
    for (const [ox, oy, oz] of ORANGES) if (Math.hypot(x - ox, y - oy, z - oz) < 2.15) return C.orange;
    const [tx, ty] = META.trees[pid === 'M35' ? 0 : 1];
    if (y < ty + 7.6) return C.pot;
    if (y < ty + 13.5 && Math.abs(x - tx) < 2) return C.brown;
    return C.leaf;
  }
  if (pid === 'M31' || pid === 'M30') return C.woodDark;
  if (pid === 'M01' || pid === 'M02') {
    for (const px of [196, 300]) {
      const d = Math.hypot(px - x, 72 - y);
      if (d < 4.4 && z < hd + 0.5) return C.black;
      if (d < 6.7 && z > hd - 5.5) return C.woodDark;
    }
    if (x > 338 && x < 378 && y > 117 && y < 137 && z < hd - 1.5) return C.glass;
    if (y >= META.deck - 2.2 && y <= META.bulwark_top + 0.3 && x > 139 && x < 331 && z <= META.bulwark_depth + 0.3) return C.white;
    if (y >= META.castle_top - 1.2 && x > 333 && z <= META.bulwark_depth - 3.7) return C.white;
    if (z > hd + 0.4 && y > 89 && y < 108) return C.white;
    const t = THREE.MathUtils.clamp((y - 37) / 80, 0, 1);
    return C.hullDark.clone().lerp(C.hull, 0.4 + 0.6 * t);
  }
  if (pid === 'M12') {
    const [sx0, sy0] = META.sheep, zc = META.sheep_z0 + META.sheep_r * 0.45;
    for (const s of [-1, 1]) {
      if (Math.hypot(x - (sx0 + s * 8), y - (sy0 + 6), z - (zc + META.sheep_r * 0.93)) < 3.3) return C.black;
      if (Math.hypot(x - (sx0 + s * 4.2), y - (sy0 - 12.5), z - (zc + 20.4)) < 2.1) return C.brown;
    }
    return C.white;
  }
  if (pid === 'M26') return z > META.chest.z1 + 0.3 ? C.gold : C.wood;
  if (pid === 'M27') {
    const c = META.chest;
    if ((x > c.x0 + 4.4 && x < c.x0 + 9.6) || (x > c.x1 - 9.6 && x < c.x1 - 4.4)) return C.gold;
    return C.wood;
  }
  if (pid === 'M07') return z > 33.2 ? C.rope : C.woodDark;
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

function flagDecal() {
  const tex = new THREE.CanvasTexture(jollyRogerCanvas(512, 512));
  tex.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(15, 15), new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.8, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.position.set(META.flag[0], META.flag[1], META.flag[2] + 0.15);
  return m;
}

function sailDecal() {
  const S = META.sail;
  const tex = new THREE.CanvasTexture(jollyRogerCanvas(1024, 1024));
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const w = 58, h = 58, cx = (S.x0 + S.x1) / 2, cy = (S.y0 + S.y1) / 2 + 1;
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
  const yTop = META.hook_y, zH = META.hook_z;
  const lens = [70, 118, 92, 96, 124, 74];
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
    const r = new THREE.Mesh(new THREE.TorusGeometry(8.6, 1.2, 12, 48), i === 1 ? silverM : goldM);
    r.rotation.x = Math.PI / 2; r.position.set(x, y0 + 7 + i * 3, META.cone_z); jewelry.add(r);
    const gem = new THREE.Mesh(new THREE.OctahedronGeometry(2.6), i === 2 ? blueM : rubyM);
    gem.position.set(x, y0 + 8 + i * 3, META.cone_z + 10.2); jewelry.add(gem);
  });
  const t = META.tray;
  for (let b = 0; b < 1; b++) {
    const cx = (t.x0 + t.x1) / 2, cz = (t.z0 + t.z1) / 2;
    for (let a = 0; a < 22; a++) {
      const ang = a / 22 * Math.PI * 2;
      const p = new THREE.Mesh(new THREE.SphereGeometry(2.1, 12, 10), pearlM);
      p.position.set(cx + Math.cos(ang) * 15, y0 + 4.2, cz + Math.sin(ang) * 11); jewelry.add(p);
    }
  }
  const c = META.chest;
  for (let i = 0; i < 20; i++) {
    const coin = new THREE.Mesh(new THREE.CylinderGeometry(3.5, 3.5, 0.9, 20), goldM);
    coin.position.set(c.x0 + 6 + (i * 37 % 38), y0 + c.h - 3.5 + (i % 4) * 1.4, c.z0 + 6 + (i * 13 % 18));
    coin.rotation.set((i % 5) * 0.3, 0, (i % 3) * 0.25); jewelry.add(coin);
  }
  for (let a = 0; a < 15; a++) {
    const p = new THREE.Mesh(new THREE.SphereGeometry(1.8, 10, 8), pearlM);
    p.position.set(c.x0 + 5 + a * 2.6, y0 + c.h + 1 - Math.sin(a / 17 * Math.PI) * 14 * (a > 9 ? 1 : 0.2), c.z1 + 1 + (a > 9 ? 2 : 0));
    jewelry.add(p);
  }
}

// kötélzet (valódi 1 mm-es pamut/juta zsinór)
function addRigging() {
  const m = new THREE.MeshStandardMaterial({ color: '#cdb48a', roughness: 0.9 });
  const [mx, mz] = META.mast, cy = META.crow[0];
  const lines = [
    [[124, 118, 16], [mx - 4, cy + 1, mz]],
    [[384, 150, 16], [mx + 4, cy + 1, mz]],
  ];
  for (const [a, b] of lines) {
    const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b);
    const mid = va.clone().lerp(vb, 0.5).add(new THREE.Vector3(0, -3, 0));
    const t = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(va, mid, vb), 40, 0.45 / SH.s, 6), m);
    t.castShadow = true; shipGroup.add(t); RIGGING.push(t);
  }
}
const shipGroup = new THREE.Group();
shipGroup.scale.setScalar(SH.s); shipGroup.position.set(SH.tx, SH.ty, 0);
scene.add(shipGroup);
const RIGGING = [];
addRigging();
addNecklaces();
addEarrings(META.jib_holes, 7);
addEarrings(META.scroll_holes, 31);
addRingsAndTreasure();
jewelry.traverse((o) => { if (o.isMesh) { o.castShadow = true; } });
scene.add(jewelry);

// -------------------------------------------------------------- modell
const pickables = [];
const DECALS = {};
// ---------------------------------------------- összeszerelési lépések (útmutatóhoz)
const mounts = new THREE.Group(), screwsG = new THREE.Group();
scene.add(mounts, screwsG);
function buildMounts() {
  const sm = new THREE.MeshStandardMaterial({ color: '#111', roughness: 0.6 });
  const mm = new THREE.MeshStandardMaterial({ color: '#cfd3d8', metalness: 1, roughness: 0.3 });
  const hm = new THREE.MeshStandardMaterial({ color: '#ff3b30', emissive: '#ff3b30', emissiveIntensity: 0.6 });
  for (const [pid, pts] of Object.entries(META.points || {})) for (const [x, y, scr] of pts) {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(2.95, 2.95, 2.0, 24).rotateX(Math.PI / 2), sm);
    c.position.set(x, y, 1.0); c.userData.pid = pid; mounts.add(c);
    if (scr) {
      const h = new THREE.Mesh(new THREE.CylinderGeometry(2.9, 1.5, 1.6, 24).rotateX(-Math.PI / 2), mm);
      h.position.set(x, y, -BT - 0.6); h.userData.pid = pid; screwsG.add(h);
      const ring = new THREE.Mesh(new THREE.TorusGeometry(5, 0.7, 8, 32), hm);
      ring.position.set(x, y, -BT - 1.2); ring.userData.pid = pid; screwsG.add(ring);
    }
  }
  for (const [x, y] of META.posts || []) {
    const c = new THREE.Mesh(new THREE.CircleGeometry(2.0, 20), new THREE.MeshBasicMaterial({ color: '#7a3cc4' }));
    c.position.set(x, y, 0.6); mounts.add(c);
  }
}
const hiMat = new Map();
window.stage = (o) => {
  const show = new Set(o.show || []), hi = new Set(o.hi || []), ex = o.explode || {};
  for (const m of pickables) {
    const base = m.userData.pid.split('_')[0];
    m.visible = show.has(base) || show.has(m.userData.pid);
    const off = ex[base] || [0, 0, 0];
    m.position.set(...off);
    m.material.emissive = new THREE.Color(hi.has(base) ? '#ff7a00' : '#000000');
    m.material.emissiveIntensity = hi.has(base) ? 0.35 : 0;
  }
  for (const k of Object.keys(DECALS)) {
    DECALS[k].visible = show.has(k);
    const off = ex[k] || [0, 0, 0];
    if (!DECALS[k].userData.p0) DECALS[k].userData.p0 = DECALS[k].position.clone();
    const sc = k === 'M16' ? 1 : SH.s;
    DECALS[k].position.copy(DECALS[k].userData.p0).add(new THREE.Vector3(off[0] / sc, off[1] / sc, off[2] / sc));
  }
  for (const r of RIGGING) r.visible = !!o.rigging;
  mounts.visible = o.sleeves !== false;
  for (const c of mounts.children) c.visible = o.sleeves !== false && (!c.userData.pid || !show.has(c.userData.pid) || o.sleevesAll);
  screwsG.visible = !!o.screws;
  jewelry.visible = !!o.jewelry;
  if (o.cam) { camera.position.set(...o.cam.pos); controls.target.set(...o.cam.target); controls.update(); }
};
const bin = Uint8Array.from(atob(GLB_B64), (c) => c.charCodeAt(0)).buffer;
new GLTFLoader().parse(bin, '', (gltf) => {
  gltf.scene.updateMatrixWorld(true);
  const meshes = [];
  gltf.scene.traverse((o) => { if (o.isMesh) meshes.push(o); });
  for (const o of meshes) {
    let pid = o.name;
    let p = o.parent; while (!META.part_colors[pid] && p) { pid = p.name; p = p.parent; }
    const geo = o.geometry.clone().applyMatrix4(o.matrixWorld);
    geo.computeVertexNormals();
    const pos = geo.attributes.position, nrm = geo.attributes.normal;
    const ck = META.part_colors[pid] || 'cream';
    const base = col(ck);
    const colors = new Float32Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++) {
      const c = vertexColor(pid, pos.getX(i), pos.getY(i), pos.getZ(i)) || base;
      colors[i * 3] = c.r; colors[i * 3 + 1] = c.g; colors[i * 3 + 2] = c.b;
    }
    geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
    const petg = pid.startsWith('H');
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: petg ? 0.55 : 0.62, metalness: 0 });
    const m = new THREE.Mesh(geo, mat);
    m.castShadow = true; m.receiveShadow = true;
    m.userData.pid = pid;
    scene.add(m);
    pickables.push(m);
  }
  DECALS.M10 = sailDecal(); shipGroup.add(DECALS.M10);
  DECALS.M04 = flagDecal(); shipGroup.add(DECALS.M04);
  DECALS.M16 = mapDecal(); scene.add(DECALS.M16);
  buildMounts();
  setView(window.location.hash.slice(1) || 'front');
  document.body.dataset.ready = '1';
});

// --------------------------------------------------------- UI
const VIEWS = {
  front: { pos: [BW / 2, 150, 950], target: [BW / 2, 150, 15] },
  angle: { pos: [-190, 300, 720], target: [BW / 2, 145, 15] },
  side: { pos: [700, 190, 400], target: [BW / 2, 150, 20] },
  lion: { pos: [20, 200, 250], target: [105, 175, 35] },
  sail: { pos: [250, 250, 320], target: [BW / 2, 195, 25] },
  shelf: { pos: [300, 120, 320], target: [BW / 2, 60, 30] },
  back: { pos: [BW / 2, 150, -800], target: [BW / 2, 150, 0] },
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
    tip.textContent = `${pid.split('_')[0] === 'M24' ? 'M24' : pid} · ${META.names[pid] || META.names[pid.split('_')[0]] || 'Gyűrűkúp'}`;
    tip.style.left = `${e.clientX - r.left + 14}px`; tip.style.top = `${e.clientY - r.top + 14}px`; tip.style.opacity = 1;
  } else if (tip) tip.style.opacity = 0;
});

function resize() {
  const w = app.clientWidth, h = app.clientHeight;
  renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
}
window.addEventListener('resize', resize); resize();
renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); });
