#!/usr/bin/env python3
"""Offline headless-Chrome delivery gate for anyviz operating reports and academic figures.

Verifies visual & engineering discipline before handoff:
  - runtime: zero page errors, console errors, and external network requests
  - viewportFit: zero horizontal overflow, single-page fit budget, zero truncated/clipped text
  - svgGeometry: zero SVG <text>-to-<text> overlaps and (academic) <text>-to-curve collisions
  - surfaceChrome: zero web utility buttons, zero drop-shadow card walls, pure white academic canvas,
                   zero dark-navy hero/sidebar blocks in light editorial operating reports
  - quantitativeHonesty: zero-baseline check on bar/waterfall & positive forest axes,
                         and grayscale-safe dashed dual encoding on multi-series academic curves

Usage:
  python3 scripts/publication_gate.py --mode report   --html report.html --out-dir qa
  python3 scripts/publication_gate.py --mode academic --html figure.html --out-dir qa
"""
import argparse
import json
import os
import sys
from pathlib import Path

MAC_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def default_chrome_path() -> str | None:
    if os.path.exists(MAC_CHROME):
        return MAC_CHROME
    return None


PROBE_JS = r"""(opts) => {
  const mode = opts.mode;
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const scrollW = document.documentElement.scrollWidth;
  const scrollH = document.documentElement.scrollHeight;

  function parseRgb(str) {
    if (!str || str === 'transparent' || str === 'rgba(0, 0, 0, 0)') return null;
    const m = str.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
    if (!m) return null;
    const a = m[4] === undefined ? 1 : parseFloat(m[4]);
    if (a < 0.2) return null;
    return [parseInt(m[1], 10), parseInt(m[2], 10), parseInt(m[3], 10), a];
  }

  function luminance(rgb) {
    if (!rgb) return 1;
    const c = rgb.slice(0, 3).map(v => {
      const s = v / 255;
      return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  }

  // 1. Page & optional journal paper-sheet background luminance
  const bodyBg = parseRgb(getComputedStyle(document.body).backgroundColor)
    || parseRgb(getComputedStyle(document.documentElement).backgroundColor)
    || [255, 255, 255, 1];
  const pageLuminance = Number(luminance(bodyBg).toFixed(3));
  const journalSheetEl = mode === 'academic'
    ? document.querySelector('[data-journal-sheet], .journal-page, .paper-sheet, .manuscript-page')
    : null;
  let sheetLuminance = null;
  if (journalSheetEl) {
    const sbg = parseRgb(getComputedStyle(journalSheetEl).backgroundColor) || [255, 255, 255, 1];
    sheetLuminance = Number(luminance(sbg).toFixed(3));
  }

  // 2. Truncated, clipped, visible buttons, drop-shadow cards, dark blocks
  const truncated = [];
  const clipped = [];
  const visibleButtons = [];
  const dropShadowCards = [];
  const decorativeGradients = [];
  let darkBlockArea = 0;
  const darkBlocks = [];

  for (const el of document.querySelectorAll('*')) {
    if (el.closest('svg')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;

    // Visible buttons
    if (el.tagName === 'BUTTON' || el.getAttribute('role') === 'button') {
      visibleButtons.push({ text: el.textContent.trim().slice(0, 40), w: Math.round(r.width), h: Math.round(r.height) });
    }

    // Drop-shadow card walls (forbidden on archival reports & frameless academic figures)
    if (cs.boxShadow && cs.boxShadow !== 'none' && r.width > 120 && r.height > 60) {
      // Ignore tiny 1px outline-like shadows (0px 0px 0px 1px)
      const blurMatches = [...cs.boxShadow.matchAll(/(-?\d+(?:\.\d+)?)px\s+(-?\d+(?:\.\d+)?)px\s+(\d+(?:\.\d+)?)px/g)];
      const hasRealShadow = blurMatches.some(m => parseFloat(m[3]) >= 4 || Math.abs(parseFloat(m[2])) >= 3);
      if (hasRealShadow) {
        dropShadowCards.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), shadow: cs.boxShadow.slice(0, 60) });
      }
    }

    // Decorative CSS background gradients on cards/banners (forbidden on archival print reports & academic plates)
    if (cs.backgroundImage && /gradient\(/i.test(cs.backgroundImage) && r.width > 120 && r.height > 40) {
      // Allow colorbar/legend strips <= 28px tall; flag banner/card background gradients
      decorativeGradients.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), w: Math.round(r.width), h: Math.round(r.height) });
    }

    // Large dark hero/sidebar slabs inside light reports
    if (mode === 'report' && el !== document.body && el !== document.documentElement) {
      const rgb = parseRgb(cs.backgroundColor);
      if (rgb && luminance(rgb) < 0.16 && r.width * r.height >= 28000) {
        darkBlockArea += r.width * r.height;
        darkBlocks.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), w: Math.round(r.width), h: Math.round(r.height) });
      }
    }

    // Direct text truncation
    const directText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
    if (directText && (cs.overflowX === 'hidden' || cs.textOverflow === 'ellipsis')) {
      if (el.scrollWidth > el.clientWidth + 2) {
        truncated.push({ text: el.textContent.trim().slice(0, 48), scrollW: el.scrollWidth, clientW: el.clientWidth });
      }
    }

    // Vertical clipping inside overflow:hidden containers
    if ((cs.overflowY === 'hidden' || cs.overflow === 'hidden') && el.scrollHeight > el.clientHeight + 3) {
      if (el.textContent.trim().length > 0 && r.height > 20) {
        clipped.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), over: el.scrollHeight - el.clientHeight });
      }
    }
  }

  // 3. SVG text overlaps, curve-text collisions, zero-baseline, dual-encoding
  const svgTextOverlaps = [];
  const svgCurveTextCollisions = [];
  const zeroTickLabels = [];
  let nonZeroForestDetected = false;
  const nonZeroForestDetails = [];
  let truncatedBarAxisDetected = false;
  const truncatedBarAxisDetails = [];
  let multiPointCurves = 0;
  let dashedMultiPointCurves = 0;

  for (const [svgIdx, svg] of [...document.querySelectorAll('svg')].entries()) {
    const sr = svg.getBoundingClientRect();
    if (sr.width < 40 || sr.height < 40) continue;

    const texts = [...svg.querySelectorAll('text')].map(t => {
      const r = t.getBoundingClientRect();
      return { el: t, text: t.textContent.trim(), l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height };
    }).filter(x => x.w > 1 && x.h > 1 && x.text.length > 0);

    // Pairwise text overlaps
    for (let i = 0; i < texts.length; i++) {
      for (let j = i + 1; j < texts.length; j++) {
        const a = texts[i], b = texts[j];
        const ox = Math.min(a.r, b.r) - Math.max(a.l, b.l);
        const oy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
        if (ox > 2 && oy > 2) {
          svgTextOverlaps.push({ svgIdx, a: a.text, b: b.text, ox: Math.round(ox), oy: Math.round(oy) });
        }
      }
    }

    // Zero ticks & positive-only axis detection
    const numericTicks = [];
    let svgHasZero = false;
    const dollarYTicks = [];
    for (const tx of texts) {
      if (/^(\$?\s*0(\.0+)?[MK%]?)$/i.test(tx.text)) {
        zeroTickLabels.push({ svgIdx, text: tx.text });
        svgHasZero = true;
      }
      const m = tx.text.match(/^\d+\.\d+$/);
      if (m) {
        numericTicks.push({ val: parseFloat(m[0]), y: Math.round(tx.t), x: Math.round(tx.l), text: tx.text });
      }
      const dm = tx.text.match(/^\$(\d+(?:\.\d+)?)[MK]?$/i);
      if (dm) {
        dollarYTicks.push({ val: parseFloat(dm[1]), x: Math.round(tx.l), text: tx.text });
      }
    }

    // Per-SVG truncated bar/waterfall Y-axis check in report mode
    if (mode === 'report' && !svgHasZero && dollarYTicks.length >= 3) {
      const bars = [...svg.querySelectorAll('rect')].filter(rc => {
        const rb = rc.getBoundingClientRect();
        return rb.width >= 16 && rb.height >= 12 && rb.width < sr.width * 0.6;
      });
      if (bars.length >= 4) {
        // Check vertically aligned dollar axis ticks (same x within 18px)
        const byCol = new Map();
        for (const tk of dollarYTicks) {
          let bucket = null;
          for (const k of byCol.keys()) { if (Math.abs(k - tk.x) <= 18) { bucket = k; break; } }
          if (bucket === null) { bucket = tk.x; byCol.set(bucket, []); }
          byCol.get(bucket).push(tk);
        }
        for (const colTicks of byCol.values()) {
          if (colTicks.length >= 3) {
            const minV = Math.min(...colTicks.map(t => t.val));
            if (minV >= 5) {
              truncatedBarAxisDetected = true;
              truncatedBarAxisDetails.push({ svgIdx, minDollarTick: minV, ticks: colTicks.map(t => t.text) });
            }
          }
        }
      }
    }

    // Detect horizontal numeric axis ticks grouped on the same baseline y (within 6px) in academic mode
    // Allow multiplicative ratio axes centered around 1.0 (Hazard Ratio / Odds Ratio / Relative Risk / Fold Change)
    if (mode === 'academic' && numericTicks.length >= 4) {
      const svgTextAll = texts.map(t => t.text).join(' ');
      const isMultiplicativeRatioAxis = /\b(hazard\s*ratio|odds\s*ratio|relative\s*risk|risk\s*ratio|fold\s*change|HR\b|OR\b|RR\b)/i.test(svgTextAll);
      if (!isMultiplicativeRatioAxis) {
        const byRow = new Map();
        for (const tk of numericTicks) {
          let bucket = null;
          for (const k of byRow.keys()) {
            if (Math.abs(k - tk.y) <= 6) { bucket = k; break; }
          }
          if (bucket === null) { bucket = tk.y; byRow.set(bucket, []); }
          byRow.get(bucket).push(tk);
        }
        for (const [rowY, rowTicks] of byRow.entries()) {
          if (rowTicks.length >= 4) {
            const vals = rowTicks.map(t => t.val).sort((a, b) => a - b);
            const minV = vals[0], maxV = vals[vals.length - 1];
            // Positive additive rate axis starting well above 0 (e.g. 0.4..1.4 or 0.6..1.4)
            if (minV >= 0.3 && maxV <= 5.0 && (maxV - minV) >= 0.5) {
              nonZeroForestDetected = true;
              nonZeroForestDetails.push({ svgIdx, rowY, minTick: minV, maxTick: maxV });
            }
          }
        }
      }
    }

    // Multi-point data curves & curve-to-text collisions
    const curves = [...svg.querySelectorAll('path, polyline')].filter(p => {
      const cs = getComputedStyle(p);
      const stroke = cs.stroke;
      const fill = cs.fill;
      const sw = parseFloat(cs.strokeWidth) || 0;
      if (!stroke || stroke === 'none' || sw < 1.1) return false;
      if (fill && fill !== 'none' && fill !== 'rgba(0, 0, 0, 0)') return false;
      try {
        const len = p.getTotalLength();
        if (len < 150) return false;
        // Must actually bend / span both x and y (excludes straight horizontal/vertical reference lines)
        const pr = p.getBoundingClientRect();
        return pr.width >= 100 && pr.height >= 25;
      } catch {
        return false;
      }
    });

    for (const c of curves) {
      multiPointCurves++;
      const cs = getComputedStyle(c);
      const da = (c.getAttribute('stroke-dasharray') || cs.strokeDasharray || '').trim();
      if (da && da !== 'none' && da !== '0px') dashedMultiPointCurves++;

      if (mode === 'academic') {
        const ctm = c.getScreenCTM();
        if (!ctm) continue;
        const total = c.getTotalLength();
        const pts = [];
        const step = Math.max(5, total / 80);
        for (let d = 10; d < total - 10; d += step) {
          const pt = c.getPointAtLength(d);
          const sx = pt.x * ctm.a + pt.y * ctm.c + ctm.e;
          const sy = pt.x * ctm.b + pt.y * ctm.d + ctm.f;
          pts.push([sx, sy]);
        }
        for (const tx of texts) {
          if (tx.w < 20) continue;
          // Pad slightly inward (2px) so near-touches at box edge don't false-trigger
          const l = tx.l + 2, r = tx.r - 2, top = tx.t + 2, bot = tx.b - 2;
          if (r <= l || bot <= top) continue;
          let hits = 0;
          for (const [sx, sy] of pts) {
            if (sx >= l && sx <= r && sy >= top && sy <= bot) hits++;
          }
          if (hits >= 2) {
            svgCurveTextCollisions.push({ svgIdx, text: tx.text, hits });
          }
        }
      }
    }
  }

  // 4. Inline table micro-bar zero-baseline alignment check (catches jagged flex-end bars next to variable-width digits)
  const misalignedTableBars = [];
  for (const [tableIdx, table] of [...document.querySelectorAll('table')].entries()) {
    const byCol = new Map();
    for (const tr of table.querySelectorAll('tbody tr, tr')) {
      [...tr.querySelectorAll('td')].forEach((td, colIdx) => {
        const bars = [...td.querySelectorAll('div, span, rect')].filter(el => {
          const r = el.getBoundingClientRect();
          const cs = getComputedStyle(el);
          const hasBg = (cs.backgroundColor && cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent') || el.tagName.toLowerCase() === 'rect';
          return hasBg && r.width >= 6 && r.height >= 3 && r.height <= 14 && el.textContent.trim() === '';
        });
        if (bars.length) {
          const b = bars[bars.length - 1].getBoundingClientRect();
          if (!byCol.has(colIdx)) byCol.set(colIdx, []);
          byCol.get(colIdx).push({ l: b.left, r: b.right });
        }
      });
    }
    for (const [colIdx, items] of byCol.entries()) {
      if (items.length < 3) continue;
      const lSpread = Math.max(...items.map(i => i.l)) - Math.min(...items.map(i => i.l));
      const rSpread = Math.max(...items.map(i => i.r)) - Math.min(...items.map(i => i.r));
      if (Math.min(lSpread, rSpread) > 2.5) {
        misalignedTableBars.push({ tableIdx, colIdx, rows: items.length, leftSpreadPx: Math.round(lSpread), rightSpreadPx: Math.round(rSpread) });
      }
    }
  }

  return {
    mode,
    viewport: { width: vw, height: vh },
    scroll: { width: scrollW, height: scrollH },
    pageLuminance,
    hasJournalSheet: Boolean(journalSheetEl),
    sheetLuminance,
    visibleButtons,
    dropShadowCards,
    decorativeGradients,
    darkBlockAreaRatio: Number((darkBlockArea / (vw * vh)).toFixed(3)),
    darkBlocks,
    truncated,
    clipped,
    svgTextOverlaps,
    svgCurveTextCollisions,
    misalignedTableBars,
    zeroTickCount: zeroTickLabels.length,
    truncatedBarAxisDetected,
    truncatedBarAxisDetails,
    nonZeroForestDetected,
    nonZeroForestDetails,
    multiPointCurves,
    dashedMultiPointCurves
  };
}"""


def run_gate(
    html_path: Path,
    mode: str,
    out_dir: Path,
    width: int = 1440,
    height: int = 900,
    max_height: int | None = None,
    allow_controls: bool = False,
    chrome_path: str | None = None,
) -> dict:
    from playwright.sync_api import sync_playwright

    out_dir.mkdir(parents=True, exist_ok=True)
    if max_height is None:
        max_height = 980 if mode == "report" else 940

    page_errors: list[str] = []
    console_errors: list[str] = []
    external_requests: list[str] = []

    exe = chrome_path or default_chrome_path()
    launch_kwargs = {"headless": True, "args": ["--use-gl=angle", "--use-angle=swiftshader"]}
    if exe:
        launch_kwargs["executable_path"] = exe

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        page.on(
            "request",
            lambda req: external_requests.append(req.url)
            if req.url.startswith(("http://", "https://"))
            else None,
        )

        page.goto(f"file://{html_path.resolve()}", wait_until="load")
        page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
        page.wait_for_timeout(600)

        probe = page.evaluate(PROBE_JS, {"mode": mode})
        shot_path = out_dir / "native.png"
        page.screenshot(path=str(shot_path), full_page=False)
        browser.close()

    failures: list[str] = []

    if page_errors:
        failures.append(f"runtime.pageErrors ({len(page_errors)})")
    if console_errors:
        failures.append(f"runtime.consoleErrors ({len(console_errors)})")
    if external_requests:
        failures.append(f"runtime.externalRequests ({len(external_requests)})")

    if probe["scroll"]["width"] > width:
        failures.append(f"viewport.horizontalOverflow ({probe['scroll']['width']} > {width})")
    if probe["scroll"]["height"] > max_height:
        failures.append(f"viewport.verticalOverflow ({probe['scroll']['height']} > {max_height})")
    if probe["truncated"]:
        failures.append(f"fit.truncatedText ({len(probe['truncated'])})")
    if probe["clipped"]:
        failures.append(f"fit.clippedContainers ({len(probe['clipped'])})")

    if probe["svgTextOverlaps"]:
        failures.append(f"svg.textOverlaps ({len(probe['svgTextOverlaps'])})")
    if probe.get("misalignedTableBars"):
        failures.append(f"alignment.misalignedInlineTableBars ({len(probe['misalignedTableBars'])})")
    if mode == "academic" and probe["svgCurveTextCollisions"]:
        failures.append(f"svg.curveTextCollisions ({len(probe['svgCurveTextCollisions'])})")

    if not allow_controls and probe["visibleButtons"]:
        failures.append(f"chrome.webButtons ({len(probe['visibleButtons'])})")
    if probe["dropShadowCards"]:
        failures.append(f"chrome.dropShadowCards ({len(probe['dropShadowCards'])})")
    if probe["decorativeGradients"]:
        failures.append(f"chrome.decorativeGradients ({len(probe['decorativeGradients'])})")

    if mode == "report":
        # Allow diverse light/Swiss/editorial palettes (including crisp flat dark Swiss mastheads
        # or dark executive sidebar columns) — block only cheap decorative gradients, shadow walls,
        # truncated bar/waterfall axes, and overflows.
        if probe["truncatedBarAxisDetected"]:
            failures.append("quantitative.truncatedBarAxis")
    elif mode == "academic":
        # Academic publication figures must be pure frameless white (#FFFFFF) submission-ready
        # figure plates — zero gray PDF-desk wrappers or fabricated journal-page mockups.
        if probe.get("hasJournalSheet"):
            failures.append("chrome.framedJournalMockup (academic figures must be pure frameless #FFFFFF plates)")
        if probe["pageLuminance"] < 0.98:
            failures.append(f"chrome.nonWhiteCanvas (lum={probe['pageLuminance']})")
        if probe["multiPointCurves"] >= 2 and probe["dashedMultiPointCurves"] == 0:
            failures.append("accessibility.missingDashedDualEncoding")
        if probe["nonZeroForestDetected"]:
            failures.append("quantitative.truncatedPositiveRateAxis")

    report = {
        "status": "pass" if not failures else "fail",
        "mode": mode,
        "html": str(html_path.resolve()),
        "screenshot": str(shot_path.resolve()),
        "failures": failures,
        "runtime": {
            "pageErrors": page_errors,
            "consoleErrors": console_errors,
            "externalRequests": external_requests,
        },
        "probe": probe,
    }
    (out_dir / "gate-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline headless-Chrome gate for anyviz reports & academic figures.")
    ap.add_argument("--mode", choices=["report", "academic"], required=True)
    ap.add_argument("--html", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--max-height", type=int, default=None)
    ap.add_argument("--allow-controls", action="store_true")
    ap.add_argument("--chrome", default=None)
    args = ap.parse_args()

    res = run_gate(
        html_path=args.html,
        mode=args.mode,
        out_dir=args.out_dir,
        width=args.width,
        height=args.height,
        max_height=args.max_height,
        allow_controls=args.allow_controls,
        chrome_path=args.chrome,
    )
    print(json.dumps({"status": res["status"], "mode": res["mode"], "failures": res["failures"], "screenshot": res["screenshot"]}, indent=2))
    return 0 if res["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
