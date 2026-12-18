# L3 Campus, Port & Station Digital Twin

## Use
- `100m - 3km` outdoor facilities/stations: airport terminal & airside, automated port, wind/PV storage farm, HV substation, smart campus.
- Decisions: site awareness, landmark/vehicle coordination, runway/berth/lane conflicts, emergency simulation.

## Data
```json
{
  "scale": "L3_campus_industrial",
  "preset": "daylight-architectural",
  "infrastructure": {
    "runways_or_berths": [
      { "id": "RWY-28L", "name": "Runway 28L/10R", "length_m": 3400, "status": "nominal", "ops_per_hr": 38 }
    ],
    "landmarks": [
      { "id": "TERM-T2", "name": "Terminal 2 Concourse", "gates": 12, "occupancy_pct": 83.3 }
    ]
  },
  "assets": [
    {
      "id": "GATE-B04",
      "name": "Gate B04 · Flight CA981 (B787-9)",
      "subsystem": "concourse_b",
      "worldPos": [-28, 0, -14],
      "status": "warning",
      "quality": "live",
      "metrics": {
        "turnaround_min": { "value": 54, "unit": "min", "warn": 45, "crit": 60 },
        "pax_boarded_pct": { "value": 78, "unit": "%" },
        "fuel_flow_lpm": { "value": 920, "unit": "L/min" }
      }
    }
  ],
  "mobile_flows": [
    { "id": "TAXI-ALPHA", "medium": "aircraft_taxi", "waypoints": [[-40, 0, 12], [0, 0, 12], [58, 0, 26]], "activeUnits": 5, "avgWaitMin": 8.4 }
  ]
}
```

## Parameters
```json
{
  "span_m": [100, 3000],
  "camera_fov_deg": 44,
  "camera_near_m": 0.5,
  "camera_far_m": 12000,
  "polar_angle_rad": [0.08, 1.50],
  "day_night_toggle_optional": true,
  "max_overview_callouts": 7,
  "load_ramp": "load_cividis",
  "thermal_ramp": "thermal_inferno"
}
```

## Rules
- **Diegetic Data Viz (#1)** — encode core metrics directly in 3D space (readable without modals):
  - **Stand Ring**: dual concentric apron ring; outer arc = boarding (`0-100%`), inner arc/ticks = turnaround (`45m` warn, `60m` crit); idle = muted dashed; offline `STALE` = hatched gray.
  - **Fuel Micro-Flow**: glowing pulse ribbon along apron from jetbridge root to wing; width/speed = `fuelLpm` (`760-1240 L/min`).
  - **Runway/Taxiway Cadence**: low-saturation directional ripples along centerlines (`38 ops/hr` throughput & queue backlog).
- **Clearance, Zero-Collision & Zero-Floating (Hard Gate)**:
  - Stand gap `>= max_wingspan + 14m`; jetbridge flush `0.25m` outside left-front door (**NEVER** pierce fuselage) with grounded columns.
  - ALL landside viaducts/skybridges MUST have grounded piers (`min.y === 0`).
  - Continuous terrain/apron `>= 1600m × 1600m` to fog horizon (**NEVER** clip behind terminal leaving floating rear buildings).
  - Verify via `checkCollisions()`: `collisionCount === 0`, `floatingCount === 0`, `outOfGroundCount === 0`.
- **Full-Frame 3/4 Framing + High-Contrast Lighting (FORBID Top Empty Sky Band)**:
  - Default overview: close 3/4 oblique `30°-38°` (`azimuth ~32°`, `FOV 38°-42°`); landside apron, terminal facade, stands, taxiways & runway fill frame (`emptyVoidPct <= 22%`, `topBandEmptyPct <= 24%`).
  - Prefer **`twilight-golden-hour`** PBR (dark slate pavement + warm-gold interior-lit glazing + airfield lights) for crisp glowing diegetic rings/ribbons (optional daylight high-contrast toggle).
- **Clay Analysis & Cascade Simulation**:
  - `thermal` -> matte architectural clay + fine edges on buildings/tower/surroundings; smooth Gaussian thermal contours ONLY on active surface (exclude `STALE`).
  - `runway_closure` -> explicit `SIMULATED SCENARIO` badge + `7` zero-collision taxi queue + ICAO closure `×` + 3D crosswind ribbons.

## Variants
- **Day / Dusk-Night Lighting**: 1-click toggle between daylight architectural PBR and dark-optics airfield lighting.
- **GIS Geo-Alignment (CesiumJS / UE5 Cesium)**: route to `adapters/twin/cesium.md` or `adapters/twin/unreal.md` via ENU local tangent plane matrix.
