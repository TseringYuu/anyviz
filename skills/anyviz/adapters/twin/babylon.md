# Babylon.js WebGL / WebGPU Digital Twin Adapter

## Use
Web twins (L1-L3): native **WebGPU** fallback, **Node Material**, **ThinInstances**, industrial PBR/physics.

## 1. WebGPU-First + WebGL2 Fallback & ACES
```javascript
import * as BABYLON from '@babylonjs/core';

async function createTwinEngine(canvas) {
  let engine;
  if (navigator.gpu && await BABYLON.WebGPUEngine.IsSupportedAsync) {
    engine = new BABYLON.WebGPUEngine(canvas, { antialias: true });
    await engine.initAsync();
  } else {
    engine = new BABYLON.Engine(canvas, true, { preserveDrawingBuffer: false, stencil: true });
  }
  const scene = new BABYLON.Scene(engine);
  scene.clearColor = BABYLON.Color4.FromHexString('#E6EAEFFF');
  scene.imageProcessingConfiguration.toneMappingEnabled = true;
  scene.imageProcessingConfiguration.toneMappingType = BABYLON.ImageProcessingConfiguration.TONEMAPPING_ACES;
  scene.imageProcessingConfiguration.exposure = 1.04;

  // Default env reflection (no external textures)
  scene.createDefaultEnvironment({ createGround: false, createSkybox: false, environmentTexture: null });

  const camera = new BABYLON.ArcRotateCamera('cam', -Math.PI / 4, Math.PI / 3, 68, BABYLON.Vector3.Zero(), scene);
  camera.attachControl(canvas, true);
  camera.lowerBetaLimit = 0.08;
  camera.upperBetaLimit = 1.53; // NO ground clip
  camera.wheelDeltaPercentage = 0.015;
  camera.inertia = 0.88;
  return { engine, scene, camera };
}
```

## 2. PBR, ThinInstances & Modes
- **PBR**: `PBRMetallicRoughnessMaterial` from `aesthetics/digital-twin.json` (`baseColor`, `roughness`, `metallic`); MUST cap `emissiveIntensity <= 1.55`.
- **Dense fleets** (racks, AS/RS, container yards): `mesh.thinInstanceSetBuffer("matrix", ...)` + `thinInstanceSetBuffer("color", ...)` -> thousands in 1 draw call w/ per-instance status/thermal color.
- **Modes**:
  - `cutaway`: `scene.clipPlane = new BABYLON.Plane(0, 1, 0, -cutHeight)` -> live H/V slice.
  - `xray`: `FresnelParameters` rim + translucent shell (`alpha = 0.18`).
  - `thermal`: `NodeMaterial` / `ShaderMaterial` sampling `thermal_inferno` / `load_cividis` LUT by normalized telemetry; **FORBID Rainbow/Jet**.

## 3. Pick, Highlight & Gate
- `HighlightLayer` (`blurHorizontalSize: 0.6`) on select; `scene.onPointerObservable` splits drag (`<= 4px`) vs pick.
- Bookmarks: `BABYLON.Animation.CreateAndStartAnimation` + `CubicEase` (`650ms`) on `camera.alpha / beta / radius / target`.
- Mount `window.__ANYVIZ_TWIN__` -> QA via `scripts/twin_gate.py`.
