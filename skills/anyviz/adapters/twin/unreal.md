# Unreal Engine 5 (UE5) Digital Twin Adapter

## Use
Command-center walls, 10M+ poly BIM/CAD, real-time GI mega-campuses/cities, zero-client-GPU browser delivery via **Pixel Streaming** (L1-L4).

## 1. Render & Lighting Map (`aesthetics/digital-twin.json`)
| `anyviz` Preset | UE5 PostProcessVolume / SkyAtmosphere |
|---|---|
| `daylight-architectural` | `DirectionalLight` (5600K, 6.5 lux) + `SkyAtmosphere` + `SkyLight` (Real Time Capture) + **Lumen GI & Reflections** + `ExponentialHeightFog` (`0.004`) + ACES Filmic |
| `cleanroom-industrial` | Overhead `RectLight` strips (5000K, `SourceWidth/Height` soft shadow) + Lumen GI + matte PBR epoxy floor + `Bloom Intensity <= 0.16` |
| `tactical-dark-optics` | Low-angle moon `DirectionalLight` (6500K) + local `SpotLight` bay/crane/apron spots + strict `Bloom Intensity <= 0.30`, `Emissive <= 3.5` (NO neon blow-out) |
| `cad-blueprint-xray` | Ortho/low-FOV `CineCameraActor` (`32 deg`) + Post-Process Sobel outline + Translucent Fresnel shell |

## 2. BIM / CAD / Geo & Scale Assembly
- **BIM/CAD**: **Datasmith** (Revit / Navisworks / Rhino / IFC / SolidWorks); retain metadata (`AssetUserData` / `DatasmithAssetUserData`) in `DatasmithImportOptions` -> map BIM ID to `anyviz` `id`.
- **Mega-poly & fleets**:
  - Static buildings/heavy machinery -> **Nanite** (L1-L4 zero LOD pop).
  - Repeated racks, cabinets, containers, poles, PV panels -> **PCG** or `HierarchicalInstancedStaticMeshComponent` (HISM) + `PerInstanceCustomData` (`index 0 = normalizedLoad`, `index 1 = statusCode`).
- **L3/L4 geo**: **Cesium for Unreal** + **Large World Coordinates (LWC double precision)** + `World Partition`.

## 3. 5 View Modes & Global MPC
Share `MPC_AnyvizTwin` across `M_TwinMaster` & post-process materials for flicker-free toggle:
```text
MPC_AnyvizTwin:
  Scalar: ViewMode        (0=Standard, 1=XRay, 2=Cutaway, 3=Thermal, 4=Flow)
  Scalar: CutawayHeightZ  (cm; WorldPosition.Z + Clip/OpacityMask live slice)
  Scalar: ShellOpacity    (X-Ray opacity 0.16-0.24 + Fresnel rim)
  Scalar: IsSimulated     (0=Real/Snapshot, 1=Simulated Scenario -> HUD honesty badge)
  Vector: ThermalRange    (MinVal, MaxVal, 0, 0)
```
- **Clay Analysis Layer & ramp**: `Thermal` / `Flow` sets static shells/towers to matte clay (keep Lumen AO + Sobel edges) - **NEVER** paint whole buildings/runways magenta/pink; heat ONLY via ground **Decal / Runtime Virtual Texture Gaussian map** (`1D LUT Texture`: `T_LUT_Inferno` / `T_LUT_Cividis`; **FORBID Rainbow/Jet**) + core heat-generating assets.
- **Dynamic flows**: **Niagara** (GPU Ribbon / Sprite) on `SplineComponent` for parcels, taxiways, hot/cold aisles, pipes; bind `User.FlowRate` & `User.StatusColor` to throughput/alarm.

## 4. Telemetry, Camera & Pixel Streaming Contract
```cpp
// UAnyvizTwinSubsystem (UGameInstanceSubsystem): single source of truth + stale detection
USTRUCT(BlueprintType)
struct FAnyvizAssetTelemetry {
    GENERATED_BODY()
    UPROPERTY(BlueprintReadOnly) FString AssetId;
    UPROPERTY(BlueprintReadOnly) FString Status;   // nominal | warning | critical | stale
    UPROPERTY(BlueprintReadOnly) FString Quality;  // live | stale | simulated | missing
    UPROPERTY(BlueprintReadOnly) float NormalizedLoad = 0.0f;
    UPROPERTY(BlueprintReadOnly) double LastTimestampUtc = 0.0;
};
```
- **Ingestion**: MQTT / WebSocket / Kafka Bridge -> `UAnyvizTwinSubsystem`; timeout -> `Quality = "stale"` -> desaturated gray + dashed outline; **NEVER** fake green.
- **Camera**: `ATwinOrbitPawn` (`SpringArmComponent` `CameraLagSpeed = 8.0`, Pitch `[-85 deg, -5 deg]` NO ground clip); bookmarks via `SetViewTargetWithBlend(TargetCamera, 0.7f, VTBlend_Cubic)`.
- **Web HUD + Pixel Streaming (recommended)**: UE5 streams 3D viewport; thin outer Web HUD keeps 3D viewport `>= 65%`; `emitUIInteraction()` / `addResponseEventListener()` exchanges identical JSON (`selectAsset` / `setViewMode` / `setCamera` / `setScenario`) -> `scripts/twin_gate.py` E2E QA.
