# L4 City, Corridor & Network Digital Twin

## Use
- `1km - 50km+` macro networks: urban rail hub, bridge/expressway corridor, low-altitude UAV grid, watershed flood control, underground utilities.
- Decisions: macro awareness, above/below-ground cutaway, multi-scale LOD, corridor flow/congestion simulation.

## Data
```json
{
  "scale": "L4_city_corridor",
  "preset": "tactical-dark-optics",
  "geoOrigin": { "lon": 121.4998, "lat": 31.2397, "epsg": "EPSG:4326", "localProjection": "ENU_meters" },
  "layers": {
    "surface_buildings": { "lodTiers": 3, "count": 420 },
    "underground_utilities": [
      { "id": "PIPE-W01", "medium": "water_main", "depth_m": -6.5, "pressure_mpa": 0.42, "status": "nominal" },
      { "id": "TUNNEL-M2", "medium": "metro_line", "depth_m": -18.0, "headway_sec": 135, "status": "warning" }
    ]
  },
  "corridors": [
    { "id": "CORR-N1", "name": "North Viaduct Arterial", "speed_kmh": 24.5, "freeflow_kmh": 70.0, "volume_vph": 4820, "status": "critical" }
  ]
}
```

## Parameters
```json
{
  "span_m": [1000, 50000],
  "camera_fov_deg": 45,
  "camera_near_m": 2.0,
  "camera_far_m": 150000,
  "polar_angle_rad": [0.12, 1.45],
  "lod_distances_m": [800, 2500, 8000],
  "ground_xray_opacity": 0.20,
  "flow_ramp": "load_cividis",
  "max_overview_callouts": 7
}
```

## Rules
- **Geo Coords & Anti-Jitter**: **FORBID** raw 10M-scale WGS84/WebMercator meters in Float32 vertex buffers (severe jitter/tearing); MUST use **ENU local meters** (RTC) at `geoOrigin`, OR CesiumJS / Cesium for Unreal double-precision pipeline.
- **Restrained Massing + Hero Corridor**: background buildings = low-sat matte white / dark slate-blue massing (`InstancedMesh` / 3D Tiles + LOD culling); reserve ALL color & motion for data subject (congested interchange, pipes, UAV lanes, river level); **FORBID** neon-painting city.
- **Subsurface Cutaway**: `xray`/`cutaway` turns surface roads to `opacity 0.18-0.24` wireframe showing `-6m / -12m / -18m` color+shape dual-encoded utilities & invert elevations.
- **Flow & Airspace**: corridors use glowing ribbons / instanced fleets; low-altitude airspace uses `120m / 200m / 300m` grids + elevation scale bar.
- **Performance Caps**: Web `drawCalls <= 150`, `triangles <= 500k`; massive cities -> `adapters/twin/cesium.md` (3D Tiles) or `adapters/twin/unreal.md` (World Partition + Nanite).

## Variants
- **Low-Altitude Airspace**: 3 translucent no-fly/corridor tiers + live UAV predictive trajectory cones above massing.
- **Watershed & Flood**: DEM terrain + water-level slider inundating low basins, computing manhole & pump loads.
