# L1 Equipment & Assembly Digital Twin

## Use
- `0.1m - 20m` standalone equipment/mechatronics: 6-axis robot cell, offshore wind nacelle, EV battery pack, aero engine, CNC center.
- Decisions: internal cutaway, kinematic telemetry binding, thermal/stress diagnosis, part-level fault simulation.

## Data
```json
{
  "scale": "L1_equipment_assembly",
  "preset": "cad-blueprint-xray",
  "assemblies": [
    {
      "id": "ROTOR-HUB",
      "name": "3-Blade Rotor Assembly",
      "partRole": "kinematic",
      "parentId": "NACELLE-FRAME",
      "explodeOffset": [0, 0, 2.6],
      "status": "nominal",
      "quality": "live",
      "metrics": { "rpm": { "value": 11.4, "unit": "rpm" }, "pitch_deg": { "value": 4.2, "unit": "°" } }
    },
    {
      "id": "GEARBOX-01",
      "name": "Planetary Main Gearbox",
      "partRole": "internal_core",
      "parentId": "NACELLE-FRAME",
      "explodeOffset": [0, 1.4, 0],
      "status": "warning",
      "quality": "live",
      "metrics": { "oil_temp_c": { "value": 78.4, "unit": "°C", "warn": 75, "crit": 85 }, "vibration_mm_s": { "value": 3.8, "unit": "mm/s" } }
    }
  ],
  "flows": [
    { "id": "COOLANT-LOOP", "medium": "oil_cooling", "rate": 42, "unit": "L/min", "status": "nominal" }
  ]
}
```

## Parameters
```json
{
  "span_m": [0.1, 20],
  "camera_fov_deg": 35,
  "camera_near_m": 0.05,
  "camera_far_m": 250,
  "polar_angle_rad": [0.08, 1.50],
  "explode_factor_range": [0.0, 1.0],
  "shell_xray_opacity": 0.18,
  "thermal_ramp": "thermal_inferno",
  "max_overview_callouts": 5
}
```

## Rules
- **Telephoto Optics**: lock FOV `32°-38°` (no wide-angle distortion); 3-point studio light (Key + Fill + Rim) + base contact shadow.
- **Grounded Base & Scale**: mount on bolted/anti-slip plinth or workcell deck + `>= 1` scale cue (floor gauge ring or `1m` ruler).
- **Part Layering**: group into `housing`, `structural`, `internal_core`, `kinematic` -> `xray` ghosts housing; `cutaway/exploded` expands along `explodeOffset` (`600ms` easing).
- **Real Kinematics**: rotor speed, arm joints, coolant particles driven directly by `metrics`; fault sim (bearing overheat / coolant drop) triggers slowdown/shutdown or local heat rise.
- **Dual Alerts**: overheat/vibration -> `thermal_inferno` + local alert halo + direct leader callout; stale/offline sensors -> desaturated gray shell + dashed marker.

## Variants
- **Exploded Assembly**: `0%-100%` slider separating shell & sub-modules along normal axes (batteries, motors, medical).
- **Section Plane Cutaway**: `renderer.localClippingEnabled = true` live housing slice + highlighted section cap.
