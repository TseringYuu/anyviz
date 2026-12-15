# Web Three.js & React Three Fiber Digital Twin Adapter

## Use
- Browser-native archviz PBR + interactive loop for **L1 equipment / L2 facility interior / L3 campus, port, airport** twins.
- Modes: zero-build single HTML (ES Module `importmap`) or React Three Fiber (R3F + `@react-three/drei`).

## 1. Zero-Build ES Module Template
```html
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
  }
}
</script>
```

## 2. Four Archviz Core Modules (Zero External Images)

### 2.1 GLSL Rayleigh/Mie Physical Sky Dome (NO Solid Void / Floating)
```javascript
function createPhysicalSkyDome({ zenith = '#3E73B8', mid = '#9CC2E8', horizon = '#EAE3D4', sunDir = new THREE.Vector3(0.55, 0.44, 0.70).normalize(), sunColor = '#FFF3D6' } = {}) {
  const geo = new THREE.SphereGeometry(2400, 32, 20);
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      uZenith: { value: new THREE.Color(zenith) },
      uMid: { value: new THREE.Color(mid) },
      uHorizon: { value: new THREE.Color(horizon) },
      uSunDir: { value: sunDir.clone().normalize() },
      uSunColor: { value: new THREE.Color(sunColor) }
    },
    vertexShader: `varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `
      uniform vec3 uZenith, uMid, uHorizon, uSunDir, uSunColor;
      varying vec3 vDir;
      void main(){
        float h = clamp(vDir.y, 0.0, 1.0);
        vec3 col = mix(uHorizon, uMid, smoothstep(0.0, 0.24, h));
        col = mix(col, uZenith, smoothstep(0.18, 0.85, h));
        float sunAmt = max(dot(normalize(vDir), uSunDir), 0.0);
        col += uSunColor * (pow(sunAmt, 14.0) * 0.22 + pow(sunAmt, 240.0) * 0.65);
        gl_FragColor = vec4(col, 1.0);
      }`
  });
  return new THREE.Mesh(geo, mat);
}
```

### 2.2 Procedural 3-Channel PBR (`map + roughnessMap + bumpMap`) & Ground Contact AO
```javascript
// 1. Procedural 3-channel PBR maps (avoid flat plastic faces)
function makePbrSurfaceMaps(size, drawDiffuse, drawRoughness) {
  const cMap = Object.assign(document.createElement('canvas'), { width: size, height: size });
  const cRgh = Object.assign(document.createElement('canvas'), { width: size, height: size });
  drawDiffuse(cMap.getContext('2d'), size);
  drawRoughness(cRgh.getContext('2d'), size);
  const map = new THREE.CanvasTexture(cMap);
  const roughnessMap = new THREE.CanvasTexture(cRgh);
  map.colorSpace = THREE.SRGBColorSpace;
  for (const t of [map, roughnessMap]) {
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.anisotropy = 8;
  }
  return { map, roughnessMap, bumpMap: roughnessMap, bumpScale: 0.04 };
}

// 2. Soft ground Contact AO decal (eliminates floating aircraft/trucks/racks)
let _aoTex = null;
function createContactAO(width, depth, opacity = 0.44) {
  if (!_aoTex) {
    const c = Object.assign(document.createElement('canvas'), { width: 128, height: 128 });
    const ctx = c.getContext('2d');
    const g = ctx.createRadialGradient(64, 64, 14, 64, 64, 62);
    g.addColorStop(0.0, 'rgba(12, 18, 28, 0.88)');
    g.addColorStop(0.55, 'rgba(12, 18, 28, 0.42)');
    g.addColorStop(1.0, 'rgba(12, 18, 28, 0.0)');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 128, 128);
    _aoTex = new THREE.CanvasTexture(c);
  }
  const m = new THREE.Mesh(
    new THREE.PlaneGeometry(width, depth),
    new THREE.MeshBasicMaterial({ map: _aoTex, transparent: true, opacity, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 })
  );
  m.rotation.x = -Math.PI / 2;
  m.position.y = 0.03;
  m.userData.isContactAO = true;
  return m;
}
```

### 2.3 Clay Context + Gaussian Thermal Contour Map (NEVER Paint Whole Building/Tower Neon Pink)
```javascript
// Static buildings/towers/aprons -> low-sat matte clay + crisp edges; overlay Gaussian heatmap on work plane
function buildGaussianHeatmapTexture(hotspots, width = 512, height = 512, rampStops) {
  const c = Object.assign(document.createElement('canvas'), { width, height });
  const ctx = c.getContext('2d');
  const img = ctx.createImageData(width, height);
  const field = new Float32Array(width * height);

  for (let y = 0; y < height; y++) {
    const ny = y / height;
    for (let x = 0; x < width; x++) {
      const nx = x / width;
      let val = 0;
      for (const h of hotspots) { // { nx, ny, radius, intensity } - STALE points auto-excluded!
        const d2 = (nx - h.nx) ** 2 + (ny - h.ny) ** 2;
        val += h.intensity * Math.exp(-d2 / (2 * h.radius * h.radius));
      }
      field[y * width + x] = Math.min(1, val);
    }
  }
  for (let i = 0; i < field.length; i++) {
    const v = field[i];
    if (v < 0.04) continue;
    const col = sampleRamp(v, rampStops);
    // Contour isolines (0.25 / 0.50 / 0.75) for readability
    const iso = [0.25, 0.50, 0.75].some(lv => Math.abs(v - lv) < 0.009) ? 1.18 : 1.0;
    img.data[i * 4 + 0] = Math.min(255, Math.round(col.r * 255 * iso));
    img.data[i * 4 + 1] = Math.min(255, Math.round(col.g * 255 * iso));
    img.data[i * 4 + 2] = Math.min(255, Math.round(col.b * 255 * iso));
    img.data[i * 4 + 3] = Math.round(Math.min(0.84, Math.pow(v, 0.85) * 0.86) * 255);
  }
  ctx.putImageData(img, 0, 0);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}
```

### 2.4 Diegetic 3D Data Primitives (Core Priority)
```javascript
// A. Ground 270-deg dual-ring progress/pressure arc (boarding + turnaround)
function createDiegeticArcGauge({ radius = 14, pct = 0.75, pressure = 0.6, colorHex = '#0EA5E9', trackHex = 'rgba(15,23,42,0.14)', label = '' }) {
  const c = Object.assign(document.createElement('canvas'), { width: 512, height: 512 });
  const ctx = c.getContext('2d');
  const cx = 256, cy = 256, rOut = 224, rIn = 194;
  const start = Math.PI * 0.75, span = Math.PI * 1.5;
  // Outer track + progress arc
  ctx.lineCap = 'round';
  ctx.strokeStyle = trackHex; ctx.lineWidth = 18;
  ctx.beginPath(); ctx.arc(cx, cy, rOut, start, start + span); ctx.stroke();
  ctx.strokeStyle = colorHex; ctx.lineWidth = 18;
  ctx.beginPath(); ctx.arc(cx, cy, rOut, start, start + span * Math.max(0.01, Math.min(1, pct))); ctx.stroke();
  // Inner pressure arc
  ctx.strokeStyle = 'rgba(15,23,42,0.10)'; ctx.lineWidth = 9;
  ctx.beginPath(); ctx.arc(cx, cy, rIn, start, start + span); ctx.stroke();
  ctx.strokeStyle = colorHex; ctx.globalAlpha = 0.62; ctx.lineWidth = 9;
  ctx.beginPath(); ctx.arc(cx, cy, rIn, start, start + span * Math.max(0.01, Math.min(1, pressure))); ctx.stroke();
  ctx.globalAlpha = 1;
  if (label) {
    ctx.fillStyle = '#0F172A'; ctx.font = '600 32px Inter, system-ui, sans-serif';
    ctx.textAlign = 'center'; ctx.fillText(label, cx, cy + 210);
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const m = new THREE.Mesh(
    new THREE.PlaneGeometry(radius * 2, radius * 2),
    new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.88, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })
  );
  m.rotation.x = -Math.PI / 2;
  m.position.y = 0.06;
  return m;
}

// B. Elevation glass fluid gauge (e.g. AS/RS 82.5% / 91.8% volumetric bar)
function createVolumetricFillPlane({ width, maxHeight, fillRatio, colorHex = '#0284C7' }) {
  const g = new THREE.Group();
  const h = Math.max(0.2, maxHeight * Math.max(0, Math.min(1, fillRatio)));
  const glass = new THREE.Mesh(
    new THREE.PlaneGeometry(width, h),
    new THREE.MeshBasicMaterial({ color: colorHex, transparent: true, opacity: 0.22, side: THREE.DoubleSide, depthWrite: false })
  );
  glass.position.y = h / 2;
  const meniscus = new THREE.Mesh(
    new THREE.BoxGeometry(width + 0.12, 0.14, 0.14),
    new THREE.MeshBasicMaterial({ color: colorHex, transparent: true, opacity: 0.92 })
  );
  meniscus.position.y = h;
  g.add(glass, meniscus);
  return g;
}

// B2. Full-span architectural floor progress inlay (70%-85% bay span; NEVER shrink to tiny opaque black card!)
function createArchitecturalBayProgressInlay({ width = 8.4, depth = 3.2, title = 'D01', pct = 84, subLabel = '26m', colorHex = '#047857', warnThreshold = 0.85 }) {
  const c = Object.assign(document.createElement('canvas'), { width: 768, height: 288 });
  const ctx = c.getContext('2d');
  // Frosted translucent frame blending into floor (NO opaque black sticker)
  ctx.fillStyle = 'rgba(241, 245, 249, 0.18)';
  ctx.strokeStyle = 'rgba(241, 245, 249, 0.42)';
  ctx.lineWidth = 3;
  ctx.beginPath(); ctx.roundRect(10, 10, 748, 268, 18); ctx.fill(); ctx.stroke();
  // Large legible header (readable from overview camera)
  ctx.fillStyle = '#F8FAFC'; ctx.font = '700 54px Inter, system-ui, sans-serif';
  ctx.fillText(title, 34, 88);
  ctx.fillStyle = colorHex; ctx.font = '700 56px Inter, system-ui, sans-serif';
  ctx.textAlign = 'right'; ctx.fillText(`${pct}%`, 734, 88);
  // 90%-width progress bar + threshold tick
  const bx = 34, by = 128, bw = 700, bh = 46;
  ctx.fillStyle = 'rgba(15, 23, 42, 0.34)';
  ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 12); ctx.fill();
  ctx.fillStyle = colorHex;
  ctx.beginPath(); ctx.roundRect(bx, by, Math.max(18, bw * Math.min(1, pct / 100)), bh, 12); ctx.fill();
  // Threshold tick
  const tx = bx + bw * warnThreshold;
  ctx.strokeStyle = 'rgba(248, 250, 252, 0.78)'; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(tx, by - 8); ctx.lineTo(tx, by + bh + 8); ctx.stroke();
  ctx.textAlign = 'left'; ctx.fillStyle = 'rgba(241, 245, 249, 0.88)'; ctx.font = '600 38px Inter, system-ui, sans-serif';
  ctx.fillText(subLabel, 34, 238);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const m = new THREE.Mesh(
    new THREE.PlaneGeometry(width, depth),
    new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.92, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })
  );
  m.rotation.x = -Math.PI / 2; m.position.y = 0.055;
  return { mesh: m, tex };
}

// C. 3D animated flow ribbon (Flow Mode / Utility Pulse Ribbon)
function createFlowChevronTexture(hex = '#0EA5E9') {
  const c = Object.assign(document.createElement('canvas'), { width: 128, height: 64 });
  const ctx = c.getContext('2d');
  ctx.clearRect(0, 0, 128, 64);
  ctx.strokeStyle = hex;
  ctx.lineWidth = 7;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  for (const ox of [24, 88]) {
    ctx.beginPath(); ctx.moveTo(ox - 16, 12); ctx.lineTo(ox + 12, 32); ctx.lineTo(ox - 16, 52); ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex; // decrement tex.offset.x per frame by flow speed
}

// D. Single-Anchor Diegetic Registry (blocks duplicate metric on 2 surfaces)
const DIEGETIC_BINDINGS = [];
const _diegeticSeenKeys = new Set();
let duplicateDiegeticBindings = 0;

function registerDiegeticBinding(assetId, metricKey, anchorSurface, obj) {
  const key = `${assetId}::${metricKey}`;
  if (_diegeticSeenKeys.has(key)) {
    duplicateDiegeticBindings++;
    console.warn(`[anyviz] Duplicate diegetic binding blocked: ${key} on ${anchorSurface}`);
    return false; // reject second surface for same metric (e.g. floor bay + trailer roof)
  }
  _diegeticSeenKeys.add(key);
  DIEGETIC_BINDINGS.push({ assetId, metricKey, anchorSurface });
  if (obj) obj.userData.diegeticBinding = { assetId, metricKey, anchorSurface };
  return true;
}

// E. Physical flow topology check (checkTopology: prevents broken conveyors/pipes/taxiways!)
const TOPOLOGY_CONNECTIONS = [];
function registerTopologyJunction(name, pointA, pointB, maxGapM = 0.15) {
  TOPOLOGY_CONNECTIONS.push({ name, pointA, pointB, maxGapM });
}
function checkTopology() {
  const junctions = [];
  const disconnected = [];
  for (const j of TOPOLOGY_CONNECTIONS) {
    const a = Array.isArray(j.pointA) ? new THREE.Vector3(...j.pointA) : j.pointA;
    const b = Array.isArray(j.pointB) ? new THREE.Vector3(...j.pointB) : j.pointB;
    const gapM = Number(a.distanceTo(b).toFixed(3));
    const ok = gapM <= j.maxGapM;
    const rec = { name: j.name, gapM, maxGapM: j.maxGapM, ok };
    junctions.push(rec);
    if (!ok) disconnected.push(rec);
  }
  return { checkedCount: junctions.length, disconnectedCount: disconnected.length, disconnected, junctions };
}
```

### 2.5 Auto `Box3` Zero-Collision + Zero-Floating Check (`checkCollisions()` - MUST Register ALL Independent Entities & Ground!)
```javascript
// Register ALL independent entities (columns, aircraft, jetbridges, viaducts, hangars, poles, racks, bridges, chutes, trucks, canopies, AMRs)
const COLLIDERS = [];
let GROUND_MESH = null; // continuous ground (outdoor >= 1600m x 1600m)
function registerCollider(id, group, obj, { floatingAllowed = false } = {}) {
  COLLIDERS.push({ id, group, obj, floatingAllowed });
}

function checkCollisions(epsilon = 0.06, maxGroundGap = 0.12) {
  scene.updateMatrixWorld(true);
  const groundBox = GROUND_MESH ? new THREE.Box3().setFromObject(GROUND_MESH) : null;
  const boxes = COLLIDERS.map(c => {
    const rawBox = new THREE.Box3().setFromObject(c.obj);
    const b = rawBox.clone().expandByScalar(-epsilon); // allow 6cm contact; catch real interpenetration
    return { ...c, rawBox, box: b, valid: !b.isEmpty() && b.min.x < b.max.x && b.min.y < b.max.y && b.min.z < b.max.z };
  });
  const pairs = [];
  const floatingItems = [];
  const outOfGroundItems = [];
  for (let i = 0; i < boxes.length; i++) {
    const bi = boxes[i];
    if (!bi.valid) continue;
    // 1. Zero-floating check (viaducts/jetbridges/hangars/aircraft MUST ground: min.y <= 0.12m)
    if (!bi.floatingAllowed && bi.rawBox.min.y > maxGroundGap) {
      floatingItems.push({ id: bi.id, minY: Number(bi.rawBox.min.y.toFixed(2)) });
    }
    // 2. Ground continuity check (FORBID overhanging truncated ground edge)
    if (groundBox && !bi.floatingAllowed) {
      if (bi.rawBox.min.x < groundBox.min.x || bi.rawBox.max.x > groundBox.max.x ||
          bi.rawBox.min.z < groundBox.min.z || bi.rawBox.max.z > groundBox.max.z) {
        outOfGroundItems.push({ id: bi.id });
      }
    }
    // 3. Pairwise zero-interpenetration check
    for (let j = i + 1; j < boxes.length; j++) {
      if (!boxes[j].valid) continue;
      if (bi.group === boxes[j].group && bi.group === 'shared_structure') continue;
      if (bi.box.intersectsBox(boxes[j].box)) {
        const inter = bi.box.clone().intersect(boxes[j].box);
        const sz = new THREE.Vector3();
        inter.getSize(sz);
        if (sz.x > 0.02 && sz.y > 0.02 && sz.z > 0.02) {
          pairs.push({
            a: bi.id,
            b: boxes[j].id,
            overlap: [Number(sz.x.toFixed(2)), Number(sz.y.toFixed(2)), Number(sz.z.toFixed(2))]
          });
        }
      }
    }
  }
  return {
    checkedCount: boxes.length,
    collisionCount: pairs.length,
    pairs,
    floatingCount: floatingItems.length,
    floatingItems,
    outOfGroundCount: outOfGroundItems.length,
    outOfGroundItems
  };
}
```

### 2.6 Sculpted 3-Point + Low-IBL Rig (FORBID RoomEnvironment IBL Shadow Washout)
```javascript
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.28; // STRICT 0.22-0.35: keep metallic specular, NEVER wash out shadows!

const keySun = new THREE.DirectionalLight('#FFF0D6', 3.10); // warm raking key sun (~26-30 deg)
keySun.position.set(52, 46, 56);
keySun.castShadow = true;
keySun.shadow.mapSize.set(2048, 2048);
keySun.shadow.bias = -0.0004;
keySun.shadow.normalBias = 0.025;
// Tight shadow frustum around core facility -> crisp sculpted shadows
Object.assign(keySun.shadow.camera, { left: -62, right: 68, top: 44, bottom: -44, near: 12, far: 200 });
scene.add(keySun);

const hemiLight = new THREE.HemisphereLight('#9CC0E6', '#182230', 0.40); // cool sky + dark slate -> 60%+ shadow contrast
const rimBounce = new THREE.DirectionalLight('#7BB0E4', 0.26);          // restrained rim (FORBID extra broad fill!)
rimBounce.position.set(-54, 30, -38);
scene.add(hemiLight, rimBounce);
// keyToFillRatio = 3.10 / (0.40 + 0.26 + 0.28) = 3.30 >= 2.4 OK
```

### 2.7 External GLB / glTF Non-Destructive Mounting Bridge
```javascript
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

window.__ANYVIZ_TWIN_LOADING__ = true;
const loader = new GLTFLoader();
const gltf = await loader.loadAsync('./facility_factual.glb');
const modelRoot = gltf.scene;
scene.add(modelRoot);

// 1. Enable shadows, clone original materials, index nodes by name
const nodeByName = new Map();
const clayRegistry = [];
modelRoot.traverse(obj => {
  if (obj.name) nodeByName.set(obj.name, obj);
  if (obj.isMesh) {
    obj.castShadow = true;
    obj.receiveShadow = true;
    // Clone materials so shared refs NEVER cross-contaminate in thermal/xray
    obj.material = Array.isArray(obj.material) ? obj.material.map(m => m.clone()) : obj.material.clone();
    obj.userData.origMaterial = obj.material;
    clayRegistry.push(obj);
  }
});

// 2. Align Contact AO, diegetic layers & Box3 collision checks to real node Box3
function getNodeWorldBox(name) {
  const n = nodeByName.get(name);
  if (!n) return null;
  n.updateWorldMatrix(true, true);
  return new THREE.Box3().setFromObject(n);
}
// Clear loading flag after model load, diegetic overlays & first shadow frame
window.__ANYVIZ_TWIN_LOADING__ = false;
```

## 3. Control/Telemetry Bridge (`window.__ANYVIZ_TWIN__`)
```javascript
// MUST mount standard bridge (craftStats, diegeticDataChannels, checkCollisions for twin_gate.py)
window.__ANYVIZ_TWIN__ = {
  getState: () => ({
    meta: currentMeta,
    selectedAssetId,
    viewMode: currentViewMode,
    scenario: currentScenario,
    camera: { pos: camera.position.toArray(), target: controls.target.toArray() },
    renderStats: { drawCalls: renderer.info.render.calls, triangles: renderer.info.render.triangles },
    craftStats: {
      texturedMaterials: proceduralPbrCount,      // >= 3
      contactAoDecals: contactAoList.length,      // >= 4
      diegeticDataChannels: diegeticChannelCount, // >= 3 (in-scene diegetic channels)
      diegeticBindings: DIEGETIC_BINDINGS,        // ONLY 1 anchor per (assetId, metricKey)
      duplicateDiegeticBindings,                  // MUST === 0
      environmentIntensity: scene.environmentIntensity, // <= 0.45 (NO IBL washout)
      keyToFillRatio: Number((keySun.intensity / Math.max(0.1, hemiLight.intensity + rimBounce.intensity + scene.environmentIntensity)).toFixed(2)), // >= 2.4
      hasSkyDomeOrContext: true,
      clayThermalContext: true
    },
    assets: Array.from(assetStateMap.values())
  }),
  checkCollisions,
  checkTopology,
  selectAsset,
  setViewMode,
  setCamera: applyCameraBookmark,
  setScenario,
  setReplayProgress
};
```

## 4. R3F & Delivery Gate
- `<Canvas shadows="soft" dpr={[1, 2]} gl={{ antialias: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.06 }}>`
- `<ContactShadows>` (`@react-three/drei`) or baked Contact AO -> zero floating; `<Environment resolution={256} frames={1}>` + `Lightformer` panels for sky + industrial bay lights.
- Budget: `drawCalls <= 150`, `triangles <= 500k`; run `python3 scripts/twin_gate.py --html <file> --out-dir qa` & visually inspect every frame before delivery.
