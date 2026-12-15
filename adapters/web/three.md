# Three.js Adapter

## Use
- 3D surfaces, scatter, globes, WebGL PBR twins, interactive spatial viz.
- Full twin -> also read `guides/digital-twin.md`, `aesthetics/digital-twin.json`, `adapters/twin/three-r3f.md`.

## Mapping

### PBR Init (ACES Filmic + PMREM IBL + Soft Shadows)
```javascript
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(container.clientWidth, container.clientHeight);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.localClippingEnabled = true;
container.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color('#DCE6F0'); // preset from aesthetics/digital-twin.json

// Metal/glass reflections w/o external HDR
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.65;

const camera = new THREE.PerspectiveCamera(42, container.clientWidth / container.clientHeight, 0.2, 2000);
camera.position.set(48, 32, 56);

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.08;
controls.minPolarAngle = 0.08;
controls.maxPolarAngle = 1.53; // FORBID ground clip
controls.minDistance = 8;
controls.maxDistance = 320;
```

### 3-Point Rig + Scientific Ramp (FORBID Rainbow/Jet)
```javascript
const hemi = new THREE.HemisphereLight('#CFE2F7', '#8B857B', 0.95);
scene.add(hemi);

const sun = new THREE.DirectionalLight('#FFF6E8', 2.4);
sun.position.set(60, 85, 45);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0004;
sun.shadow.normalBias = 0.02;
scene.add(sun);

// Luminance-monotonic Cividis / Inferno (aesthetics/digital-twin.json)
const INFERNO_STOPS = ['#1B1044', '#57157E', '#982D80', '#D3436E', '#F8765C', '#FDBA22', '#FCFEA4']
  .map(hex => new THREE.Color(hex));

function sampleRamp(t, stops = INFERNO_STOPS) {
  const clamped = Math.max(0, Math.min(1, t));
  const scaled = clamped * (stops.length - 1);
  const i = Math.min(stops.length - 2, Math.floor(scaled));
  return stops[i].clone().lerp(stops[i + 1], scaled - i);
}
```

### Dense Instancing (`InstancedMesh`)
```javascript
const rackMat = new THREE.MeshStandardMaterial({
  color: '#475569',
  roughness: 0.40,
  metalness: 0.72
});
const mesh = new THREE.InstancedMesh(rackGeo, rackMat, count);
mesh.castShadow = true;
mesh.receiveShadow = true;
// setMatrixAt + setColorAt batch; pick via raycaster.intersectObject(mesh)[0].instanceId
```

### External GLB/glTF & Fallback
- External models: `GLTFLoader` + `DRACOLoader`; ground via `Box3` (`min.y = 0`); traverse -> `castShadow`/`receiveShadow = true`.
- Handle `webglcontextlost`; `WebGLRenderer` init fail -> readable fallback + static summary table; NEVER silent black screen.

## Defaults
- `ACESFilmicToneMapping` + `SRGBColorSpace` + `PCFSoftShadowMap`; `pixelRatio <= 2`.
- `OrbitControls`: damping `0.08`, polar `[0.08, 1.53]` (NO ground clip).
- Handle `ResizeObserver` + `prefers-reduced-motion: reduce`; dispose `geometry`/`material`/`texture`/`pmrem`.
