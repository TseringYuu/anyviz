#!/usr/bin/env python3
"""Automated headless-Chrome WebGL delivery gate for anyviz 3D Digital Twins.

Verifies visual, spatial, interaction, telemetry, and honesty discipline before handoff:
  1. runtime: zero page errors, console errors, and failed/4xx/5xx asset requests
  2. sceneRender: WebGL/3D canvas coverage >= 65%, non-blank shaded scene variance, draw/triangle budgets
  3. hudOcclusion: unobstructed 3D viewport >= 58% (target >= 65%), clean center 35% hero zone, zero overflow
  4. cameraControls: real mouse pointer drag-to-orbit & wheel zoom produce real pixel delta; camera stays above ground
  5. viewModes: >= 2 engineering view modes beyond standard (xray/cutaway/thermal/flow) with verified visual delta
  6. telemetrySync: window.__ANYVIZ_TWIN__ bridge, bidirectional asset selection, zero NaN/undefined in inspector HUD
  7. simulationHonesty & reducedMotion: explicit SIMULATED banner in What-If scenarios, reduced-motion clean frame

Usage:
  python3 scripts/twin_gate.py --html twin.html --out-dir qa
  python3 scripts/twin_gate.py --url http://127.0.0.1:8765/ --out-dir qa
"""
from __future__ import annotations

import argparse
import functools
import http.server
import io
import json
import math
import os
import socketserver
import sys
import threading
import time
from pathlib import Path
from typing import Any

MAC_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def default_chrome_path() -> str | None:
    if os.path.exists(MAC_CHROME):
        return MAC_CHROME
    return None


def analyze_png_bytes(png_bytes: bytes, crop_norm: tuple[float, float, float, float] | None = None) -> dict[str, Any]:
    """Compute RGB standard deviation, quantized color richness, and downsampled RGB buffer."""
    from PIL import Image

    img = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    w, h = img.size
    if crop_norm is not None:
        x0, y0, x1, y1 = crop_norm
        box = (
            max(0, min(w - 1, int(round(x0 * w)))),
            max(0, min(h - 1, int(round(y0 * h)))),
            max(1, min(w, int(round(x1 * w)))),
            max(1, min(h, int(round(y1 * h)))),
        )
        if box[2] > box[0] + 4 and box[3] > box[1] + 4:
            img = img.crop(box)

    small = img.resize((160, 100), Image.Resampling.BILINEAR)
    pixels = list(small.get_flattened_data()) if hasattr(small, "get_flattened_data") else list(small.getdata())
    n = max(1, len(pixels))
    mean_r = sum(p[0] for p in pixels) / n
    mean_g = sum(p[1] for p in pixels) / n
    mean_b = sum(p[2] for p in pixels) / n
    var = sum(
        ((p[0] - mean_r) ** 2 + (p[1] - mean_g) ** 2 + (p[2] - mean_b) ** 2) / 3.0
        for p in pixels
    ) / n
    rgb_std = math.sqrt(var)
    buckets = {(p[0] // 24, p[1] // 24, p[2] // 24) for p in pixels}
    lums = sorted((0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]) / 255.0 for p in pixels)
    mean_lum = sum(lums) / n
    p05 = lums[min(n - 1, int(0.05 * n))]
    p95 = lums[min(n - 1, int(0.95 * n))]
    lum_dynamic_range = max(0.0, p95 - p05)

    # Vivid chroma ratio (ACES-Filmic-calibrated; catches garish full-screen thermal washes)
    high_sat = 0
    for r, g, b in pixels:
        mx = max(r, g, b) / 255.0
        mn = min(r, g, b) / 255.0
        l_val = 0.5 * (mx + mn)
        if (mx - mn) > 0.20 and 0.16 < l_val < 0.90:
            high_sat += 1
    high_sat_pct = round(100.0 * high_sat / n, 2)

    # Empty-void block ratio + top-band smooth-sky Laplacian detector
    void_img = img.resize((180, 112), Image.Resampling.BILINEAR)
    vpx = list(void_img.get_flattened_data()) if hasattr(void_img, "get_flattened_data") else list(void_img.getdata())
    vw_g, vh_g = 180, 112
    grad_grid = [[0.0] * vw_g for _ in range(vh_g)]
    lap_grid = [[0.0] * vw_g for _ in range(vh_g)]
    for y in range(vh_g):
        row_off = y * vw_g
        for x in range(vw_g):
            r0, g0, b0 = vpx[row_off + x]
            gmag = 0.0
            if x + 1 < vw_g:
                r1, g1, b1 = vpx[row_off + x + 1]
                gmag += (abs(r1 - r0) + abs(g1 - g0) + abs(b1 - b0)) / 3.0
            if y + 1 < vh_g:
                r2, g2, b2 = vpx[row_off + vw_g + x]
                gmag += (abs(r2 - r0) + abs(g2 - g0) + abs(b2 - b0)) / 3.0
            grad_grid[y][x] = gmag
            if 0 < x < vw_g - 1 and 0 < y < vh_g - 1:
                rl, gl, bl = vpx[row_off + x - 1]
                rr, gr, br = vpx[row_off + x + 1]
                ru, gu, bu = vpx[row_off - vw_g + x]
                rd, gd, bd = vpx[row_off + vw_g + x]
                lap_grid[y][x] = (
                    abs(4 * r0 - rl - rr - ru - rd)
                    + abs(4 * g0 - gl - gr - gu - gd)
                    + abs(4 * b0 - bl - br - bu - bd)
                ) / 3.0
    bh, bw = 8, 9
    empty_blocks = 0
    total_blocks = 0
    top_empty_blocks = 0
    top_total_blocks = 0
    row_idx = 0
    for by in range(9, vh_g - 9 - bh + 1, bh):
        for bx in range(0, vw_g - bw + 1, bw):
            s_val = 0.0
            m_val = 0.0
            l_sum = 0.0
            l_max = 0.0
            cnt = 0
            for dy in range(bh):
                row_g = grad_grid[by + dy]
                row_l = lap_grid[by + dy]
                for dx in range(bw):
                    gv = row_g[bx + dx]
                    lv = row_l[bx + dx]
                    s_val += gv
                    l_sum += lv
                    if gv > m_val:
                        m_val = gv
                    if lv > l_max:
                        l_max = lv
                    cnt += 1
            total_blocks += 1
            if (s_val / cnt) < 1.8 and m_val < 8.0:
                empty_blocks += 1
            if row_idx < 2:
                top_total_blocks += 1
                if (l_sum / cnt) < 1.8 and l_max < 10.0:
                    top_empty_blocks += 1
        row_idx += 1
    empty_void_pct = round(100.0 * empty_blocks / max(1, total_blocks), 1)
    top_band_empty_pct = round(100.0 * top_empty_blocks / max(1, top_total_blocks), 1)

    return {
        "width": w,
        "height": h,
        "rgbStd": round(rgb_std, 2),
        "colorBuckets": len(buckets),
        "meanLuminance": round(mean_lum, 3),
        "luminanceDynamicRange": round(lum_dynamic_range, 3),
        "highSaturationPct": high_sat_pct,
        "emptyVoidPct": empty_void_pct,
        "topBandEmptyPct": top_band_empty_pct,
        "samplePixels": pixels,
    }


def compute_pixel_diff_pct(pixels_a: list[tuple[int, int, int]], pixels_b: list[tuple[int, int, int]], threshold: int = 12) -> float:
    """Return percentage (0..100) of sampled pixels whose RGB channel diff exceeds threshold."""
    if not pixels_a or len(pixels_a) != len(pixels_b):
        return 0.0
    changed = 0
    for a, b in zip(pixels_a, pixels_b):
        if max(abs(a[0] - b[0]), abs(a[1] - b[1]), abs(a[2] - b[2])) > threshold:
            changed += 1
    return round(100.0 * changed / len(pixels_a), 2)


def evaluate_twin_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
    """Pure-Python deterministic verdict evaluator (tested offline by test_twin_gate.py)."""
    failures: list[str] = []
    warnings: list[str] = []

    rt = metrics.get("runtime", {})
    if rt.get("pageErrors"):
        failures.append(f"runtime.pageErrors: {len(rt['pageErrors'])} uncaught page error(s)")
    if rt.get("consoleErrors"):
        failures.append(f"runtime.consoleErrors: {len(rt['consoleErrors'])} console error(s)")
    if rt.get("failedRequests"):
        failures.append(f"runtime.failedRequests: {len(rt['failedRequests'])} failed/4xx/5xx request(s)")

    sr = metrics.get("sceneRender", {})
    if not sr.get("hasCanvas"):
        failures.append("sceneRender.hasCanvas: no visible <canvas> found")
    elif sr.get("canvasViewportRatio", 0.0) < 0.65:
        failures.append(f"sceneRender.canvasViewportRatio: {sr.get('canvasViewportRatio')} < 0.65")
    if sr.get("rgbStd", 0.0) < 8.5 or sr.get("colorBuckets", 0) < 10:
        failures.append(
            f"sceneRender.nonBlank: scene looks blank or unshaded (rgbStd={sr.get('rgbStd')}, colorBuckets={sr.get('colorBuckets')})"
        )
    dyn = sr.get("luminanceDynamicRange")
    if isinstance(dyn, (int, float)) and dyn < 0.22:
        failures.append(
            f"sceneRender.luminanceDynamicRange: {dyn:.3f} < 0.22 (flat washed-out lighting; use sculpted directional light + shadow contrast)"
        )
    evp = sr.get("emptyVoidPct")
    if isinstance(evp, (int, float)) and evp > 22.0:
        failures.append(
            f"sceneRender.emptyVoidPct: {evp:.1f}% > 22.0% (pulled-back framing leaves large featureless empty void; use closer full-bleed 3/4 framing & tighter spatial density)"
        )
    tbep = sr.get("topBandEmptyPct")
    if isinstance(tbep, (int, float)) and tbep > 24.0:
        failures.append(
            f"sceneRender.topBandEmptyPct: {tbep:.1f}% > 24.0% (large blank sky/horizon void across top band; use steeper 30-38deg 3/4 pitch & continuous extended ground)"
        )
    craft = sr.get("craftStats")
    if isinstance(craft, dict):
        if craft.get("texturedMaterials", 0) < 3:
            failures.append(
                f"sceneRender.craftStats.texturedMaterials: {craft.get('texturedMaterials', 0)} < 3 (avoid flat untextured plastic surfaces)"
            )
        if craft.get("contactAoDecals", 0) < 4:
            failures.append(
                f"sceneRender.craftStats.contactAoDecals: {craft.get('contactAoDecals', 0)} < 4 (add ground Contact AO decals under assets)"
            )
        if craft.get("hasSkyDomeOrContext") is False:
            failures.append("sceneRender.craftStats.hasSkyDomeOrContext: missing sky dome or extended horizon/apron context")
        if craft.get("clayThermalContext") is False:
            failures.append("sceneRender.craftStats.clayThermalContext: thermal mode must keep static buildings matte architectural clay")
        if "diegeticDataChannels" in craft and craft.get("diegeticDataChannels", 0) < 3:
            failures.append(
                f"sceneRender.craftStats.diegeticDataChannels: {craft.get('diegeticDataChannels', 0)} < 3 (fuse >=3 quantitative data channels softly into 3D space)"
            )
        dup_reported = craft.get("duplicateDiegeticBindings", 0)
        dup_keys: list[str] = []
        bindings = craft.get("diegeticBindings")
        if isinstance(bindings, list):
            seen_keys: set[tuple[str, str]] = set()
            for item in bindings:
                if not isinstance(item, dict):
                    continue
                aid = str(item.get("assetId") or "").strip()
                mkey = str(item.get("metricKey") or "").strip()
                if not aid or not mkey:
                    continue
                pair = (aid, mkey)
                if pair in seen_keys:
                    dup_keys.append(f"{aid}:{mkey}")
                else:
                    seen_keys.add(pair)
        if (isinstance(dup_reported, (int, float)) and dup_reported > 0) or dup_keys:
            failures.append(
                f"sceneRender.craftStats.duplicateDiegeticBindings: redundant multi-surface rendering detected (reported={dup_reported}, duplicates={dup_keys[:6]}); bind each (assetId, metricKey) to at most ONE optimal 3D anchor surface"
            )
        env_int = craft.get("environmentIntensity")
        if isinstance(env_int, (int, float)) and env_int > 0.45:
            failures.append(
                f"sceneRender.craftStats.environmentIntensity: {env_int:.2f} > 0.45 (over-bright RoomEnvironment IBL washes out cast shadows; keep <= 0.35)"
            )
        ktf = craft.get("keyToFillRatio")
        if (isinstance(ktf, (int, float)) and ktf < 2.2):
            failures.append(
                f"sceneRender.craftStats.keyToFillRatio: {ktf:.2f} < 2.20 (shadowless ambient fill overwhelms directional key light; maintain >= 2.4 sculpted lighting ratio)"
            )
    topo = metrics.get("topologyContinuity")
    if isinstance(topo, dict):
        if topo.get("disconnectedCount", 0) > 0:
            sample_t = topo.get("disconnected", [])[:4]
            failures.append(
                f"topologyContinuity.disconnectedCount: {topo.get('disconnectedCount')} broken physical flow junction(s) detected (gap > maxGapM): {sample_t}"
            )
    coll = metrics.get("geometryCollisions")
    if isinstance(coll, dict):
        if coll.get("checkedCount", 0) < 4:
            failures.append(
                f"geometryCollisions.checkedCount: {coll.get('checkedCount', 0)} < 4 (register physical entities for Box3 zero-clipping verification)"
            )
        if coll.get("collisionCount", 0) > 0:
            sample = coll.get("pairs", [])[:4]
            failures.append(
                f"geometryCollisions.collisionCount: {coll.get('collisionCount')} interpenetrating 3D pair(s) detected: {sample}"
            )
        if coll.get("floatingCount", 0) > 0:
            sample_f = coll.get("floatingItems", [])[:4]
            failures.append(
                f"geometryCollisions.floatingCount: {coll.get('floatingCount')} floating ungrounded object(s) (min.y > 0.12m): {sample_f}"
            )
        if coll.get("outOfGroundCount", 0) > 0:
            sample_o = coll.get("outOfGroundItems", [])[:4]
            failures.append(
                f"geometryCollisions.outOfGroundCount: {coll.get('outOfGroundCount')} object(s) overhanging cut-off ground edge: {sample_o}"
            )
    draw_calls = sr.get("drawCalls")
    if isinstance(draw_calls, (int, float)):
        if draw_calls > 240:
            failures.append(f"sceneRender.drawCalls: {draw_calls} > 240 hard ceiling")
        elif draw_calls > 150:
            warnings.append(f"sceneRender.drawCalls: {draw_calls} > 150 recommended budget")
    triangles = sr.get("triangles")
    if isinstance(triangles, (int, float)) and triangles > 600000:
        warnings.append(f"sceneRender.triangles: {triangles} > 600k recommended web budget")

    hud = metrics.get("hudOcclusion", {})
    if hud.get("horizontalOverflowPx", 0) > 2:
        failures.append(f"hudOcclusion.horizontalOverflowPx: {hud.get('horizontalOverflowPx')}px > 2px")
    if hud.get("unobstructedViewportRatio", 1.0) < 0.58:
        failures.append(
            f"hudOcclusion.unobstructedViewportRatio: {hud.get('unobstructedViewportRatio')} < 0.58 (HUD buries 3D twin)"
        )
    elif hud.get("unobstructedViewportRatio", 1.0) < 0.65:
        warnings.append(
            f"hudOcclusion.unobstructedViewportRatio: {hud.get('unobstructedViewportRatio')} < 0.65 target"
        )
    if hud.get("centerHeroOcclusionRatio", 0.0) > 0.10:
        failures.append(
            f"hudOcclusion.centerHeroOcclusionRatio: {hud.get('centerHeroOcclusionRatio')} > 0.10 (HUD blocks center 35% hero)"
        )
    if hud.get("overviewCalloutCount", 0) > 9:
        failures.append(f"hudOcclusion.overviewCalloutCount: {hud.get('overviewCalloutCount')} > 9")
    elif hud.get("overviewCalloutCount", 0) > 7:
        warnings.append(f"hudOcclusion.overviewCalloutCount: {hud.get('overviewCalloutCount')} > 7 target")

    cam = metrics.get("cameraControls", {})
    if cam.get("orbitDiffPct", 0.0) < 1.2:
        failures.append(f"cameraControls.orbitDiffPct: {cam.get('orbitDiffPct')}% < 1.2% (drag-to-orbit did not move 3D view)")
    if cam.get("zoomDiffPct", 0.0) < 0.5:
        failures.append(f"cameraControls.zoomDiffPct: {cam.get('zoomDiffPct')}% < 0.5% (wheel zoom did not respond)")
    cam_y = cam.get("cameraYAfterOrbit")
    if isinstance(cam_y, (int, float)) and cam_y <= 0.0:
        failures.append(f"cameraControls.cameraYAfterOrbit: {cam_y} <= 0 (camera clipped underground)")

    vm = metrics.get("viewModes", {})
    if vm.get("availableCount", 0) < 3:
        warnings.append(f"viewModes.availableCount: {vm.get('availableCount')} < 3 (recommend standard + >=2 engineering views)")
    if vm.get("altModeTested") and vm.get("altModeDiffPct", 0.0) < 1.2:
        failures.append(f"viewModes.altModeDiffPct: {vm.get('altModeDiffPct')}% < 1.2% (view mode toggle had no visible 3D effect)")
    if vm.get("altModeTested") == "thermal":
        hsat = vm.get("altModeHighSaturationPct")
        if isinstance(hsat, (int, float)):
            if hsat > 38.0:
                failures.append(
                    f"viewModes.thermalRestraint: {hsat}% > 38.0% high-saturation viewport paint (keep static buildings matte clay; project smooth Gaussian heatmaps on operational zones)"
                )
            elif hsat < 1.5:
                warnings.append(
                    f"viewModes.thermalRestraint: {hsat}% < 1.5% thermal signal visible in thermal mode"
                )

    ts = metrics.get("telemetrySync", {})
    if not ts.get("hasTwinBridge"):
        failures.append("telemetrySync.hasTwinBridge: window.__ANYVIZ_TWIN__ contract bridge missing")
    elif ts.get("assetCount", 0) < 1:
        failures.append("telemetrySync.assetCount: 0 assets exposed in twin bridge")
    if ts.get("selectionSynced") is False:
        failures.append("telemetrySync.selectionSynced: selecting asset did not update selectedAssetId/inspector HUD")
    if ts.get("badTokensFound"):
        failures.append(f"telemetrySync.badTokensFound: raw {ts['badTokensFound']} rendered in HUD")

    sim = metrics.get("simulationHonesty", {})
    if sim.get("scenarioTested") and not sim.get("bannerVisible"):
        failures.append("simulationHonesty.bannerVisible: entered simulated scenario without visible SIMULATED honesty banner")
    if sim.get("scenarioTested") and sim.get("scenarioDiffPct", 0.0) < 0.4 and not sim.get("metricsChanged"):
        warnings.append("simulationHonesty: simulated scenario produced minimal visual or metric delta")

    rm = metrics.get("reducedMotion", {})
    if rm.get("pageErrors"):
        failures.append(f"reducedMotion.pageErrors: {len(rm['pageErrors'])} error(s) under prefers-reduced-motion")

    return {
        "passed": len(failures) == 0,
        "failureCount": len(failures),
        "warningCount": len(warnings),
        "failures": failures,
        "warnings": warnings,
    }


DOM_PROBE_JS = r"""() => {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const overflowX = Math.max(0, document.documentElement.scrollWidth - vw);

  // Locate primary 3D canvas
  let bestCanvas = null;
  let bestArea = 0;
  for (const c of document.querySelectorAll('canvas')) {
    const r = c.getBoundingClientRect();
    const area = Math.max(0, r.width) * Math.max(0, r.height);
    if (area > bestArea) {
      bestArea = area;
      bestCanvas = { rect: r, el: c };
    }
  }
  const hasCanvas = !!bestCanvas && bestArea > 10000;
  const canvasViewportRatio = hasCanvas ? Number((bestArea / Math.max(1, vw * vh)).toFixed(3)) : 0;
  const canvasBoxNorm = hasCanvas
    ? [
        bestCanvas.rect.left / vw,
        bestCanvas.rect.top / vh,
        bestCanvas.rect.right / vw,
        bestCanvas.rect.bottom / vh,
      ]
    : [0, 0, 1, 1];

  function parseAlpha(bg) {
    if (!bg || bg === 'transparent' || bg === 'rgba(0, 0, 0, 0)') return 0;
    const m = bg.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
    if (!m) return 0;
    return m[4] === undefined ? 1 : parseFloat(m[4]);
  }

  // Collect visible HUD panel rects overlapping canvas (excluding full-viewport transparent wrappers)
  const hudRects = [];
  for (const el of document.querySelectorAll('header, aside, nav, section, div, footer')) {
    if (el.tagName === 'CANVAS' || el.contains(bestCanvas?.el)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.05) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 24 || r.height < 18) continue;
    if (r.width > vw * 0.96 && r.height > vh * 0.92) continue;
    const alpha = parseAlpha(cs.backgroundColor);
    const hasBlur = cs.backdropFilter && cs.backdropFilter !== 'none';
    const hasBorder = parseFloat(cs.borderTopWidth) > 0 || parseFloat(cs.borderLeftWidth) > 0;
    if (alpha >= 0.32 || (hasBlur && alpha >= 0.15) || (alpha >= 0.20 && hasBorder)) {
      hudRects.push({ left: r.left, top: r.top, right: r.right, bottom: r.bottom });
    }
  }

  // Grid-sample HUD union coverage over canvas & center 35% hero zone
  const gx = 120, gy = 75;
  let canvasCells = 0, coveredCells = 0, heroCells = 0, heroCovered = 0;
  const cr = hasCanvas ? bestCanvas.rect : { left: 0, top: 0, right: vw, bottom: vh };
  const hL = cr.left + (cr.right - cr.left) * 0.325;
  const hR = cr.left + (cr.right - cr.left) * 0.675;
  const hT = cr.top + (cr.bottom - cr.top) * 0.325;
  const hB = cr.top + (cr.bottom - cr.top) * 0.675;

  let freePoint = { x: Math.round((cr.left + cr.right) / 2), y: Math.round((cr.top + cr.bottom) / 2) };
  let bestDist = Infinity;
  const cxMid = (cr.left + cr.right) / 2;
  const cyMid = (cr.top + cr.bottom) / 2;

  for (let iy = 0; iy < gy; iy++) {
    const py = cr.top + ((iy + 0.5) / gy) * (cr.bottom - cr.top);
    for (let ix = 0; ix < gx; ix++) {
      const px = cr.left + ((ix + 0.5) / gx) * (cr.right - cr.left);
      canvasCells++;
      let hit = false;
      for (const hr of hudRects) {
        if (px >= hr.left && px <= hr.right && py >= hr.top && py <= hr.bottom) {
          hit = true;
          break;
        }
      }
      if (hit) coveredCells++;
      else {
        const d = Math.hypot(px - cxMid, py - cyMid);
        if (d < bestDist) {
          bestDist = d;
          freePoint = { x: Math.round(px), y: Math.round(py) };
        }
      }
      if (px >= hL && px <= hR && py >= hT && py <= hB) {
        heroCells++;
        if (hit) heroCovered++;
      }
    }
  }

  const unobstructedViewportRatio = canvasCells > 0 ? Number((1 - coveredCells / canvasCells).toFixed(3)) : 0;
  const centerHeroOcclusionRatio = heroCells > 0 ? Number((heroCovered / heroCells).toFixed(3)) : 0;

  // Count visible 3D spatial callouts
  let overviewCalloutCount = 0;
  for (const el of document.querySelectorAll('[data-twin-callout], .twin-callout, .callout-pin, .spatial-label')) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.1 && r.width > 4 && r.height > 4) {
      overviewCalloutCount++;
    }
  }

  // Inspect window.__ANYVIZ_TWIN__ bridge
  const bridge = window.__ANYVIZ_TWIN__;
  let bridgeState = null;
  let collisionReport = null;
  let topologyReport = null;
  if (bridge && typeof bridge.getState === 'function') {
    try { bridgeState = bridge.getState(); } catch (_) { bridgeState = null; }
  }
  if (bridge && typeof bridge.checkCollisions === 'function') {
    try { collisionReport = bridge.checkCollisions(); } catch (_) { collisionReport = null; }
  }
  if (bridge && typeof bridge.checkTopology === 'function') {
    try { topologyReport = bridge.checkTopology(); } catch (_) { topologyReport = null; }
  }

  // Collect available view modes and scenarios from DOM controls or bridge
  const domModes = [...document.querySelectorAll('[data-view-mode]')].map(el => el.getAttribute('data-view-mode')).filter(Boolean);
  const domScenarios = [...document.querySelectorAll('[data-scenario]')].map(el => el.getAttribute('data-scenario')).filter(Boolean);

  // Check raw bad tokens in visible HUD text
  const bodyText = (document.body.innerText || '');
  const badTokens = [];
  for (const tok of ['NaN', 'undefined', '[object Object]']) {
    if (bodyText.includes(tok)) badTokens.push(tok);
  }

  return {
    hasCanvas,
    canvasViewportRatio,
    canvasBoxNorm,
    freePoint,
    horizontalOverflowPx: overflowX,
    unobstructedViewportRatio,
    centerHeroOcclusionRatio,
    overviewCalloutCount,
    hasTwinBridge: !!bridge,
    bridgeState,
    collisionReport,
    topologyReport,
    domModes: [...new Set(domModes)],
    domScenarios: [...new Set(domScenarios)],
    badTokens,
  };
}"""


def start_local_server(directory: Path) -> tuple[socketserver.TCPServer, str]:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(directory))

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        extensions_map = {
            **http.server.SimpleHTTPRequestHandler.extensions_map,
            ".glb": "model/gltf-binary",
            ".gltf": "model/gltf+json",
            ".bin": "application/octet-stream",
            ".mjs": "application/javascript",
        }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(directory), **kwargs)

        def do_GET(self):
            if self.path == "/favicon.ico" and not (directory / "favicon.ico").exists():
                self.send_response(204)
                self.end_headers()
                return
            super().do_GET()

        def log_message(self, format, *args):
            pass

    class ReusableTCPServer(socketserver.TCPServer):
        allow_reuse_address = True

    srv = ReusableTCPServer(("127.0.0.1", 0), QuietHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, f"http://127.0.0.1:{port}"


def run_gate(
    target_url: str | None,
    html_path: Path | None,
    out_dir: Path,
    width: int = 1440,
    height: int = 900,
    settle_ms: int = 1600,
) -> dict[str, Any]:
    from playwright.sync_api import sync_playwright

    out_dir.mkdir(parents=True, exist_ok=True)
    srv = None
    if html_path is not None:
        html_abs = html_path.resolve()
        srv, base_url = start_local_server(html_abs.parent)
        url = f"{base_url}/{html_abs.name}"
    else:
        assert target_url is not None
        url = target_url

    page_errors: list[str] = []
    console_errors: list[str] = []
    failed_requests: list[str] = []
    loaded_glb_urls: list[str] = []

    chrome_path = default_chrome_path()
    launch_args = [
        "--enable-webgl",
        "--ignore-gpu-blocklist",
        "--use-gl=angle",
        "--use-angle=swiftshader",
        "--enable-unsafe-swiftshader",
    ]

    try:
        with sync_playwright() as p:
            launch_kwargs: dict[str, Any] = {"headless": True, "args": launch_args}
            if chrome_path:
                launch_kwargs["executable_path"] = chrome_path
            browser = p.chromium.launch(**launch_kwargs)
            context = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=1)
            page = context.new_page()

            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on(
                "console",
                lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
            )
            page.on(
                "requestfailed",
                lambda req: failed_requests.append(f"FAILED {req.url}: {req.failure}"),
            )
            def _on_response(res):
                if res.status >= 400 and not res.url.endswith("favicon.ico"):
                    failed_requests.append(f"HTTP {res.status} {res.url}")
                elif res.status < 400 and (res.url.lower().endswith(".glb") or res.url.lower().endswith(".gltf")):
                    loaded_glb_urls.append(res.url)

            page.on("response", _on_response)

            page.goto(url, wait_until="networkidle", timeout=30000)
            # If the twin mounts an async GLB/glTF asset, give it time to expose ready state before first capture
            try:
                page.wait_for_function(
                    "() => !window.__ANYVIZ_TWIN_LOADING__ && (window.__ANYVIZ_TWIN__ ? window.__ANYVIZ_TWIN__.getState?.()?.meta?.loading !== true : true)",
                    timeout=8000,
                )
            except Exception:
                pass
            page.wait_for_timeout(settle_ms)

            # 1. Overview capture & DOM probe
            overview_png = page.screenshot(type="png")
            (out_dir / "overview.png").write_bytes(overview_png)
            probe = page.evaluate(DOM_PROBE_JS)
            crop = tuple(probe["canvasBoxNorm"])
            ov_img = analyze_png_bytes(overview_png, crop)

            bridge_state = probe.get("bridgeState") or {}
            render_stats = bridge_state.get("renderStats") or {}
            craft_stats = bridge_state.get("craftStats")
            collision_report = probe.get("collisionReport")
            topology_report = probe.get("topologyReport")
            assets = bridge_state.get("assets") or []

            # 2. Camera drag-to-orbit + wheel zoom verification
            fx = probe["freePoint"]["x"]
            fy = probe["freePoint"]["y"]
            before_orbit_png = page.screenshot(type="png")
            before_orbit_px = analyze_png_bytes(before_orbit_png, crop)["samplePixels"]

            page.mouse.move(fx, fy)
            page.mouse.down()
            for step in range(1, 13):
                page.mouse.move(fx + step * 14, fy - step * 4)
                page.wait_for_timeout(20)
            page.mouse.up()
            page.wait_for_timeout(450)
            after_orbit_png = page.screenshot(type="png")
            after_orbit_px = analyze_png_bytes(after_orbit_png, crop)["samplePixels"]
            orbit_diff = compute_pixel_diff_pct(before_orbit_px, after_orbit_px)

            cam_after_orbit = page.evaluate(
                "() => window.__ANYVIZ_TWIN__?.getState?.()?.camera?.pos?.[1] ?? null"
            )

            # Wheel zoom
            page.mouse.move(fx, fy)
            for _ in range(4):
                page.mouse.wheel(0, -280)
                page.wait_for_timeout(60)
            page.wait_for_timeout(450)
            after_zoom_png = page.screenshot(type="png")
            after_zoom_px = analyze_png_bytes(after_zoom_png, crop)["samplePixels"]
            zoom_diff = compute_pixel_diff_pct(after_orbit_px, after_zoom_px)

            # Reset camera via bridge if available
            page.evaluate("() => { try { window.__ANYVIZ_TWIN__?.setCamera?.('overview'); } catch(_) {} }")
            page.wait_for_timeout(850)
            reset_png = page.screenshot(type="png")
            reset_px = analyze_png_bytes(reset_png, crop)["samplePixels"]

            # 3. View modes check (prefer thermal -> xray -> cutaway -> flow)
            dom_modes = probe.get("domModes") or []
            preferred_alt = next((m for m in ["thermal", "xray", "cutaway", "flow"] if m in dom_modes), None)
            alt_diff = 0.0
            alt_high_sat = None
            if preferred_alt:
                switched = page.evaluate(
                    """(mode) => {
                      if (window.__ANYVIZ_TWIN__?.setViewMode) {
                        window.__ANYVIZ_TWIN__.setViewMode(mode);
                        return true;
                      }
                      const btn = document.querySelector(`[data-view-mode="${mode}"]`);
                      if (btn) { btn.click(); return true; }
                      return false;
                    }""",
                    preferred_alt,
                )
                if switched:
                    page.wait_for_timeout(600)
                    alt_png = page.screenshot(type="png")
                    (out_dir / "mode_alt.png").write_bytes(alt_png)
                    alt_img = analyze_png_bytes(alt_png, crop)
                    alt_px = alt_img["samplePixels"]
                    alt_high_sat = alt_img["highSaturationPct"]
                    alt_diff = compute_pixel_diff_pct(reset_px, alt_px)
                    page.evaluate("() => window.__ANYVIZ_TWIN__?.setViewMode?.('standard')")
                    page.wait_for_timeout(450)

            # 4. Bidirectional asset picking / telemetry sync
            selection_synced = None
            selected_id = None
            if probe.get("hasTwinBridge") and assets:
                target_asset = assets[0]
                selected_id = target_asset.get("id")
                page.evaluate("(id) => window.__ANYVIZ_TWIN__?.selectAsset?.(id)", selected_id)
                page.wait_for_timeout(850)
                inspect_png = page.screenshot(type="png")
                (out_dir / "inspect_asset.png").write_bytes(inspect_png)
                sync_check = page.evaluate(
                    """(id) => {
                      const st = window.__ANYVIZ_TWIN__?.getState?.();
                      const text = document.body.innerText || '';
                      return {
                        selectedMatches: st?.selectedAssetId === id,
                        visibleInHud: text.includes(id),
                        badTokens: ['NaN', 'undefined', '[object Object]'].filter(t => text.includes(t)),
                      };
                    }""",
                    selected_id,
                )
                selection_synced = bool(sync_check["selectedMatches"] and sync_check["visibleInHud"])
                bad_tokens = sorted(set((probe.get("badTokens") or []) + sync_check["badTokens"]))
            else:
                bad_tokens = probe.get("badTokens") or []

            # 5. Simulation / What-If honesty check
            dom_scenarios = [s for s in (probe.get("domScenarios") or []) if s not in ("baseline", "normal", "live", "snapshot")]
            scenario_tested = None
            banner_visible = False
            scenario_diff = 0.0
            metrics_changed = False
            if dom_scenarios:
                scenario_tested = dom_scenarios[0]
                before_sim_state = page.evaluate("() => JSON.stringify(window.__ANYVIZ_TWIN__?.getState?.()?.assets || [])")
                before_sim_px = analyze_png_bytes(page.screenshot(type="png"), crop)["samplePixels"]
                page.evaluate(
                    """(sc) => {
                      if (window.__ANYVIZ_TWIN__?.setScenario) window.__ANYVIZ_TWIN__.setScenario(sc);
                      else document.querySelector(`[data-scenario="${sc}"]`)?.click();
                    }""",
                    scenario_tested,
                )
                page.wait_for_timeout(750)
                sim_png = page.screenshot(type="png")
                (out_dir / "simulated_fault.png").write_bytes(sim_png)
                after_sim_px = analyze_png_bytes(sim_png, crop)["samplePixels"]
                scenario_diff = compute_pixel_diff_pct(before_sim_px, after_sim_px)
                after_sim_state = page.evaluate("() => JSON.stringify(window.__ANYVIZ_TWIN__?.getState?.()?.assets || [])")
                metrics_changed = after_sim_state != before_sim_state
                banner_visible = bool(
                    page.evaluate(
                        """() => {
                          const txt = (document.body.innerText || '').toUpperCase();
                          const hasWord = txt.includes('SIMULATED') || txt.includes('仿真') || txt.includes('推演');
                          const badge = document.querySelector('[data-simulation-banner], .sim-banner, .simulation-badge');
                          if (badge) {
                            const cs = getComputedStyle(badge);
                            if (cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.1) return true;
                          }
                          return hasWord;
                        }"""
                    )
                )

            # Release primary WebGL context before opening reduced-motion context (avoids SwiftShader contention)
            context.close()

            # 6. Reduced-motion frame check
            rm_errors: list[str] = []
            rm_ctx = browser.new_context(
                viewport={"width": width, "height": height},
                device_scale_factor=1,
                reduced_motion="reduce",
            )
            rm_page = rm_ctx.new_page()
            rm_page.on("pageerror", lambda err: rm_errors.append(str(err)))
            rm_page.goto(url, wait_until="networkidle", timeout=30000)
            try:
                rm_page.wait_for_function("() => !window.__ANYVIZ_TWIN_LOADING__", timeout=8000)
            except Exception:
                pass
            rm_page.wait_for_timeout(1200)
            (out_dir / "reduced_motion.png").write_bytes(rm_page.screenshot(type="png"))
            rm_ctx.close()
            browser.close()
    finally:
        if srv is not None:
            srv.shutdown()
            srv.server_close()

    metrics = {
        "runtime": {
            "pageErrors": page_errors,
            "consoleErrors": console_errors,
            "failedRequests": failed_requests,
            "loadedGlbUrls": sorted(set(loaded_glb_urls)),
        },
        "sceneRender": {
            "hasCanvas": probe["hasCanvas"],
            "canvasViewportRatio": probe["canvasViewportRatio"],
            "rgbStd": ov_img["rgbStd"],
            "colorBuckets": ov_img["colorBuckets"],
            "meanLuminance": ov_img["meanLuminance"],
            "luminanceDynamicRange": ov_img["luminanceDynamicRange"],
            "emptyVoidPct": ov_img["emptyVoidPct"],
            "topBandEmptyPct": ov_img["topBandEmptyPct"],
            "craftStats": craft_stats,
            "drawCalls": render_stats.get("drawCalls"),
            "triangles": render_stats.get("triangles"),
        },
        "geometryCollisions": collision_report,
        "topologyContinuity": topology_report,
        "hudOcclusion": {
            "horizontalOverflowPx": probe["horizontalOverflowPx"],
            "unobstructedViewportRatio": probe["unobstructedViewportRatio"],
            "centerHeroOcclusionRatio": probe["centerHeroOcclusionRatio"],
            "overviewCalloutCount": probe["overviewCalloutCount"],
        },
        "cameraControls": {
            "orbitDiffPct": orbit_diff,
            "zoomDiffPct": zoom_diff,
            "cameraYAfterOrbit": cam_after_orbit,
        },
        "viewModes": {
            "availableModes": dom_modes,
            "availableCount": len(dom_modes),
            "altModeTested": preferred_alt,
            "altModeDiffPct": alt_diff,
            "altModeHighSaturationPct": alt_high_sat,
        },
        "telemetrySync": {
            "hasTwinBridge": probe["hasTwinBridge"],
            "assetCount": len(assets),
            "testedAssetId": selected_id,
            "selectionSynced": selection_synced,
            "badTokensFound": bad_tokens,
        },
        "simulationHonesty": {
            "availableScenarios": dom_scenarios,
            "scenarioTested": scenario_tested,
            "bannerVisible": banner_visible,
            "scenarioDiffPct": scenario_diff,
            "metricsChanged": metrics_changed,
        },
        "reducedMotion": {
            "pageErrors": rm_errors,
        },
    }

    verdict = evaluate_twin_metrics(metrics)
    report = {"version": "2.1.0", "target": url, "metrics": metrics, "verdict": verdict}
    (out_dir / "twin_gate_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="anyviz Digital Twin headless 3D delivery gate")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--html", type=Path, help="Local HTML file path")
    src.add_argument("--url", type=str, help="HTTP(S) URL of the digital twin")
    parser.add_argument("--out-dir", type=Path, default=Path("twin_qa"), help="Output directory for PNGs & JSON report")
    parser.add_argument("--width", type=int, default=1440)
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--settle-ms", type=int, default=1600)
    args = parser.parse_args()

    report = run_gate(
        target_url=args.url,
        html_path=args.html,
        out_dir=args.out_dir,
        width=args.width,
        height=args.height,
        settle_ms=args.settle_ms,
    )
    v = report["verdict"]
    status = "PASS" if v["passed"] else "FAIL"
    print(f"[twin_gate] {status} | failures={v['failureCount']} warnings={v['warningCount']} | report={args.out_dir / 'twin_gate_report.json'}")
    for f in v["failures"]:
        print(f"  ✗ {f}")
    for w in v["warnings"]:
        print(f"  ⚠ {w}")
    return 0 if v["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
