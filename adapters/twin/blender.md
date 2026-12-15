# Blender 4.x (`bpy`) Digital Twin Pipeline & Renderer

## Use
Dual role in `anyviz` twins:
1. **Asset Pipeline**: clean CAD/BIM/procedural normals, bevel, decimate `LOD0-LOD2`, bake AO/PBR, export **Draco GLB** -> Three.js / R3F / CesiumJS / Babylon.js / Unity / UE5.
2. **Headless Renderer**: `bpy` drives ramps from telemetry JSON, Boolean Cutaway, camera paths, **EEVEE Next / Cycles** (`blender -b -P build_twin.py`) for stills & video.

## 1. `aesthetics/digital-twin.json` -> Blender 4.x Scene & PBR
```python
import bpy, json, math
from pathlib import Path

def hex_to_linear_rgba(hex_str: str, alpha: float = 1.0):
    h = hex_str.lstrip("#")
    vals = [int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in vals]
    return (*lin, alpha)

def configure_anyviz_scene(spec_path: str, preset_name: str = "daylight-architectural"):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    preset = spec["lighting_and_pbr_presets"][preset_name]
    scene = bpy.context.scene

    # Physical tone mapping (AgX / ACES Filmic)
    scene.render.engine = "BLENDER_EEVEE_NEXT"  # "CYCLES" for photoreal stills
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.exposure = math.log2(max(0.1, preset["tone_mapping"]["exposure"]))

    # World ambient
    world = scene.world or bpy.data.worlds.new("AnyvizWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = hex_to_linear_rgba(preset["background_hex"])
        bg.inputs[1].default_value = preset["lights"]["sky_hemisphere"]["intensity"]

    # Key sun
    sun_cfg = preset["lights"]["key_sun"]
    sun_data = bpy.data.lights.new("AnyvizKeySun", type="SUN")
    sun_data.energy = sun_cfg["intensity"] * 1.4
    sun_data.color = hex_to_linear_rgba(sun_cfg["color_hex"])[:3]
    sun_data.angle = math.radians(1.5)  # soft penumbra
    sun_obj = bpy.data.objects.new("AnyvizKeySun", sun_data)
    scene.collection.objects.link(sun_obj)
    sun_obj.rotation_euler = (
        math.radians(90 - sun_cfg["elevation_deg"]),
        0.0,
        math.radians(sun_cfg["azimuth_deg"]),
    )
    return preset

def make_pbr_material(name: str, mat_cfg: dict):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hex_to_linear_rgba(mat_cfg["color_hex"])
    bsdf.inputs["Roughness"].default_value = mat_cfg["roughness"]
    bsdf.inputs["Metallic"].default_value = mat_cfg["metalness"]
    if "transmission" in mat_cfg and "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = mat_cfg["transmission"]
        bsdf.inputs["IOR"].default_value = mat_cfg.get("ior", 1.52)
    return mat
```

## 2. Bevels, Collections & Tagging
- **Bevel**: ALL primary buildings/equipment MUST attach `BEVEL` (`width = 0.03-0.12m`, `segments = 2`, `harden_normals = True`) -> edge specular, NO sharp 90-deg corners.
- **Collections** (match `guides/digital-twin.md`):
  - `01_Ground_Apron`: site anchor & markings
  - `02_Shell_Envelope`: roof/shell for `cutaway` Boolean / `xray`
  - `03_Structure_MEP`: trusses, pipe racks, cable trays, secondary MEP
  - `04_Assets_Telemetry`: telemetry assets w/ `obj["anyviz_asset_id"] = "GATE-B04"`
  - `05_Flows_Kinematics`: curves + instanced vehicles/particles
- **Modes**:
  - `cutaway`: `BOOLEAN (DIFFERENCE)` on `02_Shell_Envelope` -> animatable `CutawayBox`.
  - `thermal`: Clay Analysis Layer: `02_Shell_Envelope` & non-thermal structures -> matte clay + thin Freestyle edges; smooth Gaussian heatmap ONLY on work ground + tint heat/high-load cores via 7-stop `ColorRamp` (`thermal_inferno` / `load_cividis`). **NEVER paint whole building neon pink.**

## 3. Draco GLB Export (Web / UE5 / Unity)
```python
def export_twin_glb(filepath: str):
    bpy.ops.export_scene.gltf(
        filepath=filepath,
        export_format="GLB",
        export_yup=True,                   # WebGL/glTF Y-Up
        export_apply=True,                 # apply Bevel/Array
        export_extras=True,                # keep custom props (anyviz_asset_id)
        export_cameras=True,               # export camera bookmarks
        export_draco_mesh_compression_enable=True,
        export_draco_mesh_compression_level=6,
        export_materials="EXPORT",
        export_image_format="WEBP",
    )
```
- **Pre-export 4-check**: `Apply Scale`; ground `min.z == 0` (NO floating); Web scene `<= 500k` tris; ONLY standard `Principled BSDF` sockets (100% cross-engine fidelity).

## 4. Headless CLI Verification
```bash
blender -b --python build_twin.py -- --spec aesthetics/digital-twin.json --mode standard --out overview.png
blender -b --python build_twin.py -- --spec aesthetics/digital-twin.json --mode thermal --out thermal.png
```
