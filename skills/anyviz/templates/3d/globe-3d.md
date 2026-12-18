# 3D Globe Component (Opt-In 3D Globe Craft Module)

## Scope & Offline Asset
- **Opt-in ONLY, NEVER abuse**: ONLY for cross-continental/global lat/lon flows (air routes, shipping, orbits, cross-border settlement, global climate/routing) OR explicit user request. **FORBID** non-global data (DC topology, factory line, regional ops, order flow).
- **FORBID** hand-coded ~10-pt polygons. Offline HTML MUST embed **`assets/geo/world-land-110m.json`** (Natural Earth 1:110m: `128` coastline `rings` + `3,891` Fibonacci spherical `dots: [lon, lat, isCoast]`, offline, public domain).
- **Open palette**: dark-optics stack below = reference; freely adapt (charcoal-amber radar, deep pine finance, monochrome, daylight cartography) — NOT locked to ice cyan.

## 7-Layer Dark-Optics Stack (Canvas 2D / WebGL Mandatory Craft)
Stripe Globe / Cloudflare Radar / tactical fidelity; draw back-to-front. **FORBID** flat blue circles, dim sparse gray noise, fuzzy 1px lines.

### L1 · Deep-Space & Azimuth Bezel
- Radial `#040d1c -> #02060e` + `40-60` stars (`0.6-1.1px`, `alpha 0.12-0.28`).
- `R×1.14` ring (`0.7px`, `rgba(80,210,255,0.16)`), `3°` minor / `15°` major ticks, monospace `000°/090°/180°/270°`.
- `R×1.07` 2 counter-rotating dashed scan arcs + `4` corner calipers; `2` high-inclination elliptical orbital rings (front/back clipped) + `2-3` orbiting micro-glow nodes.

### L2 · Atmosphere Halo & Back Lattice
- `globalCompositeOperation='lighter'`: scatter `R×0.88 -> R×1.22` (`rgba(32,165,255,0.20) -> 0`).
- Back hemisphere (`z < 0`) ghost dots (`isCoast===1` or every 2nd dot, `rgba(64,196,255,0.08-0.12)`) -> 3D glass depth (NOT flat disc).

### L3 · Obsidian Core & Terminator
- Directional fill from `(-0.42,-0.36,0.83)`: lit `#0d2847`, mid `#061529`, night `#020812` (**NEVER** milky cyan fog over sphere).
- Front-only `15°` graticule (`0.5px`, `rgba(76,198,255,0.08)`), attenuated by `z`.

### L4 · Real Landmasses (`assets/geo/world-land-110m.json`, 3 Sub-Layers)
Sharp outlines (Europe, Africa, Arabia, India, SE Asia, E Asia, Americas):
1. Front horizon-clipped `rings` fill: `rgba(24,112,162,0.24)`.
2. Front coastline stroke: `0.9px`, `rgba(96,232,255,0.56)`.
3. Front `dots` (`z > 0`), Lambert + Fresnel boost: coast (`isCoast===1`) `#8ff6ff`, `r=1.35px`, `alpha=0.45+0.50*light`; inland (`isCoast===0`) `#44c8f5`, `r=1.0px`, `alpha=0.26+0.42*light`.

### L5 · Dual Fresnel Limb
- `globalCompositeOperation='lighter'`: inner halo `lineWidth=10px` `rgba(45,212,255,0.14)` clipped inside + sharp rim `lineWidth=2.0px`, `#78f5ff -> #22a8ff`, `alpha 0.78` (brighter lit, tapered night).

### L6 · Pure Lighthead + Exponential-Decay Comet Arcs (NO Static Tracks, Additive Bloom)
**FORBID** permanent 100%-length solid lines / wire loops:
- Rest: `static_track_at_rest: "none"`; ONLY hover/select shows dashed guide (`alpha <= 0.08`).
- Comet arcs: high-arch 3D great-circle (`apex 0.18-0.38×R`, back-culled), `1-2` staggered pulses/corridor:
  - Trailing tail ONLY: `34%-48%` arc behind head `t` (`24-32` segs); `u ∈ [0,1]` (tail `0`->head `1`): `alpha = pow(u, 2.8)`, width `0.25px -> 2.4px`.
  - `lighter` 3-layer bloom: outer `6px @ 0.12*alpha` + core `2.2px @ 0.58*alpha` + front-25% white core `1.0px @ 0.92*alpha`.
  - Head star `#ffffff`, `r=2.2px` + radial glow `r=10px`; seamless tail fade (NO cutoff).
  - Ground shadow echo under pulse ONLY (`alpha <= 0.16`, follows tail ONLY, NO full track) -> 3D altitude cue.
- Color restraint (`aesthetics/chart-proportions.json`): normal flows = chosen primary hue (cyan, amber gold, emerald, platinum — NOT locked); ONLY top anomaly/bottleneck lights alert accent; **FORBID** rainbow neon.
- Target impact: tangent-plane basis -> `2` foreshortened concentric ripple rings + normal light spike (`14-28px`, white hot tip).

### L7 · Chamfered Glass 45° Tactical Callouts
- 45° laser leader from node top (glowing hollow origin ring + vertex micro-dot) -> chamfered frosted-glass plaque (`rgba(5,16,30,0.84)`, `1px` top/left bevel, micro corner ticks; **FORBID** plain black boxes).
- 2-row monospace: top = colored hub code badge (e.g. 3-letter) + city/node name; bottom = data metric + status. Auto quadrant & collision avoidance.

## Interaction (Hard)
- `dragOrbit` (`pointerdown/move/up` + `setPointerCapture` + `grab/grabbing` + inertia + `[-55°, +55°]` lat clamp + `>4px` drag/click split) + arrow keys.
- Motion/glow default ON (`prefers-reduced-motion: reduce`, hover pauses auto-rotate). **FORBID** header/footer debug buttons (`Auto-Rotate`, `Reset Orbit`, `Arcs: LIVE`, `Data Table`).
