import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RectAreaLightUniformsLib } from 'three/addons/lights/RectAreaLightUniformsLib.js';

const S = 0.01;
export const P = (x, y, z) => new THREE.Vector3(x * S, z * S, -y * S);

// ---------- seeded rng ----------
function rng(seed) { let s = seed >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }

// ---------- textures ----------
function cv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tex(c, rep = true, srgb = true) {
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = rep ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping;
  t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
}
function floorTex() {
  const [c, g] = cv(2048, 2048), r = rng(3);
  const pw = 2048 / 10; // 20cm planks over 2m
  for (let i = 0; i < 10; i++) {
    let y = -r() * 300;
    while (y < 2048) {
      const len = 500 + r() * 700, h = 36 + r() * 8, l = 66 + r() * 7 - h * 0.0, s = 38 + r() * 12;
      g.fillStyle = `hsl(${h - 8},${s}%,${l}%)`;
      g.fillRect(i * pw, y, pw, len);
      for (let k = 0; k < 90; k++) {   // grain
        g.strokeStyle = `rgba(${90 + r() * 40},${60 + r() * 30},${30},${0.03 + r() * 0.08})`;
        g.lineWidth = 0.6 + r() * 1.4;
        const x = i * pw + r() * pw; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + (r() - .5) * 8, y + len * .3, x + (r() - .5) * 8, y + len * .6, x + (r() - .5) * 6, y + len); g.stroke();
      }
      g.fillStyle = 'rgba(70,45,20,0.55)'; g.fillRect(i * pw, y, pw, 2);
      y += len;
    }
    g.fillStyle = 'rgba(70,45,20,0.45)'; g.fillRect(i * pw, 0, 2, 2048);
  }
  return tex(c);
}
function woodTex(base = [205, 165, 112], seed = 5, dark = 0.12) {
  const [c, g] = cv(1024, 1024), r = rng(seed);
  g.fillStyle = `rgb(${base})`; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 700; i++) {
    const x = r() * 1024, w = 0.5 + r() * 2.2, a = r() * dark;
    g.strokeStyle = `rgba(80,50,20,${a})`; g.lineWidth = w; g.beginPath(); g.moveTo(x, 0);
    g.bezierCurveTo(x + (r() - .5) * 30, 300, x + (r() - .5) * 30, 700, x + (r() - .5) * 20, 1024); g.stroke();
  }
  return tex(c);
}
function noiseTex(base, amp = 10, seed = 1, size = 512, weave = false) {
  const [c, g] = cv(size, size), r = rng(seed);
  g.fillStyle = base; g.fillRect(0, 0, size, size);
  const id = g.getImageData(0, 0, size, size), d = id.data;
  for (let i = 0; i < d.length; i += 4) { const n = (r() - .5) * amp * 2; d[i] += n; d[i + 1] += n; d[i + 2] += n; }
  g.putImageData(id, 0, 0);
  if (weave) { g.globalAlpha = .22; g.strokeStyle = '#000'; g.lineWidth = 1; for (let i = 0; i < size; i += 4) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, size); g.stroke(); g.beginPath(); g.moveTo(0, i); g.lineTo(size, i); g.stroke(); } g.globalAlpha = 1; }
  return tex(c);
}
function pavingTex() {
  const [c, g] = cv(1024, 1024), r = rng(9);
  g.fillStyle = '#8f8a80'; g.fillRect(0, 0, 1024, 1024);
  const cells = []; for (let i = 0; i < 70; i++) cells.push([r() * 1024, r() * 1024]);
  const id = g.getImageData(0, 0, 1024, 1024), d = id.data;
  for (let y = 0; y < 1024; y += 2) for (let x = 0; x < 1024; x += 2) {
    let b = 1e9, b2 = 1e9, bi = 0;
    for (let i = 0; i < cells.length; i++) for (const ox of [-1024, 0, 1024]) for (const oy of [-1024, 0, 1024]) {
      const dx = x - cells[i][0] - ox, dy = y - cells[i][1] - oy, dd = dx * dx + dy * dy;
      if (dd < b) { b2 = b; b = dd; bi = i; } else if (dd < b2) b2 = dd;
    }
    const edge = Math.sqrt(b2) - Math.sqrt(b);
    const sh = 150 + ((bi * 37) % 40) - (edge < 5 ? 55 : 0);
    for (let yy = 0; yy < 2; yy++) for (let xx = 0; xx < 2; xx++) { const k = ((y + yy) * 1024 + x + xx) * 4; d[k] = sh; d[k + 1] = sh - 4; d[k + 2] = sh - 10; d[k + 3] = 255; }
  }
  g.putImageData(id, 0, 0); return tex(c);
}
function artTex(seed, pal) {
  const [c, g] = cv(512, 384), r = rng(seed);
  g.fillStyle = pal[0]; g.fillRect(0, 0, 512, 384);
  for (let i = 0; i < 5; i++) { g.fillStyle = pal[1 + (i % (pal.length - 1))]; g.beginPath(); g.ellipse(r() * 512, 200 + r() * 180, 90 + r() * 160, 40 + r() * 90, 0, 0, 7); g.fill(); }
  g.fillStyle = pal[1]; g.beginPath(); g.moveTo(40, 380); g.lineTo(200, 150); g.lineTo(360, 380); g.fill();
  return tex(c, false);
}
function skyTex() {
  const [c, g] = cv(16, 512);
  const gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, '#5f9bd1'); gr.addColorStop(.42, '#a9cdea'); gr.addColorStop(.5, '#e8eef2'); gr.addColorStop(.5001, '#9aa58a'); gr.addColorStop(1, '#7f8f6d');
  g.fillStyle = gr; g.fillRect(0, 0, 16, 512);
  const t = tex(c, false); t.mapping = THREE.EquirectangularReflectionMapping; return t;
}

// ---------- materials ----------
export function makeMaterials() {
  const M = {};
  const oakT = woodTex([205, 165, 112], 5), oakDarkT = woodTex([160, 120, 78], 8, .2);
  const fl = floorTex(); fl.repeat.set(1, 1);
  const rough = (c, r = .9, extra = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 0, ...extra });
  const plaster = noiseTex('#f1ede4', 4, 2, 512);
  M.plaster = rough('#fff', .95, { map: plaster, bumpMap: plaster, bumpScale: .3 });
  M.plasterWarm = rough('#fff', .95, { map: noiseTex('#e9e3d6', 4, 4), });
  M.ceiling = rough('#fbf9f3', .98);
  M.floor = new THREE.MeshStandardMaterial({ map: fl, roughness: .55, metalness: 0 }); M.floor.userData.tile = 2;
  M.slab = rough('#a9a69f', .95);
  M.poche = new THREE.MeshStandardMaterial({ color: '#4b4b50', roughness: 1, emissive: '#232326' });
  M.oak = new THREE.MeshStandardMaterial({ map: oakT, roughness: .5 });
  M.oakDark = new THREE.MeshStandardMaterial({ map: oakDarkT, roughness: .5 });
  M.beam = new THREE.MeshStandardMaterial({ map: woodTex([196, 160, 112], 21, .18), roughness: .65 });
  M.sage = rough('#aab5a1', .6);
  M.sageDeep = rough('#8e9c87', .6);
  M.white = rough('#f4f2ec', .55);
  M.whitePaint = rough('#f8f6f1', .75);
  M.black = new THREE.MeshStandardMaterial({ color: '#1f2023', roughness: .45, metalness: .6 });
  M.brass = new THREE.MeshStandardMaterial({ color: '#b08a4f', roughness: .35, metalness: .9 });
  M.stone = new THREE.MeshStandardMaterial({ color: '#f1efe9', roughness: .25, metalness: 0 });
  M.glass = new THREE.MeshPhysicalMaterial({ color: '#dfeaef', roughness: 0.02, metalness: 0, transparent: true, opacity: .16, envMapIntensity: 1.4, side: THREE.DoubleSide });
  const fab = (c, s) => new THREE.MeshStandardMaterial({ color: '#fff', map: noiseTex(c, 9, s, 512, true), bumpMap: noiseTex('#808080', 30, s + 3, 256, true), bumpScale: .8, roughness: 1 });
  M.oat = fab('#d3c8b2', 11); M.oatDark = fab('#c8bca5', 12); M.oatLight = fab('#ddd2bd', 13);
  M.boucle = fab('#d8cfbf', 14); M.linen = fab('#ece5d6', 15);
  M.terra = fab('#b5724e', 16); M.sagef = fab('#8e9b7d', 17); M.blue = fab('#7d8fa0', 18); M.mustard = fab('#c4964a', 19);
  M.stoolSeat = fab('#d9cdb5', 20);
  M.rug = new THREE.MeshStandardMaterial({ map: noiseTex('#e1d6bf', 14, 22, 512, true), roughness: 1 });
  M.rattan = new THREE.MeshStandardMaterial({ color: '#c09a62', roughness: .8, side: THREE.DoubleSide, map: noiseTex('#c09a62', 20, 23, 256, true) });
  M.ceramic = rough('#e0d9ca', .35);
  M.ceramicDark = rough('#8d8776', .4);
  M.pot = rough('#b9a58a', .8);
  M.leaf = [0x7c8f6a, 0x8da07a, 0x6a7d5a, 0x9bb08b, 0x778a63].map(c => new THREE.MeshStandardMaterial({ color: c, roughness: .6, side: THREE.DoubleSide }));
  M.glow = new THREE.MeshStandardMaterial({ color: '#fff4d6', emissive: '#ffd9a0', emissiveIntensity: 2.2, roughness: .6 });
  M.opal = new THREE.MeshStandardMaterial({ color: '#fff6e0', emissive: '#ffe2ae', emissiveIntensity: 1.6, roughness: .3 });
  M.shade = new THREE.MeshStandardMaterial({ color: '#efe6d0', emissive: '#ffd9a0', emissiveIntensity: .7, roughness: 1, side: THREE.DoubleSide });
  M.paving = new THREE.MeshStandardMaterial({ map: pavingTex(), roughness: .9 }); M.paving.userData.tile = 3;
  M.grass = new THREE.MeshStandardMaterial({ map: noiseTex('#6f8559', 18, 30, 512), roughness: 1 }); M.grass.userData.tile = 2;
  M.hedge = new THREE.MeshStandardMaterial({ map: noiseTex('#3f5a35', 30, 31, 512), roughness: 1 }); M.hedge.userData.tile = 1.5;
  M.trunk = rough('#6b5640', .9);
  M.door = new THREE.MeshStandardMaterial({ map: (() => { const t = woodTex([190, 150, 100], 41, .22); return t; })(), roughness: .55 });
  return M;
}

// ---------- builder ----------
export function buildHouse(opts = {}) {
  const cut = opts.cut || null; // 'N' | 'E' | null
  const M = makeMaterials();
  const root = new THREE.Group();
  const lights = [];
  const cutLimit = cut === 'N' ? 0 : cut === 'E' ? 1037 : null;

  function remapUV(geo, c, tile) {
    const pos = geo.attributes.position, nor = geo.attributes.normal, uv = geo.attributes.uv;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i) + c.x, y = pos.getY(i) + c.y, z = pos.getZ(i) + c.z;
      const ax = Math.abs(nor.getX(i)), ay = Math.abs(nor.getY(i)), az = Math.abs(nor.getZ(i));
      if (ay >= ax && ay >= az) uv.setXY(i, x / tile, z / tile);
      else if (ax >= az) uv.setXY(i, z / tile, y / tile);
      else uv.setXY(i, x / tile, y / tile);
    }
    uv.needsUpdate = true;
  }
  function add(m, cast = true, recv = true) { m.castShadow = cast; m.receiveShadow = recv; root.add(m); return m; }
  // box in my cm coords (x east, y north, z up)
  function B(x0, x1, y0, y1, z0, z1, mat, o = {}) {
    let cutFace = -1;
    if (cut === 'N') { if (y1 <= 0) return null; if (y0 < 0) y0 = 0; if (y0 === 0 && o.shell) cutFace = 4; }
    if (cut === 'E') { if (x0 >= 1037) return null; if (x1 > 1037) x1 = 1037; if (x1 === 1037 && o.shell) cutFace = 0; }
    const w = (x1 - x0) * S, h = (z1 - z0) * S, d = (y1 - y0) * S;
    if (w <= 0 || h <= 0 || d <= 0) return null;
    const r = (o.r || 0) * S;
    const geo = r > 0 ? new RoundedBoxGeometry(w, h, d, o.seg || 4, Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4, d / 2 - 1e-4)) : new THREE.BoxGeometry(w, h, d);
    const c = P((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    const m0 = Array.isArray(mat) ? mat[0] : mat;
    remapUV(geo, c, (o.tile || m0.userData.tile || 1));
    const mm = cutFace >= 0 ? [0, 1, 2, 3, 4, 5].map(i => i === cutFace ? M.poche : mat) : mat;
    const m = new THREE.Mesh(geo, mm); m.position.copy(c);
    return add(m, o.cast !== false, o.recv !== false);
  }
  const vis = (x, y) => cutLimit === null || (cut === 'N' ? y > cutLimit : x < cutLimit);
  function cyl(x, y, z0, z1, r, mat, seg = 20, o = {}) {
    if (!vis(x, y)) return null;
    const g = new THREE.CylinderGeometry(r * S, (o.r2 ?? r) * S, (z1 - z0) * S, seg);
    const m = new THREE.Mesh(g, mat); m.position.copy(P(x, y, (z0 + z1) / 2)); return add(m, o.cast !== false, true);
  }
  function sph(x, y, z, r, mat, o = {}) {
    if (!vis(x, y)) return null;
    const m = new THREE.Mesh(new THREE.SphereGeometry(r * S, 32, 20), mat); m.position.copy(P(x, y, z));
    if (o.scale) m.scale.set(...o.scale); return add(m, o.cast !== false, true);
  }
  function mk(geo, mat, x, y, z) { const m = new THREE.Mesh(geo, mat); m.position.copy(P(x, y, z)); return add(m); }

  // ======= floor, slab =======
  B(-25, 1062, -145, 923, -25, -2, M.slab, { shell: true });
  B(0, X_K(), -120, 898, -2, 0, M.floor);
  B(X_K(), 1037, 0, 898, -2, 0, M.floor);
  function X_K() { return 565; }

  // ======= walls (exterior, 25cm) =======
  const WH = 315;
  const wall = (x0, x1, y0, y1, z0, z1, m = M.plaster) => B(x0, x1, y0, y1, z0, z1, m, { shell: true });
  // west wall with kitchen window y -48..234, z 90..240
  wall(-25, 0, -145, -48, 0, WH); wall(-25, 0, 234, 923, 0, WH);
  wall(-25, 0, -48, 234, 0, 90); wall(-25, 0, -48, 234, 240, WH);
  // north
  wall(-25, 1062, 898, 923, 0, WH);
  // kitchen south
  wall(-25, 590, -145, -120, 0, WH);
  wall(565, 590, -145, 0, 0, WH);
  // main south wall with door opening x 619..740 (z 0..222)
  wall(565, 619, -25, 0, 0, WH); wall(740, 1062, -25, 0, 0, WH); wall(619, 740, -25, 0, 222, WH);
  // east wall with windows (y 114..401, 533..820; z 0..250)
  wall(1037, 1062, -25, 114, 0, WH); wall(1037, 1062, 401, 533, 0, WH); wall(1037, 1062, 820, 923, 0, WH);
  wall(1037, 1062, 114, 401, 250, WH); wall(1037, 1062, 533, 820, 250, WH);
  // ceiling slab with stair hole x410..544, y500..808
  const slab = (x0, x1, y0, y1) => B(x0, x1, y0, y1, WH, WH + 25, [M.ceiling, M.ceiling, M.slab, M.slab, M.ceiling, M.ceiling].map((m, i) => i === 3 ? M.ceiling : M.plaster), { shell: true, cast: true });
  const ceilMat = M.ceiling;
  const slabB = (x0, x1, y0, y1) => B(x0, x1, y0, y1, WH, WH + 25, ceilMat, { shell: true });
  slabB(-25, 410, -145, 923); slabB(410, 544, -145, 500); slabB(410, 544, 808, 923); slabB(544, 565, -145, 923); slabB(565, 1062, -25, 923);
  // upper level shaft + cap above the hole
  B(410, 544, 500, 898, 380, 385, M.ceiling, { cast: false });

  // ======= rooms mass behind kitchen =======
  B(0, 168, 251, 898, 0, WH, M.plaster); B(168, 410, 389, 898, 0, WH, M.plaster);
  B(160, 168, 251, 389, 0, WH, M.plaster);
  for (const [a, b] of [[188, 266], [284, 356]]) {
    B(a - 4, b + 4, 387, 389, 0, 214, M.whitePaint);
    B(a, b, 386, 387.5, 0, 210, M.white, { cast: false });
    B(b - 14, b - 12, 385.5, 386, 95, 108, M.black, { cast: false });
  }
  // baseboards
  B(0, 1037, 892, 898, 0, 7, M.whitePaint, { cast: false });
  B(0, 3, -120, 898, 0, 7, M.whitePaint, { cast: false });

  // ======= windows (east) =======
  for (const [ya, yb] of [[114, 401], [533, 820]]) {
    B(1046, 1048, ya, yb, 0, 250, M.glass, { cast: false, recv: false });
    const w = (yb - ya) / 3;
    for (let k = 0; k <= 3; k++) B(1042, 1052, ya + k * w - 2.3, ya + k * w + 2.3, 0, 252, M.black, { cast: false });
    B(1042, 1052, ya, yb, 246, 252, M.black, { cast: false }); B(1042, 1052, ya, yb, 0, 4, M.black, { cast: false });
    B(1042, 1052, ya, yb, 205, 208.5, M.black, { cast: false });
    // curtain rod + curtains
    if (cut !== 'E') { B(1022, 1026, ya - 12, yb + 12, 266, 270, M.black, { cast: false });
    for (const c0 of [ya - 12, yb - 22]) curtain(1023, c0, 36, 266); }
  }
  function curtain(x, y0, w, h) {
    if (cut === 'E' && x >= 1037) return;
    const geo = new THREE.PlaneGeometry(w * S, h * S, 30, 2);
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 520) * .018);
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, M.linen); m.material = M.linen.clone(); m.material.side = THREE.DoubleSide;
    m.rotation.y = -Math.PI / 2; m.position.copy(P(x, y0 + w / 2, h / 2 + 2)); add(m, true, true);
  }
  // west window frame
  {
    const wy0 = -48, wy1 = 234;
    B(-3, 0, wy0, wy1, 90, 240, M.glass, { cast: false, recv: false });
    for (let k = 0; k <= 3; k++) { const yy = wy0 + k * (wy1 - wy0) / 3; B(-5, 5, yy - 2.3, yy + 2.3, 90, 240, M.black, { cast: false }); }
    B(-5, 5, wy0, wy1, 87, 92, M.black, { cast: false }); B(-5, 5, wy0, wy1, 237, 242, M.black, { cast: false });
    B(0, 9, wy0 - 3, wy1 + 3, 86, 90, M.oak, { cast: false });
    [[20, M.ceramic], [100, M.pot], [175, M.ceramic]].forEach(([y, m], i) => {
      if (y < 0) return; cyl(5, y, 90, 100, 4.5, m, 20); plant(5, y, 100, 30, 100 + i, 12);
    });
  }

  // ======= ceiling beams =======
  for (const [yb, xa, xb] of [[110, 0, 1037], [210, 0, 1037], [610, 544, 1037], [710, 544, 1037], [830, 544, 1037]])
    B(xa, xb, yb - 8, yb + 8, 299, WH, M.beam);

  // ======= stairs =======
  const Y0 = 369, Y1 = 808, NR = 17, RISE = 340 / NR, TR = (Y1 - Y0) / 16;
  for (let k = 1; k <= 16; k++) {
    const y0 = Y0 + (k - 1) * TR;
    B(410, 530, y0, y0 + TR, 0, RISE * k - 4, M.whitePaint, { cast: true });
    B(410, 531, y0 - 2.5, y0 + TR, RISE * k - 4, RISE * k, M.oak, { r: .6, seg: 2 });
  }
  // balustrade / closed wall with rounded (bevelled) corners
  {
    const sh = new THREE.Shape();
    const pts = [[374, -10], [893, -10], [893, 435], [808, 435], [374, 115]];
    sh.moveTo(pts[0][0] * S, pts[0][1] * S); pts.slice(1).forEach(p => sh.lineTo(p[0] * S, p[1] * S));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 4 * S, bevelEnabled: true, bevelThickness: 5 * S, bevelSize: 5 * S, bevelSegments: 8, curveSegments: 8 });
    geo.rotateY(Math.PI / 2); // shape x(my y) -> -z three ; depth -> +x
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, M.whitePaint); m.position.set((530 + 5) * S, 0, 0);
    // shape x was y_my -> world z = -y_my : rotateY(90deg) gives z' = -x  (ok)
    add(m);
    // oak cap rail on the open top edge
  }
  // podest block under the landing with arched door on the east face
  B(410, 626, 808, 898, 0, WH, M.whitePaint);
  {
    const dy0 = 815, dy1 = 891, dz = 176, rad = (dy1 - dy0) / 2, dc = (dy0 + dy1) / 2;
    const archPath = (sh, inset, hole = false) => {
      const p = hole ? new THREE.Path() : sh;
      p.moveTo((dy0 - inset) * S, 0);
      p.lineTo((dy0 - inset) * S, dz * S);
      p.absarc(dc * S, dz * S, (rad + inset) * S, Math.PI, 0, true);
      p.lineTo((dy1 + inset) * S, 0); p.lineTo((dy0 - inset) * S, 0);
      return p;
    };
    // wall panel with arch hole x 626..640
    const sh = new THREE.Shape();
    sh.moveTo(808 * S, 0); sh.lineTo(898 * S, 0); sh.lineTo(898 * S, WH * S); sh.lineTo(808 * S, WH * S); sh.lineTo(808 * S, 0);
    sh.holes.push(archPath(null, 0, true));
    const g = new THREE.ExtrudeGeometry(sh, { depth: 14 * S, bevelEnabled: false, curveSegments: 24 });
    g.rotateY(Math.PI / 2); const mw = new THREE.Mesh(g, M.whitePaint); mw.position.set(626 * S, 0, 0); add(mw);
    // arch frame (architrave) proud of wall
    const fs = new THREE.Shape(); archPath(fs, 7);
    const fh = archPath(null, 0, true); fs.holes.push(fh);
    const fg = new THREE.ExtrudeGeometry(fs, { depth: 1.6 * S, bevelEnabled: false, curveSegments: 24 });
    fg.rotateY(Math.PI / 2); const mf = new THREE.Mesh(fg, M.white); mf.position.set(640 * S, 0, 0); add(mf);
    // door leaf (closed) recessed 3cm
    const ls = new THREE.Shape(); archPath(ls, 0);
    const lg = new THREE.ExtrudeGeometry(ls, { depth: 4 * S, bevelEnabled: true, bevelThickness: .4 * S, bevelSize: .4 * S, bevelSegments: 2, curveSegments: 24 });
    lg.rotateY(Math.PI / 2);
    // planked uv
    const pp = lg.attributes.position, uu = lg.attributes.uv;
    for (let i = 0; i < pp.count; i++) uu.setXY(i, -pp.getZ(i) / 0.76 * .8, pp.getY(i) / 2.2);
    const ml = new THREE.Mesh(lg, M.door); ml.position.set(636 * S, 0, 0); add(ml);
    // plank grooves, straps, knob
    for (let k = 1; k < 6; k++) { const yy = dy0 + k * (dy1 - dy0) / 6; const zz = dz + Math.sqrt(Math.max(0, rad * rad - (yy - dc) ** 2)) - 2; B(640, 640.5, yy - .35, yy + .35, 3, zz, M.oakDark, { cast: false }); }
    B(640, 642, dy0 + 1, dy1 - 1, 55, 63, M.black, { cast: false }); B(640, 642, dy0 + 1, dy1 - 1, 125, 133, M.black, { cast: false });
    const kb = sph(641.5, dy0 + 11, 100, 3.3, M.black);
    B(640, 641.2, dy0 + 8, dy0 + 14, 99, 101, M.black, { cast: false });
  }
  // podest guard along upper level skipped (hidden by slab)

  // ======= entrance door =======
  {
    B(623, 712, -4, -1, 0, 216, M.door, { cast: true });
    B(623, 712, -4.2, -3.5, 106, 204, M.glass, { cast: false, recv: false });
    for (let k = 0; k < 4; k++) B(640 + k * 13.75, 642 + k * 13.75, -4.4, -3.4, 106, 204, M.black, { cast: false });
    B(716, 736, -3, -2, 0, 216, M.glass, { cast: false, recv: false });
    B(616, 623, -4, 0, 0, 222, M.black, { cast: false }); B(712, 718, -4, 0, 0, 222, M.black, { cast: false }); B(736, 740, -4, 0, 0, 222, M.black, { cast: false });
    B(616, 740, -4, 0, 218, 222, M.black, { cast: false });
    B(701, 704, -6, -3.8, 95, 125, M.black, { cast: false, r: 1 });
  }

  // ======= kitchen =======
  // island
  B(168, 408, 52, 140, 0, 8, M.black, { cast: false });
  B(168, 408, 48, 144, 8, 88, M.oak, { r: .5, seg: 2 });
  B(160, 416, 44, 156, 88, 92, M.stone, { r: .8 });
  for (let k = 0; k < 4; k++) { const a = 168 + k * 60; B(a + 2, a + 58, 46.6, 48.6, 12, 84, M.oakDark, { r: .4, seg: 2 });
    const hx = k % 2 === 0 ? a + 49 : a + 9; B(hx, hx + 2, 45, 46.8, 48, 80, M.black, { r: .5, seg: 2 }); }
  B(222, 262, 78, 108, 92, 94.5, M.oakDark, { r: .5 });
  sph(330, 104, 100, 10, M.rattan); [[326, 106, 0xb04a3a], [334, 102, 0x9ab05a], [330, 108, 0xd9a43e]].forEach(([x, y, c]) => sph(x, y, 108, 4.4, new THREE.MeshStandardMaterial({ color: c, roughness: .5 })));
  cyl(378, 100, 92, 108, 6, M.ceramic, 16); plant(378, 100, 108, 38, 5, 12);
  // stools
  for (const sx of [204, 260, 316, 372]) {
    cyl(sx, 168, 63, 68, 16, M.stoolSeat, 28, { r2: 16 });
    for (const [lx, ly] of [[-11, -11], [11, -11], [-11, 11], [11, 11]]) cyl(sx + lx, 168 + ly, 0, 63, 1.5, M.black, 8);
    cyl(sx, 168, 24, 26, 12, M.black, 24, { r2: 12 });
  }
  // tall units (sage) with gaps
  for (let k = 0; k < 4; k++) { const a = 168 + k * 56;
    B(a, a + 56, 252, 287, 0, 245, M.sage);
    for (const [z0, z1] of [[2, 92], [94, 160], [162, 243]]) { B(a + .8, a + 55.2, 238.5, 240.5, z0, z1, M.sage, { r: .4, seg: 2 }); }
    B(a + 49, a + 51, 236.7, 238.5, 22, 70, M.black, { r: .5, seg: 2 }); B(a + 49, a + 51, 236.7, 238.5, 112, 150, M.black, { r: .5, seg: 2 }); B(a + 49, a + 51, 236.7, 238.5, 175, 215, M.black, { r: .5, seg: 2 });
  }
  B(168, 392, 240, 252, 0, 245, M.sage);
  // south counter run
  for (const [a, b] of [[0, 272], [332, 424], [539, 565]]) {
    B(a, b, -120, -60, 0, 90, M.white, { r: .4, seg: 2 }); B(a - 1, b + 1, -123, -56, 90, 94, M.oak, { r: .6 });
    const n = Math.max(1, Math.round((b - a) / 60));
    for (let k = 0; k < n; k++) { const aa = a + k * (b - a) / n, ww = (b - a) / n; B(aa + 1.5, aa + ww - 1.5, -61.8, -59.8, 8, 88, M.whitePaint, { r: .4, seg: 2 }); B(aa + ww - 10, aa + ww - 8, -63.5, -61.8, 68, 84, M.black, { r: .5, seg: 2 }); }
  }
  B(272, 332, -120, -60, 0, 215, M.sage); B(274, 330, -62, -60, 3, 213, M.sage, { r: .5 }); B(322, 324, -63.5, -62, 100, 170, M.black, { r: .5 });
  B(424, 539, -120, -60, 0, 245, M.sage); for (const [a, b] of [[424, 481], [481, 539]]) { B(a + 1, b - 1, -62, -60, 2, 243, M.sage, { r: .4 }); B(b - 9, b - 7, -63.5, -62, 100, 160, M.black, { r: .5 }); }
  for (const z of [150, 192]) B(14, 255, -120, -92, z, z + 3.5, M.oak, { r: .5 });
  B(340, 416, -120, -88, 150, 235, M.black, { r: 1 });
  [[40, M.ceramic, 14], [62, M.pot, 18], [92, M.ceramic, 22], [160, M.pot, 16], [190, M.ceramic, 24], [225, M.ceramicDark, 18]].forEach(([x, m, h], i) => {
    const z = i < 4 ? 153.5 : 195.5; cyl(x, -106, z, z + h, 6, m, 16, { r2: i % 2 ? 5 : 6.5 });
  });

  // ======= living =======
  // rug
  B(590, 962, 514, 852, 0, 1.2, M.rug, { cast: false, tile: 1.2 });
  // 3-seater sofa
  {
    const x0 = 669, x1 = 904, y0 = 799, y1 = 889;
    for (const [lx, ly] of [[x0 + 8, y0 + 8], [x1 - 14, y0 + 8], [x0 + 8, y1 - 14], [x1 - 14, y1 - 14]]) cyl(lx + 3, ly + 3, 0, 12, 3, M.oakDark, 12, { r2: 2 });
    B(x0, x1, y0, y1, 12, 38, M.oat, { r: 5 });
    const w = (x1 - x0 - 36) / 3;
    for (let i = 0; i < 3; i++) {
      B(x0 + 18 + i * w + .5, x0 + 18 + (i + 1) * w - .5, y1 - 22, y1, 38, 84, M.oatDark, { r: 7 });
      B(x0 + 18 + i * w + .5, x0 + 18 + (i + 1) * w - .5, y0 + 1, y1 - 20, 38, 50, M.oatLight, { r: 6 });
    }
    B(x0, x0 + 18, y0, y1, 12, 64, M.oatDark, { r: 7 }); B(x1 - 18, x1, y0, y1, 12, 64, M.oatDark, { r: 7 });
    B(x0 + 30, x0 + 68, y1 - 38, y1 - 20, 50, 82, M.terra, { r: 6 }); B(x1 - 72, x1 - 32, y1 - 38, y1 - 20, 50, 80, M.sagef, { r: 6 });
    B(x1 - 124, x1 - 86, y1 - 36, y1 - 22, 50, 76, M.linen, { r: 6 });
  }
  // L sofa (faces east)
  {
    for (const [lx, ly] of [[558, 450], [558, 738], [634, 450], [634, 738], [702, 472], [702, 524]]) cyl(lx, ly, 0, 12, 3, M.oakDark, 12, { r2: 2 });
    B(552, 574, 444, 744, 12, 84, M.oatDark, { r: 7 });
    B(574, 642, 466, 722, 12, 40, M.oat, { r: 4 }); B(574, 710, 466, 529, 12, 40, M.oat, { r: 4 });
    B(552, 642, 444, 466, 12, 62, M.oatDark, { r: 7 }); B(552, 642, 722, 744, 12, 62, M.oatDark, { r: 7 });
    B(575, 709, 467, 528, 40, 50, M.oatLight, { r: 6 });
    for (let i = 0; i < 3; i++) { const a = 529 + i * 64.3; B(575, 641, a + .5, a + 63.5, 40, 50, M.oatLight, { r: 6 }); B(575, 593, a + .5, a + 63.5, 50, 82, M.oat, { r: 7 }); }
    B(578, 598, 690, 716, 50, 80, M.blue, { r: 6 }); B(578, 598, 480, 506, 50, 78, M.terra, { r: 6 });
    B(600, 640, 520, 610, 50, 53, M.mustard, { r: 2 }); // throw
  }
  // armchairs
  for (const [ya, yb] of [[679, 759], [516, 594]]) {
    for (const [lx, ly] of [[943, ya + 6], [943, yb - 6], [1009, ya + 6], [1009, yb - 6]]) cyl(lx, ly, 0, 14, 3, M.oakDark, 12, { r2: 2 });
    B(937, 1016, ya, yb, 14, 40, M.boucle, { r: 6 }); B(996, 1016, ya, yb, 40, 82, M.boucle, { r: 8 });
    B(937, 996, ya, ya + 14, 40, 60, M.boucle, { r: 6 }); B(937, 996, yb - 14, yb, 40, 60, M.boucle, { r: 6 });
    B(940, 996, ya + 14, yb - 14, 40, 49, M.linen, { r: 6 });
  }
  // coffee table
  B(740, 838, 633, 724, 34, 39, M.oak, { r: 1.5 }); B(746, 832, 639, 718, 12, 15, M.oakDark, { r: 1 });
  for (const [lx, ly] of [[744, 637], [834, 637], [744, 720], [834, 720]]) B(lx - 2.2, lx + 2.2, ly - 2.2, ly + 2.2, 0, 34, M.oakDark, { r: .8 });
  B(756, 786, 648, 676, 39, 45, new THREE.MeshStandardMaterial({ color: '#4a5a4d', roughness: .8 }), { r: .5 });
  B(758, 784, 650, 674, 45, 48, M.linen, { r: .5 }); sph(806, 700, 47, 9, M.ceramic, { scale: [1, .8, 1] });
  cyl(820, 652, 39, 56, 2.2, M.ceramic, 14, { r2: 3 });
  // dining table + chairs
  B(829, 925, 144, 332, 71, 75, M.oak, { r: 1 });
  for (const [lx, ly] of [[835, 150], [919, 150], [835, 326], [919, 326]]) B(lx - 3.5, lx + 3.5, ly - 3.5, ly + 3.5, 0, 71, M.oakDark, { r: 1 });
  B(838, 916, 232, 238, 64, 70, M.oakDark, { r: .6 });
  B(865, 889, 218, 258, 75, 75.8, M.linen, { cast: false }); cyl(877, 238, 75, 91, 5, M.ceramic, 16, { r2: 6 });
  plant(877, 238, 91, 42, 7, 10); cyl(877, 205, 75, 83, 4, M.ceramic, 16); plant(877, 205, 83, 22, 8, 7);
  for (const side of ['w', 'e']) for (const yc of [175, 238, 301]) {
    const sx0 = side === 'w' ? 796 : 914, sx1 = side === 'w' ? 840 : 958, bx0 = side === 'w' ? 793 : 955, bx1 = side === 'w' ? 800 : 962;
    B(sx0, sx1, yc - 20, yc + 20, 44, 48, M.oak, { r: 1.6 }); B(sx0 + 2, sx1 - 2, yc - 18, yc + 18, 48, 50, M.stoolSeat, { r: 1 });
    B(bx0, bx1, yc - 19, yc + 19, 48, 90, M.oakDark, { r: 2 });
    for (const lx of [sx0 + 2, sx1 - 4]) for (const ly of [yc - 18, yc + 15]) cyl(lx + 1.2, ly + 1.2, 0, 44, 1.4, M.black, 8);
  }
  // floor lamp
  cyl(588, 776, 0, 2.5, 13, M.black, 24); cyl(588, 776, 0, 140, 1.1, M.black, 8);
  cyl(588, 776, 138, 172, 17, M.shade, 32, { r2: 14, cast: false });
  // plants
  plantBig(1000, 467, 135, 3); plantBig(990, 862, 165, 4);
  // north wall art
  {
    const frame = (x0, x1, z0, z1, t) => {
      B(x0 - 2.5, x1 + 2.5, 896.5, 898, z0 - 2.5, z1 + 2.5, M.oakDark, { r: .4 });
      const mm = new THREE.MeshStandardMaterial({ map: t, roughness: .8 });
      const g = new THREE.PlaneGeometry((x1 - x0) * S, (z1 - z0) * S); const m = new THREE.Mesh(g, mm); m.position.copy(P((x0 + x1) / 2, 896.3, (z0 + z1) / 2)); add(m, false, true);
    };
    frame(732, 838, 128, 200, artTex(1, ['#d7cdb8', '#9aa58e', '#c7a27a', '#b9b49f']));
    frame(688, 718, 142, 182, artTex(2, ['#c9bfa8', '#b5724e', '#8e9b7d']));
    frame(852, 884, 142, 190, artTex(3, ['#b9b49f', '#7d8fa0', '#d7cdb8']));
  }
  // ======= lights =======
  function pl(x, y, z, color, intensity, dist = 6, shadow = false, decay = 2) {
    const l = new THREE.PointLight(color, intensity, dist, decay); l.position.copy(P(x, y, z)); l.castShadow = shadow;
    if (shadow) { l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0008; l.shadow.radius = 5; }
    root.add(l); lights.push(l); return l;
  }
  // island pendants (rattan domes)
  for (const px of [218, 288, 358]) {
    if (!vis(px, 96)) continue;
    cyl(px, 96, 205, 315, .25, M.black, 6, { cast: false });
    const d = new THREE.Mesh(new THREE.SphereGeometry(17 * S, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), M.rattan); d.position.copy(P(px, 96, 205)); add(d, true, false);
    cyl(px, 96, 204.8, 205.2, 14, M.glow, 24, { cast: false });
    pl(px, 96, 196, '#ffd9a8', 1.6, 7, false, 2);
  }
  // dining linear pendant
  B(874, 880, 168, 308, 194, 198, M.black, { r: 1, cast: false });
  for (const y of [180, 238, 296]) { cyl(877, y, 196, 315, .25, M.black, 6, { cast: false }); sph(877, y, 184, 11, M.opal, { cast: false }); }
  pl(877, 180, 184, '#ffe2b8', 1.1, 6); pl(877, 238, 184, '#ffe2b8', 1.1, 6); pl(877, 296, 184, '#ffe2b8', 1.1, 6);
  pl(588, 776, 150, '#ffd9a8', 1.0, 5);
  // recessed downlights
  const spots = [[120, -60], [330, -60], [120, 60], [330, 60], [640, 160], [820, 160], [980, 160], [640, 340], [820, 340], [980, 340], [640, 460], [820, 460], [980, 460], [660, 760], [820, 760], [980, 760], [60, 160], [200, 160], [330, 160], [480, 300], [480, 420]];
  for (const [x, y] of spots) {
    if (x < 410 && y > 240) continue; if (x > 400 && x < 560 && y > 480 && y < 830) continue;
    if (!vis(x, y)) continue;
    cyl(x, y, 314, 315.2, 7, M.glow, 20, { cast: false });
    const sp = new THREE.SpotLight('#ffe0b5', 2.2, 6, Math.PI / 3.2, .9, 2); sp.position.copy(P(x, y, 313)); sp.target.position.copy(P(x, y, 0));
    root.add(sp, sp.target); lights.push(sp);
  }
  // window sky light (area lights)
  const area = [];
  for (const [ya, yb] of [[114, 401], [533, 820]]) {
    const l = new THREE.RectAreaLight('#d7e6f7', 1.4, (yb - ya) * S, 2.5); l.position.copy(P(1035, (ya + yb) / 2, 125)); l.lookAt(P(500, (ya + yb) / 2, 125)); root.add(l); area.push(l);
  }
  { const l = new THREE.RectAreaLight('#d7e6f7', 1.0, 2.8, 1.5); l.position.copy(P(8, 93, 165)); l.lookAt(P(500, 93, 165)); root.add(l); area.push(l); }
  // a soft light from south entrance glass
  { const l = new THREE.RectAreaLight('#dce8f2', .6, .7, 2.1); l.position.copy(P(681, 3, 110)); l.lookAt(P(681, 500, 110)); root.add(l); area.push(l); }

  // ======= plants helpers =======
  function leafCluster(x, y, z, height, spread, seed, count) {
    const r = rng(seed * 97 + 5);
    const g = new THREE.SphereGeometry(1, 8, 6);
    const grp = new THREE.Group();
    for (let i = 0; i < count; i++) {
      const a = r() * Math.PI * 2, rr = Math.sqrt(r()) * spread, h = height * (0.35 + 0.65 * r());
      const m = new THREE.Mesh(g, M.leaf[Math.floor(r() * 5)]);
      m.position.copy(P(x + Math.cos(a) * rr, y + Math.sin(a) * rr, z + h));
      const s = 3.6 + r() * 3; m.scale.set(s * 2.4 * S, s * .5 * S, s * 1.1 * S);
      m.rotation.set((r() - .5) * 1.6, r() * 6.28, (r() - .5) * 1.6);
      m.castShadow = true; m.receiveShadow = true; grp.add(m);
    }
    root.add(grp);
  }
  function plant(x, y, z, h, seed, spread) {
    if (!vis(x, y)) return;
    cyl(x, y, z, z + h * .8, .5, M.trunk, 5); leafCluster(x, y, z, h, spread, seed, 14);
  }
  function plantBig(x, y, h, seed) {
    if (!vis(x, y)) return;
    cyl(x, y, 0, 30, 20, M.pot, 28, { r2: 15 });
    cyl(x, y, 28, 31, 18, M.trunk, 20);
    cyl(x, y, 30, h * .85, 1.8, M.trunk, 8, { r2: 1 });
    leafCluster(x, y, 30, h - 30, 36, seed, 70);
  }

  // ======= exterior =======
  if (opts.garden !== false) {
    const ground = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), M.grass);
    ground.geometry.attributes.uv.array.forEach((v, i, a) => a[i] = v * 60); ground.rotation.x = -Math.PI / 2; ground.position.y = -25 * S; ground.receiveShadow = true; root.add(ground);
    ground.material.map.repeat.set(1, 1);
    // east paved terrace & hedge (plan: stone paving east of house)
    B(1062, 2300, -1400, 1300, -25, -22, M.paving, { cast: false, tile: 3 });
    if (cut !== 'E') {
      B(2300, 2350, -1400, 1300, -25, 220, M.hedge, { r: 8, tile: 1.5 });
      
      for (const [x, y, s] of [[1450, 700, 1], [1300, 100, .8], [1650, 400, 1.1]]) {
        cyl(x, y, -25, 120 * s, 6, M.trunk, 8);
        for (let i = 0; i < 6; i++) { const a = i * 1.05; const sp = new THREE.Mesh(new THREE.IcosahedronGeometry((50 + (i % 3) * 8) * s * S, 2), M.hedge); sp.position.copy(P(x + Math.cos(a) * 28 * s, y + Math.sin(a) * 28 * s, 170 * s + (i % 2) * 30)); sp.castShadow = true; root.add(sp); }
      }
    }
    // west side hedge
    B(-420, -380, -300, 1000, -25, 170, M.hedge, { r: 8, tile: 1.5, cast: true });
    // entrance step + path
    B(600, 760, -80, -25, -25, -12, M.paving, { cast: false, tile: 3 }); B(600, 760, -80, -25, -12, -6, M.oakDark, { cast: false });
  }
  return { root, lights, area, M };
}

export function setupScene(renderer, cfg = {}) {
  const scene = new THREE.Scene();
  RectAreaLightUniformsLib.init();
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = cfg.env ?? 0.22;
  scene.background = skyTex();
  const house = buildHouse(cfg);
  scene.add(house.root);
  const hemi = new THREE.HemisphereLight('#cfe3f5', '#cdbf9f', cfg.hemi ?? 0.28); scene.add(hemi);
  const sun = new THREE.DirectionalLight('#ffe9c9', cfg.sunI ?? 2.6);
  const d = cfg.sunDir || [1, .55, -.35];
  sun.position.set(d[0] * 20, d[1] * 20, d[2] * 20); sun.target.position.set(5, 1, -4.5);
  sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, near: .5, far: 70 });
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
  scene.add(sun, sun.target);
  if (cfg.fill) { const f = new THREE.DirectionalLight('#fff4e6', cfg.fill); f.position.set(...(cfg.fillPos || [5, 6, 30])); f.target.position.set(5, 1, -4); scene.add(f, f.target); }
  return { scene, house, sun, hemi };
}
