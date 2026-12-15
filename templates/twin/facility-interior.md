# L2 Facility & Interior Digital Twin

## Use
- `10m - 200m` indoor spaces: smart sorting hub, data center hot/cold aisles, assembly shop, hospital ER/OR floor, HVAC/energy floor.
- Decisions: shell cutaway, instanced equipment monitoring, indoor logistics/airflow/crowd bottlenecks, click-to-inspect drilldown.

## Data
```json
{
  "scale": "L2_facility_interior",
  "preset": "cleanroom-industrial",
  "zones": [
    { "id": "ZONE-ASRS", "name": "High-Bay AS/RS Storage", "bounds": [-36, 0, -22, 24, 14, 18], "utilization_pct": 84.2 },
    { "id": "ZONE-SORTER", "name": "Cross-Belt Sorter Loop", "bounds": [-8, 0, -18, 28, 5, 16], "utilization_pct": 91.5 },
    { "id": "ZONE-DOCK", "name": "Outbound Dispatch Docks", "bounds": [24, 0, -22, 16, 6, 36], "utilization_pct": 76.0 }
  ],
  "assets": [
    {
      "id": "SRT-LOOP-01",
      "name": "Primary Cross-Belt Sorter",
      "zoneId": "ZONE-SORTER",
      "category": "conveyor",
      "worldPos": [6, 1.4, -2],
      "status": "warning",
      "quality": "live",
      "metrics": {
        "throughput_pph": { "value": 14820, "unit": "pph", "warn": 14000, "crit": 16500 },
        "jam_rate_pct": { "value": 1.4, "unit": "%", "warn": 1.2, "crit": 2.5 }
      }
    }
  ],
  "flows": [
    { "id": "INBOUND-MAIN", "medium": "parcel_flow", "waypoints": [[-30, 1.2, -10], [-6, 1.2, -10], [18, 1.2, -10], [28, 1.2, 4]], "rate": 14820, "unit": "pph" }
  ]
}
```

## Parameters
```json
{
  "span_m": [10, 200],
  "camera_fov_deg": 42,
  "camera_near_m": 0.2,
  "camera_far_m": 1500,
  "polar_angle_rad": [0.10, 1.48],
  "roof_cutaway_default": true,
  "instancing_threshold": 12,
  "thermal_ramp": "thermal_inferno",
  "load_ramp": "load_cividis",
  "max_overview_callouts": 7
}
```

## Rules
- **Diegetic Data Viz (#1)** — embed warehouse/sorter/AMR/dock metrics directly in 3D space (readable without lists):
  - **Volumetric Fill Plane**: translucent capacity plane + highlight waterline on `ASRS-A / B / C` rack faces (`82.5% / 91.8% / 78.3%`).
  - **Dock Gauges**: solid loading bars (`84% / 62% / 94%`) + dwell ticks on active dock floors/trailer roofs; offline `DOCK-07` = hatched desaturated gray.
  - **Sorter Ribbon + Chute Thermal**: translucent flow ribbon along cross-belt/inbound; gradient buffer halo at `CHUTE-04` + coordinate-stepped parcel stacks (**NEVER** interpenetrating).
- **Clearance & Zero-Collision (Hard Gate)**:
  - Steel columns strictly on perimeter (`x = ±halfW`, `z = ±halfD`); **FORBID** interior columns piercing cross-belt, catwalk, chutes, or AMR lanes.
  - Catwalk `>= 1.2m` above parcels; outbound trailer rear flush with dock bumper & roof `>= 0.5m` below canopy; jammed parcels ordered along chute (**NEVER** pierce gantry).
  - Verify `0` collisions on independent physical entities via `checkCollisions()`.
- **Full-Frame 3/4 Framing + High-Contrast Materials + Compact Layout (FORBID Empty Wasteland)**:
  - Close 3/4 diagonal perspective filling frame edge-to-edge (`emptyVoidPct <= 22%`).
  - **`cleanroom-industrial`**: slate polished epoxy floor `#7D8896` + dark charcoal steel `#1F2C3D` + warm high-bay light pools; **FORBID** light-gray-on-light-gray.
  - Pack AS/RS, sorter, AMR lanes, pallet buffer & docks tightly (NO bare floor expanses; keep `Box3` `0` collisions).
- **Clay Analysis & Jam Cascade**:
  - `thermal` -> matte architectural clay + fine edges on roof/walls; smooth Gaussian thermal contours ONLY on active surface (exclude `DOCK-07`).
  - `chute_jam_surge` -> explicit top `SIMULATED SCENARIO` banner + `98%` ordered jam buildup + throughput drop + `5` zero-collision queued AMRs in east lane.

## Variants
- **Stacked Floorplate Explode**: drawer slide-out / vertical lift per floor (hospitals/offices: bed flow, HVAC risers).
- **Hot/Cold Aisle Thermal**: cold-aisle blue-cyan rising airflow + hot-aisle amber return streamlines + raised-floor plenum cutaway.
