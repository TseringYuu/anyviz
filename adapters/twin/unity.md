# Unity (URP / HDRP) Digital Twin Adapter

## Use
Cross-platform industrial twins (L1-L4): **Windows/macOS desktop, iPad/industrial tablet, VR/MR (Vision Pro / Quest / HoloLens), Unity WebGL**.

## 1. Pipeline & `aesthetics/digital-twin.json` Mapping
- **URP (default)**: WebGL, tablet, XR, mid/large campus/factory/airport; `SRP Batcher` + `ACES Tonemapping` (Volume Override) + `Forward+`.
- **HDRP**: fixed showroom high-spec hosts, `Physically Based Sky`, microsurface PBR.

| `anyviz` Preset | Unity Volume + Lighting |
|---|---|
| `daylight-architectural` | `Directional Light` (5600K, Intensity `2.4`, Soft Shadows) + Procedural/Physical Sky + `Tonemapping: ACES` + `Bloom <= 0.12` |
| `cleanroom-industrial` | `5000K` overhead diffuse + Baked Reflection Probe + light-gray epoxy `Lit` PBR (`Smoothness 0.38`, `Metallic 0.08`) |
| `tactical-dark-optics` | Deep-blue night env + low-angle rim + local `Spot/Point Light` apron/bay spots + `Bloom Threshold 1.1, Intensity <= 0.30` |
| `cad-blueprint-xray` | Low-FOV camera (`34 deg`) + Renderer Feature screen-space outline + Shader Graph Fresnel translucent shell |

## 2. Assets, Instancing & Shader Graph Modes
- **Runtime GLB/glTF**: **glTFast** (`com.unity.cloud.gltfast`) loads Draco GLB on demand -> attach `TwinAssetAnchor`, register `AssetId`.
- **Dense fleets** (racks, cabinets, containers, pallets): `Graphics.RenderMeshInstanced` + `MaterialPropertyBlock` (`_LoadNormalized`, `_StatusCode`) -> Draw Calls `< 100`.
- **5 Shader Graph Modes**:
  - `Standard`: URP/HDRP Lit PBR.
  - `X-Ray`: Fresnel + transparent shell (`Alpha = 0.18`), internals opaque.
  - `Cutaway`: `AlphaClip` where `Position (World).y > _CutawayHeight` for live slice.
  - `Thermal`: Clay Analysis Layer: static shells/non-thermal structures -> matte clay + structural outlines (**NEVER** paint whole building pink); heat ONLY via floor **URP Decal Projector Gaussian map** + core assets sampling `Texture2D _ThermalLUT` (`thermal_inferno` / `load_cividis`, WrapMode=`Clamp`; **FORBID Rainbow**).
  - `Flow`: `VFX Graph` (GPU particles) or `LineRenderer` UV-scroll texture for parcel/flight/airflow direction & density.

## 3. Cinemachine & C# Bidirectional Telemetry Store
```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public enum TwinViewMode { Standard, XRay, Cutaway, Thermal, Flow }
public enum TelemetryQuality { Live, Stale, Simulated, Missing }

[Serializable]
public class TwinAssetState {
    public string assetId;
    public string status;           // nominal | warning | critical | stale
    public TelemetryQuality quality;
    public float normalizedLoad;
    public double lastUpdatedUtc;
    public Dictionary<string, float> metrics = new();
}

public class AnyvizTwinStore : MonoBehaviour {
    public static AnyvizTwinStore Instance { get; private set; }
    public TwinViewMode CurrentViewMode { get; private set; } = TwinViewMode.Standard;
    public bool IsSimulatedScenario { get; private set; }

    public event Action<string> OnAssetSelected;
    public event Action<TwinViewMode> OnViewModeChanged;
    public event Action<TwinAssetState> OnTelemetryUpdated;

    public void SetViewMode(TwinViewMode mode) {
        CurrentViewMode = mode;
        Shader.SetGlobalInt("_AnyvizViewMode", (int)mode);
        OnViewModeChanged?.Invoke(mode);
    }

    public void SelectAsset(string assetId) => OnAssetSelected?.Invoke(assetId);
}
```
- **Camera**: **Cinemachine 3.x** named virtual cameras (`Overview` / `ZoneFocus` / `Bottleneck` / `TopPlan`), `CinemachineBrain` `EaseInOut 0.7s`; orbit locks `VerticalAxis.Range = (5 deg, 86 deg)` (NO ground clip); reduced motion -> blend `0`.
- **Telemetry & honesty**: MQTT (`MQTTnet`) / SignalR / WebSocket; timeout -> `TelemetryQuality.Stale` + desaturated gray shell; simulation runs pure C# deterministic solver w/ persistent top HUD `SIMULATED SCENARIO` banner.
- **WebGL**: bridge `window.__ANYVIZ_TWIN__` <-> `AnyvizTwinStore` via `jslib` -> `scripts/twin_gate.py`.
