# Digital Twin Specification

> **Model Capability Advisory**: 3D digital twins require strong spatial reasoning, PBR lighting, camera kinematics, raypicking, and shader/graphics coding.
> - Strong reasoning/coding models: generate parametric 3D twins or native engine scripts (UE5 / Unity / Blender) directly.
> - Weaker 3D models or blocky geometry -> switch immediately (NEVER ship crude fake 3D):
>   1. **External GLB / glTF / BIM mount**: load existing CAD/BIM/Blender model; focus model on camera bookmarks, telemetry binding, cutaway/thermal layers, HUD.
>   2. **2.5D isometric SVG twin**: when WebGL unavailable or lightweight model needed, use isometric vector floorplan + live flow/thermal overlays + click inspector.

---

## 1. Diegetic Data-First Law & Spatial Gate

**First duty = data visualization**, NOT 3D game map, data-silent archviz walkthrough, or 2D sidebar bolted onto 3D toy. Weave abstract telemetry (progress, load, flow, level, heat) softly into simulated physical space so readers read status, bottlenecks, and flow without clicking popups.

**Visual Priority**: `1. Diegetic spatial data (hero) > 2. Zero-collision accurate core facility > 3. Sculpted light & contact AO > 4. Context surroundings (restrained bonus ONLY)`.

| Meet `>= 2` -> Build Digital Twin | Otherwise -> Honest Fallback |
|---|---|
| Decision requires 3D spatial adjacency (blocked stand, taxiway conflict, hot rack, jammed chute) | Trend / rank / financial share only -> `operating-report.md` or single chart |
| Needs physical cutaway or layered 3D flow (gearbox, hot/cold aisle, utility layers) | Intercontinental macro arcs only -> `monitoring-wallboard.md` + `templates/3d/globe-3d.md` |
| Needs click-asset-to-inspect or spatial fault/load cascade simulation | 3–5 aggregate KPIs, no spatial coords -> `monitoring-wallboard.md` |

---

## 2. Four Metric Spatial Scales

NEVER mix battery-pack and airport camera/LOD rules. Pick scale + template before modeling:

| Scale | Template | Span | FOV / Near | Spatial Focus |
|---|---|---|---|---|
| **L1 Equipment** | `templates/twin/equipment-assembly.md` | `0.1m–20m` | `32°–38°`, `near 0.05` | Multi-part assembly, cutaway/explode, kinematics, local heat |
| **L2 Facility Interior** | `templates/twin/facility-interior.md` | `10m–200m` | `38°–45°`, `near 0.2` | Cutaway shell, floor markings, dense equipment, flow lanes |
| **L3 Campus / Hub** | `templates/twin/campus-industrial.md` | `100m–3km` | `40°–48°`, `near 0.5` | Apron/road/runway/berth ground, landmark assets, moving vehicles |
| **L4 City / Corridor** | `templates/twin/city-corridor.md` | `1km–50km+` | `42°–50°`, `near 2.0` | WGS84/ENU coords, LOD0–3 buildings, above/underground utilities |

---

## 3. Five-Layer Spatial Craft & Hard Physics Contracts

Avoid 3 classic failures: (1) telemetry hidden in popups; (2) guessed coords causing interpenetration/floating; (3) wasted frame on empty lawns/white boxes. Enforce all 5 layers across Web/UE5/Unity/Blender:

1. **Layer 1 · Diegetic Spatial Data (Top Priority, `>= 3` channels)**:
   - **Proportional architectural inlays**: draw progress/load softly on host's ONE best surface spanning **`65%–85%` of host `Box3` main span** (e.g. 270° stand boarding/turnaround ring; full-width translucent dock/bay bar with `ID + % + dwell` + threshold tick). **FORBID cramped opaque black floor stickers**.
   - **Volumetric fill curtains**: translucent glass level sheets + bright top meniscus on racks, tanks, or cabinets (3D bar chart embedded in structure).
   - **Facility micro-flow**: subtle animated flow ribbons, sub-floor pulse lines, local heat halos.
   - **Single-Anchor Non-Duplication (HARD GATE)**:
     - Each `(assetId, metricKey)` gets **at most 1 diegetic 3D anchor** on clearest physical surface (indoor apron OR trailer roof; top OR side — NEVER both).
     - Multiple metrics on one asset -> orthogonal visual channels (e.g. channel A = fill, channel B = temp/rate); NEVER copy same gauge across adjacent surfaces.
     - 3D vs 2D dedup: if 3D inlay clearly reads value, show 2D callout ONLY for `warning`/`critical`/`stale` focus.
     - Web MUST register via `registerDiegeticBinding(assetId, metricKey, anchorSurface)` and report `diegeticBindings` + `duplicateDiegeticBindings` in `craftStats` (`twin_gate.py` FAILS if `duplicateDiegeticBindings > 0`).
   - **Restraint**: low-saturation matte architecture lets translucent data layers (`opacity 0.28–0.78`) lead.

2. **Layer 2 · Parametric Clearance, Zero Interpenetration & Physical Continuity (HARD GATE)**:
   - **Derive coords from shared constants** (`columnX = ±hallHalfW`, `jetbridgeEnd = doorPos - clearance`, `trailerRearX = dockWallX + bumperDepth`, `chuteStackY = chuteDeckY + cartonH/2`). NEVER guess isolated coordinates.
   - **Columns on wall axes ONLY**: NEVER intersect conveyors, walkways, aisles, or stand safety boxes; light poles outside stand lines.
   - **Clearances**: static parts `>= 0.25m`, vehicle lanes `>= 2.0m`, wingtips `>= 10m`; mating parts flush at target surface with ZERO penetration.
   - **Universal Physical Flow Continuity & Unlabeled Silhouette Law (HARD GATE)**:
     - **NO logical dead-ends**: define end-to-end `FLOW_TOPOLOGY` (`inbound -> junction -> core -> junction -> outbound`) before building. Mechanically connected interfaces MUST open guardrails and mate cleanly (**gap `<= 0.15m`**), verified via `window.__ANYVIZ_TWIN__.checkTopology()` (`disconnectedCount === 0`). Vehicle transfers (AMR/forklift/shuttle) MUST sit between real upstream/downstream handoff stations — NEVER sever a continuous conveyor/pipe mid-air.
     - **Recognizable without labels**: every vehicle, machine, and landmark MUST be identifiable from overview silhouette with ALL labels hidden. FORBID mystery colored cubes on glowing neon bowling-lane strips; use restrained painted industrial floor lanes + subtle arrows.
   - **Automated `Box3` collision & grounding gate**:
     - Grounded assets MUST touch ground (`Box3.min.y <= 0.12m`); bridges/ramps/jetbridges MUST have piers to `y = 0` (ZERO floating slabs).
     - Outdoor ground extends continuously to fog horizon (`>= 1600m × 1600m`) — ZERO cliff drop-offs behind buildings.
     - Web `checkCollisions()` MUST verify `collisionCount === 0`, `floatingCount === 0`, `outOfGroundCount === 0` (`twin_gate.py` hard FAIL on any violation).

3. **Layer 3 · Full-Bleed 3/4 Framing, High Contrast & Operational Density**:
   - Pull overview camera `35%–45%` closer at **3/4 architectural angle** (`azimuth 28°–42°`, `elevation 30°–38°`, `FOV 36°–42°`) filling viewport edge-to-edge. Gate: `emptyVoidPct <= 22%`, `topBandEmptyPct <= 24%`.
   - Avoid pale-grey-on-pale-grey washout: pair high-contrast substrate (`twilight-golden-hour` or `cleanroom-industrial` `#647080` floor + `#1B2636` steel) with crisp angled shadows.
   - **Roof/facade separation & silhouette craft**: separate roof cap material from side curtain-wall textures (NEVER leak window texture onto roofs); background buildings use matte low-contrast surfaces + subtle ribbon glazing (**FORBID random bright-yellow/blue mosaic pixel windows**). Split vehicles/aircraft/equipment into recognizable subparts (body, cab/windshield, wheels/gear, ribs/engines); batch repeated meshes via `InstancedMesh`/`mergeGeometries` keeping `drawCalls <= 150`. Fill functional gaps realistically (staging buffers, chargers, GSE, safety markings) while maintaining `0` collisions + contact AO.

4. **Layer 4 · Data-Driven Kinematics & Matte-Clay Analysis Modes**:
   - Bind animation speed/density to live metrics (aircraft taxiing, parcel throughput/jam queue, stacker cranes, AMR dispatch).
   - `thermal`/`flow`/`xray`/`cutaway`: matte clay base + smooth Gaussian isoline heatmap or 3D directional flow ribbons; `STALE` nodes hatched desaturated gray, excluded from interpolation.

5. **Layer 5 · Viewport-First Minimal HUD**:
   - Keep **unobstructed 3D viewport `>= 72%`**, center 35% zero occlusion: thin top KPI/status bar, compact bottom mode/camera/sim bar, `<= 6` non-overlapping overview callouts; click entity -> lightweight contextual inspector card.

### External GLB / glTF Mounting Protocol
When factual `.glb`/`.gltf` (+ optional node manifest) provided:
1. **Load verbatim via `GLTFLoader`**: NEVER discard or redraw provided architecture/equipment.
2. **Static Infrastructure vs Dynamic Cargo**: factual BIM/CAD models contain static facility/empty racks/empty conveyors/empty chassis (`containsBakedCargo: false`). NEVER assume cargo baked in GLB — dynamically instantiate & animate pallets, moving parcels, jam pileups, and vehicle payloads via `InstancedMesh` from live telemetry + manifest slots/splines.
3. **Node-`Box3` diegetic fit**: bind nodes by ID, read world `Box3`, mount `65%–85%` full-span inlays/glass curtains/flow ribbons/STALE hatch/contact AO flush with `duplicateDiegeticBindings === 0`.
4. **Non-destructive PBR & clay swap**: enable cast/receive shadows + low-IBL `RoomEnvironment`; cache `mesh.userData.origMaterial` so `standard/thermal/xray/cutaway/flow` swap losslessly.
5. **Ready barrier**: set `window.__ANYVIZ_TWIN_LOADING__ = true` during load -> `false` only after GLB mount, dynamic cargo, diegetic bindings, colliders, and first frame finish.

---

## 4. Five High-Contrast PBR Presets & Sculpted Lighting Laws

Read `aesthetics/digital-twin.json`; pick preset by domain/time (NO single neon-blue look, NO washed-out flat grey):
1. `twilight-golden-hour`: deep blue dusk + warm `16°` low sun + warm interior glass glow + dark slate apron. Best: airports, ports, bridges, hubs.
2. `daylight-architectural`: `26°` warm angled sun + blue sky fill + crisp dark-vs-light material contrast. Best: campuses, wind/solar sites, hospitals.
3. `cleanroom-industrial`: `28°` warm key sun (`~3.1`) casting sharp truss/wall shadows + restrained cool sky hemi (`~0.40`, ground `#182230`) + low `RoomEnvironment` (`<= 0.30`) + slate epoxy `#647080` + charcoal steel `#1B2636`. Best: logistics hubs, data centers, gigafactories.
4. `tactical-dark-optics`: deep slate night + `24°` moonlight rim + local task lights; `90/8/2` emissive restraint, `bloom <= 0.30`. Best: night ports, substations, corridors.
5. `cad-blueprint-xray`: clean light ground + crisp structural edges + translucent shell. Best: L1 equipment cutaways, underground utilities.

**Sculpted Key-to-Fill & Clay-Thermal Laws (HARD GATES)**:
- `ACESFilmicToneMapping` (exposure `0.98–1.05`) + `2048×2048` `PCFSoftShadowMap` with shadow frustum tightly fitted to hero assets.
- Keep `scene.environmentIntensity ∈ [0.22, 0.35]` (NEVER default `1.0` or `> 0.45` — white-box IBL washes out cast shadows!).
- Single key shadow light + cool hemi (dark ground `#182230`) + subtle rim; FORBID stacked shadowless fill lights. Enforce `keyToFillRatio = key / (hemi + rim + env) >= 2.4` (recommend `>= 3.0`) and luminance dynamic range `p95 - p05 >= 0.22`. Report both in `craftStats`.
- **Clay-Thermal Law**: NEVER paint whole buildings/towers/runways neon magenta! In `thermal`/`flow`/`xray`, turn non-thermal structures matte clay (`#CBD4DF` light / `#182232` dark) with thin edges; render smooth Gaussian contour heatmap (`thermal_inferno` or `load_cividis`) ONLY on work surfaces + bottleneck assets (high-sat pixels `2%–38%`); exclude `STALE` nodes; FORBID Rainbow/Jet.

---

## 5. Five Engineering View Modes & Telemetry Contract

| Mode | Visual Mechanism | Use |
|---|---|---|
| `standard` | Sculpted PBR + shadows + live kinematics | Ops monitoring, spatial awareness |
| `xray` | Outer shell translucent (`opacity 0.14–0.24`) + structural edges; highlight internals | Inspect hidden equipment/pipes |
| `cutaway` | Clipping plane or roof/cover lift | Multi-level / internal inspection |
| `thermal` | Matte clay context + smooth Gaussian isoline heatmap (`thermal_inferno`/`load_cividis`) + calibrated scale; `STALE` hatched & excluded | Hotspot & congestion diagnosis |
| `flow` | Translucent clay (`opacity 0.24`) + 3D animated chevron ribbons & rate-bound particles | Bottleneck, routing & queue analysis |

**Single Source of Truth (`window.__ANYVIZ_TWIN__` on Web / `TwinTelemetryStore` native)**:
```json
{
  "meta": { "title": "Scene Title", "scale": "L3_campus_industrial", "preset": "daylight-architectural", "dataSource": "synthetic", "mode": "snapshot", "viewMode": "standard", "activeCamera": "overview", "timestamp": "2026-12-14T10:15:00Z" },
  "assets": [{ "id": "GATE-B04", "name": "Gate B04 · Flight CA981", "subsystem": "concourse_b", "status": "warning", "quality": "live", "metrics": { "turnaround_min": { "value": 52, "unit": "min", "warn": 45, "crit": 60 }, "boarding_pct": { "value": 74, "unit": "%" } } }],
  "flows": [{ "id": "FLOW-RWY28", "from": "GATE-B04", "to": "RWY-28L", "rate": 38, "unit": "ops/hr", "status": "nominal" }]
}
```
- **Required Web API**: `getState()`, `selectAsset(id)`, `setViewMode(mode)`, `setCamera(bookmarkId)`, `setScenario(scenarioId)`, `setReplayProgress(t)`, `checkCollisions()`, and `checkTopology()` (mandatory when continuous flow networks exist).
- `getState()` MUST include `craftStats: { texturedMaterials, contactAoDecals, hasSkyDomeOrContext, clayThermalContext, diegeticDataChannels, diegeticBindings, duplicateDiegeticBindings, environmentIntensity, keyToFillRatio }` + `renderStats: { drawCalls, triangles }`.
- **Bidirectional pick**: hover -> lightweight tooltip + highlight; click (`drag <= 4px`) -> smooth fly (`500–900ms`) + contextual inspector (values, units, thresholds, timestamp, quality `live|stale|simulated|missing`). HUD click -> fly camera + pulse ring.

---

## 6. Deterministic Simulation & Data Honesty

1. Pure state function `computeTwinState(baseline, scenarioId, t)` for snapshot/replay/simulation — reproducible, ZERO random drift.
2. Provide 1–2 domain-authentic cascade fault/surge scenarios updating upstream queues, downstream throughput, thermal colors, and 3D kinematics together.
3. **Honesty rules**: simulation active -> top **`SIMULATED SCENARIO`** badge + 1-click reset; offline sensors -> **`STALE`/`MISSING`** hatched desaturated grey + last-seen timestamp (NEVER green `0`); sample data -> visible `Synthetic Telemetry` tag.

---

## 7. Camera Safety & Accessibility

- Damped orbit (LMB orbit, RMB/`Shift`+LMB pan, wheel zoom); hard clamp **`polarAngle ∈ [0.08, 1.53] rad`** (NEVER clip below ground or flip); set `minDistance`/`maxDistance`.
- `>= 3–4` smooth camera bookmarks + `R` reset + arrow-key nudge.
- Honor `prefers-reduced-motion: reduce`: pause auto-orbit & particle motion; keep static geometry, thermal colors, camera switches, and asset inspection 100% functional + keyboard-accessible asset list.

---

## 8. Cross-Engine Routing & Mandatory 5-Point Pre-Delivery Self-Audit

**After `twin_gate.py`, visually inspect EVERY rendered screenshot against all 5 checks — ANY failure = fix immediately BEFORE handoff**:
1. **End-to-end physical continuity**: every inbound -> core -> outbound conveyor, chute, boom, pipe, or taxiway visibly mates with ZERO dead-ends, ZERO guardrail blocks, ZERO unexplained gaps.
2. **Domain engineering sense**: layout and flow match real-world ops (direct-load booms feed trailers directly; vehicle transfers bridge real handoff docks).
3. **Unlabeled silhouette clarity**: hide all text -> every equipment/vehicle type still unmistakable; ZERO mystery blocks or neon bowling-lane strips.
4. **Single-anchor dedup & legibility**: each metric on ONE best surface (`duplicateDiegeticBindings === 0`); floor/wall inlays cleanly legible in overview, zero overlapping strips, zero cramped black stickers.
5. **Sculpted light & volume**: angled key sun casts crisp wall/floor shadows with clear lit-vs-shaded depth (NOT washed flat by IBL).

| Target Runtime | Adapter | Verification |
|---|---|---|
| Browser HTML / Three.js / R3F | `adapters/twin/three-r3f.md` + `adapters/web/three.md` | `scripts/twin_gate.py` + 5-point visual audit |
| Large GIS / 3D Tiles | `adapters/twin/cesium.md` | `scripts/twin_gate.py` + geo alignment check |
| WebGL / WebGPU engine | `adapters/twin/babylon.md` | `scripts/twin_gate.py` |
| Showroom / Pixel Streaming / BIM | `adapters/twin/unreal.md` | Full UE5 project layout, MPC/Niagara map, BP/C++ contract |
| Industrial tablet / XR / Unity | `adapters/twin/unity.md` | URP/HDRP pipeline, Shader Graph, Cinemachine, C# telemetry |
| Asset decimation / photoreal bake | `adapters/twin/blender.md` | Executable `bpy` script + headless `blender -b -P` render check |
