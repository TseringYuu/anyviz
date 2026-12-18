#!/usr/bin/env python3
"""Offline unit tests for scripts/twin_gate.py and Digital Twin repo assets."""
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ROOT = REPO_ROOT / "skills" / "anyviz"
sys.path.insert(0, str(ROOT / "scripts"))

from twin_gate import compute_pixel_diff_pct, evaluate_twin_metrics


def passing_metrics():
    return {
        "runtime": {"pageErrors": [], "consoleErrors": [], "failedRequests": []},
        "sceneRender": {
            "hasCanvas": True,
            "canvasViewportRatio": 0.94,
            "rgbStd": 38.4,
            "colorBuckets": 64,
            "meanLuminance": 0.42,
            "luminanceDynamicRange": 0.48,
            "emptyVoidPct": 10.5,
            "topBandEmptyPct": 12.0,
            "craftStats": {
                "texturedMaterials": 6,
                "contactAoDecals": 12,
                "diegeticDataChannels": 4,
                "hasSkyDomeOrContext": True,
                "clayThermalContext": True,
            },
            "drawCalls": 74,
            "triangles": 124000,
        },
        "geometryCollisions": {
            "checkedCount": 18,
            "collisionCount": 0,
            "pairs": [],
            "floatingCount": 0,
            "floatingItems": [],
            "outOfGroundCount": 0,
            "outOfGroundItems": [],
        },
        "hudOcclusion": {
            "horizontalOverflowPx": 0,
            "unobstructedViewportRatio": 0.76,
            "centerHeroOcclusionRatio": 0.0,
            "overviewCalloutCount": 5,
        },
        "cameraControls": {
            "orbitDiffPct": 24.5,
            "zoomDiffPct": 9.8,
            "cameraYAfterOrbit": 28.4,
        },
        "viewModes": {
            "availableModes": ["standard", "xray", "thermal", "flow"],
            "availableCount": 4,
            "altModeTested": "thermal",
            "altModeDiffPct": 19.2,
            "altModeHighSaturationPct": 14.5,
        },
        "telemetrySync": {
            "hasTwinBridge": True,
            "assetCount": 14,
            "testedAssetId": "GATE-B04",
            "selectionSynced": True,
            "badTokensFound": [],
        },
        "simulationHonesty": {
            "availableScenarios": ["runway_closure"],
            "scenarioTested": "runway_closure",
            "bannerVisible": True,
            "scenarioDiffPct": 6.4,
            "metricsChanged": True,
        },
        "reducedMotion": {"pageErrors": []},
    }


class TwinGateUnitTests(unittest.TestCase):
    def test_valid_twin_passes_cleanly(self):
        v = evaluate_twin_metrics(passing_metrics())
        self.assertTrue(v["passed"])
        self.assertEqual(v["failureCount"], 0)
        self.assertEqual(v["warningCount"], 0)

    def test_catches_blank_canvas_and_buried_hud(self):
        m = passing_metrics()
        m["sceneRender"]["rgbStd"] = 1.2
        m["sceneRender"]["colorBuckets"] = 2
        m["hudOcclusion"]["unobstructedViewportRatio"] = 0.41
        m["hudOcclusion"]["centerHeroOcclusionRatio"] = 0.28
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("sceneRender.nonBlank", joined)
        self.assertIn("unobstructedViewportRatio", joined)
        self.assertIn("centerHeroOcclusionRatio", joined)

    def test_catches_dead_camera_and_underground_clipping(self):
        m = passing_metrics()
        m["cameraControls"]["orbitDiffPct"] = 0.0
        m["cameraControls"]["zoomDiffPct"] = 0.1
        m["cameraControls"]["cameraYAfterOrbit"] = -2.5
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("orbitDiffPct", joined)
        self.assertIn("zoomDiffPct", joined)
        self.assertIn("cameraYAfterOrbit", joined)

    def test_catches_missing_simulation_honesty_banner_and_bad_tokens(self):
        m = passing_metrics()
        m["simulationHonesty"]["bannerVisible"] = False
        m["telemetrySync"]["badTokensFound"] = ["NaN"]
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("bannerVisible", joined)
        self.assertIn("badTokensFound", joined)

    def test_catches_no_op_view_mode(self):
        m = passing_metrics()
        m["viewModes"]["altModeDiffPct"] = 0.2
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        self.assertIn("altModeDiffPct", "\n".join(v["failures"]))

    def test_catches_flat_untextured_scene_and_garish_thermal_paint(self):
        m = passing_metrics()
        m["sceneRender"]["luminanceDynamicRange"] = 0.14
        m["sceneRender"]["emptyVoidPct"] = 34.0
        m["sceneRender"]["craftStats"]["texturedMaterials"] = 1
        m["sceneRender"]["craftStats"]["contactAoDecals"] = 0
        m["viewModes"]["altModeHighSaturationPct"] = 52.0
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("luminanceDynamicRange", joined)
        self.assertIn("emptyVoidPct", joined)
        self.assertIn("texturedMaterials", joined)
        self.assertIn("contactAoDecals", joined)
        self.assertIn("thermalRestraint", joined)

    def test_catches_3d_interpenetration_and_missing_diegetic_data(self):
        m = passing_metrics()
        m["sceneRender"]["craftStats"]["diegeticDataChannels"] = 1
        m["geometryCollisions"] = {
            "checkedCount": 14,
            "collisionCount": 2,
            "pairs": [{"a": "JETBRIDGE-B01", "b": "AIRCRAFT-B01", "overlap": [1.4, 0.8, 0.9]}],
            "floatingCount": 1,
            "floatingItems": [{"id": "VIADUCT-NORTH", "minY": 6.2}],
            "outOfGroundCount": 1,
            "outOfGroundItems": [{"id": "HANGAR-BG"}],
        }
        m["sceneRender"]["topBandEmptyPct"] = 34.0
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("diegeticDataChannels", joined)
        self.assertIn("collisionCount", joined)
        self.assertIn("floatingCount", joined)
        self.assertIn("outOfGroundCount", joined)
        self.assertIn("topBandEmptyPct", joined)

    def test_catches_duplicate_diegetic_metric_bindings(self):
        m = passing_metrics()
        m["sceneRender"]["craftStats"]["diegeticBindings"] = [
            {"assetId": "DOCK-01", "metricKey": "loadProgressPct", "anchorSurface": "floor_bay"},
            {"assetId": "DOCK-01", "metricKey": "loadProgressPct", "anchorSurface": "trailer_roof"},
        ]
        m["sceneRender"]["craftStats"]["duplicateDiegeticBindings"] = 1
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        self.assertIn("duplicateDiegeticBindings", "\n".join(v["failures"]))

    def test_catches_washed_out_ibl_and_flat_key_fill_ratio(self):
        m = passing_metrics()
        m["sceneRender"]["craftStats"]["environmentIntensity"] = 0.78
        m["sceneRender"]["craftStats"]["keyToFillRatio"] = 1.15
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        joined = "\n".join(v["failures"])
        self.assertIn("environmentIntensity", joined)
        self.assertIn("keyToFillRatio", joined)

    def test_catches_disconnected_physical_flow_topology(self):
        m = passing_metrics()
        m["topologyContinuity"] = {
            "checkedCount": 7,
            "disconnectedCount": 1,
            "disconnected": [{"name": "INB-LINE->SRT-MAIN", "gapM": 1.35, "maxGapM": 0.15, "ok": False}],
        }
        v = evaluate_twin_metrics(m)
        self.assertFalse(v["passed"])
        self.assertIn("topologyContinuity.disconnectedCount", "\n".join(v["failures"]))

    def test_pixel_diff_math(self):
        a = [(10, 10, 10)] * 100
        b = [(10, 10, 10)] * 80 + [(200, 10, 10)] * 20
        self.assertEqual(compute_pixel_diff_pct(a, b), 20.0)
        self.assertEqual(compute_pixel_diff_pct(a, a), 0.0)

    def test_digital_twin_repo_assets_and_adapters_complete(self):
        spec = json.loads((ROOT / "aesthetics/digital-twin.json").read_text(encoding="utf-8"))
        self.assertTrue(spec["model_capability_advisory"]["requires_strong_3d_model"])
        for rel in [
            "guides/digital-twin.md",
            "templates/twin/equipment-assembly.md",
            "templates/twin/facility-interior.md",
            "templates/twin/campus-industrial.md",
            "templates/twin/city-corridor.md",
            "adapters/twin/three-r3f.md",
            "adapters/twin/cesium.md",
            "adapters/twin/babylon.md",
            "adapters/twin/unreal.md",
            "adapters/twin/unity.md",
            "adapters/twin/blender.md",
        ]:
            self.assertTrue((ROOT / rel).exists(), f"Missing digital twin asset: {rel}")


if __name__ == "__main__":
    unittest.main()
