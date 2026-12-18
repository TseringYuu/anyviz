# CesiumJS + 3D Tiles Geospatial Digital Twin Adapter

## Use
- **L3 outdoor sites** (airports, ports, wind/solar) & **L4 cities, corridors, watersheds, underground utilities**.
- WGS84 alignment, satellite/DEM terrain, million-building 3D Tiles, double-precision anti-jitter coords.

## 1. Viewer Init & Optics (`aesthetics/digital-twin.json`)
```javascript
import * as Cesium from 'cesium';

const viewer = new Cesium.Viewer('cesiumContainer', {
  animation: false,
  timeline: false,
  baseLayerPicker: false,
  geocoder: false,
  homeButton: false,
  sceneModePicker: false,
  navigationHelpButton: false,
  fullscreenButton: false,
  infoBox: false,
  selectionIndicator: false,
  shadows: true,
  terrainShadows: Cesium.ShadowMode.RECEIVE_ONLY
});

// Terrain depth test + ACES tone mapping
viewer.scene.globe.depthTestAgainstTerrain = true;
viewer.scene.highDynamicRange = true;
viewer.scene.postProcessStages.tonemapper = Cesium.Tonemapper.ACES;
viewer.scene.screenSpaceCameraController.minimumZoomDistance = 12;
viewer.scene.screenSpaceCameraController.maximumZoomDistance = 45000;
viewer.scene.screenSpaceCameraController.enableCollisionDetection = true; // NO underground clip (non-subsurface)
```

## 2. Local ENU Mount (Earth-Surface GLB)
```javascript
const origin = Cesium.Cartesian3.fromDegrees(121.8052, 31.1434, 4.0);
const modelMatrix = Cesium.Transforms.eastNorthUpToFixedFrame(origin);

const twinModel = await Cesium.Model.fromGltfAsync({
  url: './assets/airport-terminal.glb',
  modelMatrix,
  shadows: Cesium.ShadowMode.ENABLED,
  silhouetteSize: 0.0
});
viewer.scene.primitives.add(twinModel);
```

## 3. 3D Tiles Style + Subsurface X-Ray (`xray` / `cutaway`)
```javascript
// Restrained base + status/load 3D Tiles Style (90/8/2 rule)
tileset.style = new Cesium.Cesium3DTileStyle({
  color: {
    conditions: [
      ["${status} === 'critical'", "color('#F87171', 0.95)"],
      ["${status} === 'warning'", "color('#FBBF24', 0.92)"],
      ["${status} === 'stale'", "color('#94A3B8', 0.55)"],
      ["true", "color('#1D2A3F', 0.88)"]
    ]
  }
});

// Above/below-ground utility peel (L4 core view)
function setSubsurfaceXray(enabled) {
  viewer.scene.globe.translucency.enabled = enabled;
  viewer.scene.globe.translucency.frontFaceAlphaByDistance = new Cesium.NearFarScalar(150, 0.18, 2500, 0.72);
  viewer.scene.screenSpaceCameraController.enableCollisionDetection = !enabled;
  undergroundPipesPrimitive.show = true;
}
```

## 4. Tracks & Camera (CZML / SampledPositionProperty)
- Aircraft/AGV/rail: `SampledPositionProperty` + `VelocityOrientationProperty` -> smooth pose/heading; bind `viewer.clock` for `replay` & speed.
- Bookmarks: `viewer.camera.flyTo({ destination, orientation: { heading, pitch, roll: 0 }, duration: 0.8 })`; reduced motion -> `duration: 0`.
- Pick: `ScreenSpaceEventHandler` + `viewer.scene.pick(movement.position)`; mount `window.__ANYVIZ_TWIN__` -> `scripts/twin_gate.py`.

## 5. Performance & Honesty
- `tileset.maximumScreenSpaceError = 8` (desktop) / `16` (mid/low GPU); disable unused Cesium UI -> unobstructed 3D viewport `>= 65%`.
- Disclose basemap/terrain source & synthetic telemetry; stale -> desaturated gray, **NEVER** fake green.
