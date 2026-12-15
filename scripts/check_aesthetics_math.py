#!/usr/bin/env python3
"""Mathematical aesthetics completeness verifier for anyviz.

Verifies all theme JSON files and visual-craft specs against objective thresholds:
  1. Visual-craft schema completeness (lighting, opacity, shadows, gradients,
     proportions, data_aesthetics, colorblind_and_grayscale, restraint).
  2. WCAG 2.1 contrast ratios (primary text >= 7.0:1, secondary text >= 4.5:1,
     top-4 categorical data colors >= 3.0:1 on chart background).
  3. Grayscale perceptual lightness separation (CIELAB ΔL* >= 6.5 across top-4).
  4. Color-vision-deficiency separation (Viénot 1999 Deuteranopia >= 42,
     Protanopia >= 42, Tritanopia >= 35 across top-4).
  5. Sequential luminance monotonicity (strictly ascending or strictly descending).
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AESTHETICS = ROOT / "aesthetics"

DEUT = ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881))
PROT = ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998))
TRIT = ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900))


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.strip().lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def srgb_to_lin(c: int) -> float:
    x = c / 255.0
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def rel_lum(h: str) -> float:
    r, g, b = (srgb_to_lin(v) for v in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def lstar(h: str) -> float:
    y = rel_lum(h)
    return 116.0 * (y ** (1.0 / 3.0)) - 16.0 if y > 0.008856 else 903.3 * y


def contrast_ratio(h1: str, h2: str) -> float:
    l1, l2 = sorted([rel_lum(h1), rel_lum(h2)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def sim_cvd(h: str, mat: tuple[tuple[float, float, float], ...]) -> tuple[int, int, int]:
    r, g, b = (srgb_to_lin(v) for v in hex_to_rgb(h))
    out = []
    for row in mat:
        v = max(0.0, min(1.0, row[0] * r + row[1] * g + row[2] * b))
        s = 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1.0 / 2.4)) - 0.055
        out.append(round(s * 255))
    return out[0], out[1], out[2]


def rgb_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def check_palette_top4(label: str, pal: list[str], bg: str, thr: dict, errors: list[str]) -> str:
    top4 = pal[:4]
    c_vals = [contrast_ratio(c, bg) for c in top4]
    min_c = min(c_vals)
    if min_c < thr["wcag_contrast"]["data_mark_min"]:
        errors.append(f"[{label}] top-4 data mark contrast {min_c:.2f} < {thr['wcag_contrast']['data_mark_min']} vs {bg}")

    min_dl = min(abs(lstar(top4[i]) - lstar(top4[j])) for i in range(4) for j in range(i + 1, 4))
    min_deut = min(rgb_dist(sim_cvd(top4[i], DEUT), sim_cvd(top4[j], DEUT)) for i in range(4) for j in range(i + 1, 4))
    min_prot = min(rgb_dist(sim_cvd(top4[i], PROT), sim_cvd(top4[j], PROT)) for i in range(4) for j in range(i + 1, 4))
    min_trit = min(rgb_dist(sim_cvd(top4[i], TRIT), sim_cvd(top4[j], TRIT)) for i in range(4) for j in range(i + 1, 4))

    sep = thr["top4_categorical_separation"]
    if min_dl < sep["min_grayscale_delta_Lstar"]:
        errors.append(f"[{label}] grayscale ΔL* {min_dl:.2f} < {sep['min_grayscale_delta_Lstar']}")
    if min_deut < sep["min_deuteranopia_rgb_dist"]:
        errors.append(f"[{label}] deuteranopia dist {min_deut:.1f} < {sep['min_deuteranopia_rgb_dist']}")
    if min_prot < sep["min_protanopia_rgb_dist"]:
        errors.append(f"[{label}] protanopia dist {min_prot:.1f} < {sep['min_protanopia_rgb_dist']}")
    if min_trit < sep["min_tritanopia_rgb_dist"]:
        errors.append(f"[{label}] tritanopia dist {min_trit:.1f} < {sep['min_tritanopia_rgb_dist']}")

    return f"{label:24s} contrast≥{min_c:4.2f}  ΔL*={min_dl:4.1f}  deut={min_deut:5.1f}  prot={min_prot:5.1f}  trit={min_trit:5.1f}"


def check_monotonic(label: str, ramp: list[str], errors: list[str]) -> None:
    lums = [rel_lum(c) for c in ramp]
    inc = all(lums[i] < lums[i + 1] for i in range(len(lums) - 1))
    dec = all(lums[i] > lums[i + 1] for i in range(len(lums) - 1))
    if not (inc or dec):
        errors.append(f"[{label}] sequential ramp is NOT luminance-monotonic: {[round(x, 3) for x in lums]}")


def main() -> int:
    errors: list[str] = []

    vc_path = AESTHETICS / "visual-craft.json"
    cp_path = AESTHETICS / "chart-proportions.json"
    vc = json.loads(vc_path.read_text(encoding="utf-8"))
    cp = json.loads(cp_path.read_text(encoding="utf-8"))

    # 1. Completeness schema check
    required_vc = [
        "lighting",
        "opacity",
        "shadows",
        "gradients",
        "proportions",
        "data_aesthetics",
        "colorblind_and_grayscale",
        "restraint",
    ]
    for key in required_vc:
        if key not in vc:
            errors.append(f"[visual-craft.json] missing required section: {key}")

    for key in ["plot_aspect_ratios", "chromatic_restraint_90_8_2", "kinetic_pure_light_flows"]:
        if key not in cp:
            errors.append(f"[chart-proportions.json] missing required section: {key}")

    thr = vc["colorblind_and_grayscale"]

    # Check monochrome_ice_ramp monotonicity
    check_monotonic(
        "chart-proportions:ice",
        cp["chromatic_restraint_90_8_2"]["tokens"]["monochrome_ice_ramp"],
        errors,
    )

    # 2. Check all 5 themes
    summaries: list[str] = []
    theme_files = [
        "default.json",
        "themes/modern.json",
        "themes/analytics.json",
        "themes/dashboard.json",
        "themes/academic.json",
    ]
    for rel in theme_files:
        data = json.loads((AESTHETICS / rel).read_text(encoding="utf-8"))
        color = data["color"]
        bg_chart = color["background"]["chart"]
        bg_page = color["background"]["page"]
        text_primary = color["text"]["primary"]
        text_secondary = color["text"]["secondary"]

        for bg_name, bg_hex in [("chart", bg_chart), ("page", bg_page)]:
            cp1 = contrast_ratio(text_primary, bg_hex)
            cp2 = contrast_ratio(text_secondary, bg_hex)
            if cp1 < thr["wcag_contrast"]["primary_text_min"]:
                errors.append(f"[{rel}] primary text {text_primary} vs {bg_name} {bg_hex}: {cp1:.2f} < {thr['wcag_contrast']['primary_text_min']}")
            if cp2 < thr["wcag_contrast"]["secondary_text_min"]:
                errors.append(f"[{rel}] secondary text {text_secondary} vs {bg_name} {bg_hex}: {cp2:.2f} < {thr['wcag_contrast']['secondary_text_min']}")

        summaries.append(check_palette_top4(rel, color["categorical"]["palette"], bg_chart, thr, errors))
        if "publication_color" in color:
            summaries.append(
                check_palette_top4(f"{rel}:pub", color["publication_color"]["palette"], bg_chart, thr, errors)
            )

        # Sequential ramps
        seq = color.get("sequential", {})
        for seq_key, seq_obj in seq.items():
            if isinstance(seq_obj, dict) and "palette" in seq_obj:
                check_monotonic(f"{rel}:{seq_key}", seq_obj["palette"], errors)

    for line in summaries:
        print("  ✓", line)

    # 3. Digital Twin 3D aesthetics contract check (v2.1.0+)
    dt_path = AESTHETICS / "digital-twin.json"
    if dt_path.exists():
        dt = json.loads(dt_path.read_text(encoding="utf-8"))
        required_dt = [
            "model_capability_advisory",
            "procedural_pbr_craft",
            "analytical_clay_overlay_rules",
            "lighting_and_pbr_presets",
            "telemetry_status_encoding",
            "volumetric_color_ramps",
            "spatial_scales",
            "camera_and_hud_budgets",
        ]
        for key in required_dt:
            if key not in dt:
                errors.append(f"[digital-twin.json] missing required section: {key}")

        presets = dt.get("lighting_and_pbr_presets", {})
        if len(presets) < 4:
            errors.append(f"[digital-twin.json] expected >= 4 lighting_and_pbr_presets, found {len(presets)}")
        for pname, p in presets.items():
            for mname, m in p.get("materials", {}).items():
                r = m.get("roughness", -1)
                mt = m.get("metalness", -1)
                if not (0.0 <= r <= 1.0):
                    errors.append(f"[digital-twin.json:{pname}.{mname}] roughness {r} outside [0, 1]")
                if not (0.0 <= mt <= 1.0):
                    errors.append(f"[digital-twin.json:{pname}.{mname}] metalness {mt} outside [0, 1]")
            if p.get("bloom_strength_max", 1.0) > 0.40:
                errors.append(f"[digital-twin.json:{pname}] bloom_strength_max exceeds 0.40 restraint cap")

        ramps = dt.get("volumetric_color_ramps", {})
        for rname, robj in ramps.items():
            if isinstance(robj, dict) and "palette" in robj:
                check_monotonic(f"digital-twin:{rname}", robj["palette"], errors)

        enc = dt.get("telemetry_status_encoding", {})
        for mode_key, bg_key in [("states_light", "light_surface_bg"), ("states_dark", "dark_surface_bg")]:
            bg = enc.get(bg_key, "#FFFFFF")
            for st_name, st_obj in enc.get(mode_key, {}).items():
                c_val = contrast_ratio(st_obj["hex"], bg)
                if c_val < thr["wcag_contrast"]["data_mark_min"]:
                    errors.append(f"[digital-twin.json:{mode_key}.{st_name}] contrast {c_val:.2f} < {thr['wcag_contrast']['data_mark_min']} vs {bg}")

        budgets = dt.get("camera_and_hud_budgets", {})
        pmin, pmax = budgets.get("polar_angle_rad", [0, 2])
        if not (0.02 <= pmin < pmax < math.pi / 2):
            errors.append(f"[digital-twin.json] polar_angle_rad [{pmin}, {pmax}] must prevent underground clipping (< pi/2)")
        if budgets.get("unobstructed_viewport_min", 0) < 0.55:
            errors.append("[digital-twin.json] unobstructed_viewport_min must be >= 0.55")
        print(f"  ✓ digital-twin.json        presets={len(presets)}  ramps=3 monotonic  polar=[{pmin},{pmax}]  viewport≥{budgets.get('unobstructed_viewport_min')}")

    if errors:
        print("\nAESTHETICS MATH CHECK FAILED:", file=sys.stderr)
        for err in errors:
            print("  ✗", err, file=sys.stderr)
        return 1

    print("\nAll 8 aesthetic dimensions, 6 core palettes, digital-twin 3D PBR/ramps, WCAG contrasts, grayscale ΔL*, Viénot CVD separation, and sequential ramps verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
