#!/usr/bin/env python3
"""Unified real-browser delivery gate for anyviz 2.0.0 analytical and monitoring wallboards.

Runs offline Chrome probes (SVG aspect, ornament lanes, rendered fit & ancestor clipping,
typography & tabular 0-9 advances, visual hierarchy / anti-uniform-card-wall, material
on/off pixel-delta + layout stability, responsive fit, coincident marks, and empty-data
safety) and writes PNG screenshots plus a structured gate-report.json for pixel review.
"""
import argparse
import base64
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBE_PATH = ROOT / "scripts" / "check_svg_geometry.mjs"


def default_chrome_path() -> str | None:
    mac_chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if os.path.exists(mac_chrome):
        return mac_chrome
    return None


def parse_viewport(spec: str) -> dict:
    w_s, h_s = spec.lower().split("x", 1)
    return {"width": int(w_s), "height": int(h_s)}


def compute_png_delta(page, png_a: Path, png_b: Path, channel_sum_threshold: int = 18) -> dict:
    b64_a = base64.b64encode(png_a.read_bytes()).decode("ascii")
    b64_b = base64.b64encode(png_b.read_bytes()).decode("ascii")
    return page.evaluate(
        """async ([a, b, thr]) => {
            const load = src => new Promise((res, rej) => {
                const img = new Image();
                img.onload = () => res(img);
                img.onerror = rej;
                img.src = "data:image/png;base64," + src;
            });
            const [ia, ib] = await Promise.all([load(a), load(b)]);
            const w = Math.min(ia.width, ib.width), h = Math.min(ia.height, ib.height);
            const ca = document.createElement("canvas");
            const cb = document.createElement("canvas");
            ca.width = cb.width = w;
            ca.height = cb.height = h;
            const xa = ca.getContext("2d"), xb = cb.getContext("2d");
            xa.drawImage(ia, 0, 0, w, h);
            xb.drawImage(ib, 0, 0, w, h);
            const da = xa.getImageData(0, 0, w, h).data;
            const db = xb.getImageData(0, 0, w, h).data;
            let changed = 0, totalDelta = 0;
            const pixels = w * h;
            for (let i = 0; i < da.length; i += 4) {
                const d = Math.abs(da[i] - db[i]) + Math.abs(da[i+1] - db[i+1]) + Math.abs(da[i+2] - db[i+2]);
                totalDelta += d;
                if (d > thr) changed++;
            }
            return {
                width: w,
                height: h,
                changedPixels: changed,
                totalPixels: pixels,
                changedRatio: +(changed / Math.max(1, pixels)).toFixed(4),
                meanRgbDelta: +(totalDelta / Math.max(1, pixels)).toFixed(2)
            };
        }""",
        [b64_a, b64_b, channel_sum_threshold],
    )


def compute_visual_gravity(page, png_path: Path, panels: list[dict], vw: int, vh: int) -> dict:
    """Measure pixel-level luminance/chroma visual center of gravity (视觉重心)
    for the whole wallboard and each chart panel's inner body via Chrome <canvas>."""
    b64 = base64.b64encode(png_path.read_bytes()).decode("ascii")
    return page.evaluate(
        """async ([b64Src, panels, vw, vh]) => {
            const img = await new Promise((res, rej) => {
                const i = new Image();
                i.onload = () => res(i);
                i.onerror = rej;
                i.src = "data:image/png;base64," + b64Src;
            });
            const iw = img.width, ih = img.height;
            const sx = iw / Math.max(1, vw), sy = ih / Math.max(1, vh);
            const cvs = document.createElement("canvas");
            cvs.width = iw; cvs.height = ih;
            const ctx = cvs.getContext("2d");
            ctx.drawImage(img, 0, 0);
            const data = ctx.getImageData(0, 0, iw, ih).data;

            function measureBox(x0, y0, x1, y1, stride) {
                x0 = Math.max(0, Math.min(iw - 1, Math.round(x0)));
                y0 = Math.max(0, Math.min(ih - 1, Math.round(y0)));
                x1 = Math.max(x0 + 4, Math.min(iw, Math.round(x1)));
                y1 = Math.max(y0 + 4, Math.min(ih, Math.round(y1)));
                const bw = x1 - x0, bh = y1 - y0;
                // Sample true panel background RGB & luminance from the inner perimeter ring
                // (so a dense heatmap filling >50% of the panel never hijacks the median as "background")
                const lums = [], rs = [], gs = [], bs = [];
                const bStep = Math.max(stride * 2, 3);
                const band = Math.min(8, Math.max(3, Math.floor(Math.min(bw, bh) * 0.04)));
                for (let y = y0; y < y1; y += bStep) {
                    for (let x = x0; x < x1; x += bStep) {
                        const onEdge = (x - x0 < band) || (x1 - 1 - x < band) || (y - y0 < band) || (y1 - 1 - y < band);
                        if (!onEdge) continue;
                        const idx = (y * iw + x) * 4;
                        const r = data[idx] / 255, g = data[idx+1] / 255, b = data[idx+2] / 255;
                        lums.push(0.2126 * r + 0.7152 * g + 0.0722 * b);
                        rs.push(r); gs.push(g); bs.push(b);
                    }
                }
                if (!lums.length) return null;
                const med = arr => { arr.sort((a, b) => a - b); return arr[arr.length >> 1]; };
                const bgL = med(lums), bgR = med(rs), bgG = med(gs), bgB = med(bs);

                let sumM = 0, sumX = 0, sumY = 0, left25 = 0, right25 = 0, left35 = 0, mid30 = 0, right35 = 0;
                const invSqrt3 = 1 / Math.sqrt(3);
                for (let y = y0; y < y1; y += stride) {
                    const ny = (y - y0 + 0.5) / bh;
                    for (let x = x0; x < x1; x += stride) {
                        const idx = (y * iw + x) * 4;
                        const r = data[idx] / 255, g = data[idx+1] / 255, b = data[idx+2] / 255;
                        const l = 0.2126 * r + 0.7152 * g + 0.0722 * b;
                        const dL = Math.abs(l - bgL);
                        const dC = Math.hypot(r - bgR, g - bgG, b - bgB) * invSqrt3 * 0.85;
                        const raw = dL > dC ? dL : dC;
                        if (raw <= 0.06) continue;
                        // Area-weighted graphic mass: filled surfaces (raw >= 0.20) saturate to 1.0
                        // so 1px white letters never outweigh solid color blocks 11:1.
                        const w = Math.min(1.0, (raw - 0.06) / 0.14);
                        const nx = (x - x0 + 0.5) / bw;
                        sumM += w;
                        sumX += w * nx;
                        sumY += w * ny;
                        if (nx < 0.25) left25 += w;
                        if (nx > 0.75) right25 += w;
                        if (nx < 0.35) left35 += w;
                        else if (nx > 0.65) right35 += w;
                        else mid30 += w;
                    }
                }
                if (sumM < 1e-4) return null;
                const l25 = +((left25 / sumM) * 100).toFixed(1);
                const r25 = +((right25 / sumM) * 100).toFixed(1);
                return {
                    gx: +(sumX / sumM).toFixed(3),
                    gy: +(sumY / sumM).toFixed(3),
                    left25Pct: l25,
                    right25Pct: r25,
                    outerQuarterRatio: +(Math.max(l25, r25) / Math.max(0.5, Math.min(l25, r25))).toFixed(2),
                    left35Pct: +((left35 / sumM) * 100).toFixed(1),
                    mid30Pct: +((mid30 / sumM) * 100).toFixed(1),
                    right35Pct: +((right35 / sumM) * 100).toFixed(1)
                };
            }

            const canvas = measureBox(0, 0, iw, ih, 4);
            const measured = [];
            const violations = [];

            if (canvas) {
                if (canvas.gx < 0.38 || canvas.gx > 0.62) {
                    violations.push({ scope: "canvas", issue: canvas.gx < 0.38 ? "canvas_left_heavy" : "canvas_right_heavy", gx: canvas.gx, gy: canvas.gy });
                }
                if (canvas.gy < 0.35 || canvas.gy > 0.65) {
                    violations.push({ scope: "canvas", issue: canvas.gy < 0.35 ? "canvas_top_heavy" : "canvas_bottom_sag", gx: canvas.gx, gy: canvas.gy });
                }
            }

            for (const p of panels) {
                if (p.hw < 260 || p.hh < 180) continue;
                // Measure panel graphic body (skipping top ~52px header strip and 8px frame border)
                const bodyTop = p.type === "3d-globe" ? p.hy + 32 : p.hy + 52;
                const m = measureBox((p.hx + 8) * sx, bodyTop * sy, (p.hx + p.hw - 8) * sx, (p.hy + p.hh - 8) * sy, 2);
                if (!m) continue;
                const rec = { type: p.type, title: p.title, ...m };
                measured.push(rec);
                const issues = [];
                if (m.gx < 0.38) issues.push("left_heavy_gx");
                if (m.gx > 0.62) issues.push("right_heavy_gx");
                if (m.gy < 0.32) issues.push("top_heavy_gy");
                if (m.gy > 0.68) issues.push("bottom_sag_gy");
                if (m.left35Pct < 13.0) issues.push("left_third_starved");
                if (m.right35Pct < 13.0) issues.push("right_third_starved");
                if (m.left25Pct < 9.5 && m.outerQuarterRatio >= 2.5) issues.push("left_quarter_starved_lopsided");
                if (m.right25Pct < 9.5 && m.outerQuarterRatio >= 2.5) issues.push("right_quarter_starved_lopsided");
                if (issues.length) {
                    violations.push({ scope: "panel", ...rec, issues });
                }
            }

            return {
                status: violations.length === 0 ? "pass" : "fail",
                canvas,
                measuredCount: measured.length,
                measured,
                violations
            };
        }""",
        [b64, panels, vw, vh],
    )


def run_gate(args) -> dict:
    from playwright.sync_api import sync_playwright

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8")) if args.config else {}
    html_path = Path(args.html).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    probe_src = PROBE_PATH.read_text(encoding="utf-8")
    probe_js = probe_src.replace("export function ", "function ") + """
window.__anyvizProbes = {
  inspectSvgGeometry,
  inspectOrnamentLanes,
  inspectWallboardFit,
  inspectWallboardTypography,
  inspectCoincidentMarks,
  inspectWallboardHierarchy,
  inspectWallboardDensity
};
"""
    native_vp = parse_viewport(args.viewport or cfg.get("viewport", "1920x1080"))
    narrow_vp_spec = args.narrow_viewport or cfg.get("narrowViewport")
    chrome = args.chrome or default_chrome_path()

    report = {
        "html": str(html_path),
        "viewport": native_vp,
        "status": "pass",
        "failures": [],
        "checks": {},
        "screenshots": {},
    }

    def fail(name: str, detail):
        report["status"] = "fail"
        report["failures"].append({"check": name, "detail": detail})

    with sync_playwright() as p:
        launch_kw = {"headless": True}
        if chrome:
            launch_kw["executable_path"] = chrome
        browser = p.chromium.launch(**launch_kw)

        page = browser.new_page(viewport=native_vp, device_scale_factor=1, offline=True)
        errors, external = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: external.append(r.url) if r.url.startswith(("http:", "https:")) else None)

        page.goto(html_path.as_uri(), wait_until="load")
        page.evaluate("() => document.fonts.ready")
        page.add_script_tag(content=probe_js)

        if "svgGeometry" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectSvgGeometry(o)", cfg["svgGeometry"])
            report["checks"]["svgGeometry"] = res
            if not res or not all(x.get("status") == "pass" for x in res):
                fail("svgGeometry", res)

        if "ornaments" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectOrnamentLanes(o)", cfg["ornaments"])
            report["checks"]["ornaments"] = res
            if res.get("status") != "pass":
                fail("ornaments", res)

        if "fit" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectWallboardFit(o)", cfg["fit"])
            report["checks"]["fit"] = res
            if res.get("status") != "pass":
                fail("fit", res)

        if "typography" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectWallboardTypography(o)", cfg["typography"])
            report["checks"]["typography"] = res
            if res.get("status") != "pass":
                fail("typography", res)

        if "hierarchy" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectWallboardHierarchy(o)", cfg["hierarchy"])
            report["checks"]["hierarchy"] = res
            if res.get("status") != "pass":
                fail("hierarchy", res)

        if "density" in cfg:
            res = page.evaluate("(o) => window.__anyvizProbes.inspectWallboardDensity(o)", cfg["density"])
            report["checks"]["density"] = res
            if res.get("status") != "pass":
                fail("density", res)

        native_png = out_dir / "native.png"
        page.screenshot(path=native_png)
        report["screenshots"]["native"] = str(native_png)

        toggle_sel = args.materials_toggle or cfg.get("materialsToggle")
        mat_off_class = cfg.get("materialsOffClass")
        if toggle_sel or mat_off_class:
            min_delta = float(cfg.get("minMaterialDelta", 0.015))
            stability_sels = cfg.get("layoutStabilitySelectors", [])
            if not stability_sels and "hierarchy" in cfg:
                h = cfg["hierarchy"]
                stability_sels = ([h["focal"]] if h.get("focal") else []) + list(h.get("supports", []))

            def snap_boxes():
                return page.evaluate(
                    """(sels) => sels.map(s => {
                        const el = document.querySelector(s);
                        if (!el) return null;
                        const b = el.getBoundingClientRect();
                        return [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)];
                    })""",
                    stability_sels,
                )

            boxes_on = snap_boxes()
            if toggle_sel:
                page.click(toggle_sel)
            else:
                page.evaluate(
                    """(cls) => {
                        document.documentElement.classList.add(cls);
                        if (typeof window.__setMaterials === 'function') window.__setMaterials(false);
                        window.dispatchEvent(new CustomEvent('anyviz:materials-change', {detail: {enabled: false}}));
                    }""",
                    mat_off_class,
                )
            page.wait_for_timeout(120)
            boxes_off = snap_boxes()
            off_png = out_dir / "materials-off.png"
            page.screenshot(path=off_png)
            report["screenshots"]["materialsOff"] = str(off_png)
            if toggle_sel:
                page.click(toggle_sel)
            else:
                page.evaluate(
                    """(cls) => {
                        document.documentElement.classList.remove(cls);
                        if (typeof window.__setMaterials === 'function') window.__setMaterials(true);
                        window.dispatchEvent(new CustomEvent('anyviz:materials-change', {detail: {enabled: true}}));
                    }""",
                    mat_off_class,
                )

            delta = compute_png_delta(page, native_png, off_png)
            shifted = [
                {"selector": s, "on": a, "off": b}
                for s, a, b in zip(stability_sels, boxes_on, boxes_off)
                if a and b and max(abs(x - y) for x, y in zip(a, b)) > 2
            ]
            mat_check = {
                "status": "pass",
                "delta": delta,
                "minMaterialDelta": min_delta,
                "layoutShift": shifted,
            }
            if delta["changedRatio"] < min_delta:
                mat_check["status"] = "fail"
                mat_check["reason"] = "imperceptible-materials"
                fail("materials", mat_check)
            if shifted:
                mat_check["status"] = "fail"
                mat_check["reason"] = "materials-layout-shift"
                fail("materials", mat_check)
            report["checks"]["materials"] = mat_check

        if "dragOrbit" in cfg:
            dcfg = cfg["dragOrbit"]
            sel = dcfg.get("selector")
            readout_sel = dcfg.get("readout")
            dx = float(dcfg.get("dx", 150))
            dy = float(dcfg.get("dy", -45))
            box = page.locator(sel).first.bounding_box() if sel else None
            if not box:
                fail("dragOrbit", {"status": "fail", "reason": "missing-target", "selector": sel})
            else:
                cx = box["x"] + box["width"] * 0.5
                cy = box["y"] + box["height"] * 0.5
                before_readout = page.locator(readout_sel).first.inner_text().strip() if readout_sel else None
                before_png = out_dir / "_drag_before.png"
                after_png = out_dir / "_drag_after.png"
                page.screenshot(path=before_png)
                page.mouse.move(cx, cy)
                page.mouse.down()
                page.mouse.move(cx + dx, cy + dy, steps=12)
                page.mouse.up()
                page.wait_for_timeout(140)
                after_readout = page.locator(readout_sel).first.inner_text().strip() if readout_sel else None
                page.screenshot(path=after_png)
                drag_delta = compute_png_delta(page, before_png, after_png)
                before_png.unlink(missing_ok=True)
                after_png.unlink(missing_ok=True)
                readout_changed = (before_readout != after_readout) if readout_sel else True
                pixels_changed = drag_delta["changedRatio"] >= float(dcfg.get("minDelta", 0.008))
                drag_res = {
                    "status": "pass" if (readout_changed and pixels_changed) else "fail",
                    "selector": sel,
                    "beforeReadout": before_readout,
                    "afterReadout": after_readout,
                    "pixelChangedRatio": drag_delta["changedRatio"],
                }
                report["checks"]["dragOrbit"] = drag_res
                if drag_res["status"] != "pass":
                    fail("dragOrbit", drag_res)

        if narrow_vp_spec:
            nvp = parse_viewport(narrow_vp_spec)
            np = browser.new_page(viewport=nvp, device_scale_factor=1, offline=True)
            np.on("pageerror", lambda e: errors.append(f"narrow:{e}"))
            np.goto(html_path.as_uri(), wait_until="load")
            np.evaluate("() => document.fonts.ready")
            nfit = np.evaluate("""() => ({
                scrollW: document.documentElement.scrollWidth,
                innerW: window.innerWidth,
                scrollH: document.documentElement.scrollHeight,
                innerH: window.innerHeight
            })""")
            narrow_png = out_dir / "narrow.png"
            np.screenshot(path=narrow_png)
            report["screenshots"]["narrow"] = str(narrow_png)
            ok = nfit["scrollW"] <= nfit["innerW"] and nfit["scrollH"] <= nfit["innerH"]
            report["checks"]["narrowViewport"] = {"status": "pass" if ok else "fail", "viewport": nvp, **nfit}
            if not ok:
                fail("narrowViewport", report["checks"]["narrowViewport"])
            np.close()

        coinc_html = args.coincident_html or cfg.get("coincidentHtml")
        if coinc_html:
            cp = browser.new_page(viewport=native_vp, device_scale_factor=1, offline=True)
            cp.on("pageerror", lambda e: errors.append(f"coincident:{e}"))
            cp.goto(Path(coinc_html).resolve().as_uri(), wait_until="load")
            cp.evaluate("() => document.fonts.ready")
            cp.add_script_tag(content=probe_js)
            coinc_opts = cfg.get("coincident", {"marks": ".scatter-mark", "keyAttr": "data-app", "tolerancePx": 3})
            cres = cp.evaluate("(o) => window.__anyvizProbes.inspectCoincidentMarks(o)", coinc_opts)
            min_groups = int(cfg.get("minCoincidentGroups", 1))
            if cres.get("status") != "pass" or len(cres.get("coincidentGroups", [])) < min_groups:
                fail("coincident", cres)
            coinc_png = out_dir / "coincident.png"
            cp.screenshot(path=coinc_png)
            report["screenshots"]["coincident"] = str(coinc_png)
            report["checks"]["coincident"] = cres
            cp.close()

        empty_html = args.empty_html or cfg.get("emptyHtml")
        if empty_html:
            ep = browser.new_page(viewport=native_vp, device_scale_factor=1, offline=True)
            ep.on("pageerror", lambda e: errors.append(f"empty:{e}"))
            ep.goto(Path(empty_html).resolve().as_uri(), wait_until="load")
            ep.evaluate("() => document.fonts.ready")
            eres = ep.evaluate("""() => {
                const txt = document.body.innerText || "";
                return {hasInvalidToken: /\\b(NaN|Infinity|undefined)\\b/.test(txt)};
            }""")
            eres["status"] = "fail" if eres["hasInvalidToken"] else "pass"
            report["checks"]["emptyData"] = eres
            if eres["status"] != "pass":
                fail("emptyData", eres)
            ep.close()

        if errors:
            fail("pageErrors", errors)
        if external:
            fail("externalRequests", external)
        report["checks"]["runtime"] = {"status": "pass" if not (errors or external) else "fail", "pageErrors": errors, "externalRequests": external}

        # Stage & header anti-debug-chrome check (forbid clutter buttons like Auto-Rotate, Reset Orbit, Data Table, Materials)
        chrome_check = page.evaluate("""() => {
            const forbiddenRe = /\\b(auto[-\\s]?rotate|auto[-\\s]?orbit|reset\\s+(orbit|view)|data\\s+table|arcs\\s*:|materials?\\s*:|材质|动态)\\b/i;
            const bad = [];
            for (const btn of document.querySelectorAll('button, [role="button"]')) {
                const cs = getComputedStyle(btn);
                if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
                const r = btn.getBoundingClientRect();
                if (r.width < 2 || r.height < 2) continue;
                const txt = (btn.innerText || btn.textContent || '').trim();
                if (forbiddenRe.test(txt)) bad.push(txt.slice(0, 48));
            }
            return { status: bad.length === 0 ? 'pass' : 'fail', forbiddenButtons: bad };
        }""")
        report["checks"]["stageChrome"] = chrome_check
        if chrome_check["status"] != "pass":
            fail("stageChrome", chrome_check)

        # Anti-decorative-panel-ordinals check: a simultaneously visible wallboard is NOT a slide deck;
        # reject >= 2 panel titles prefixed with meaningless sequential numbers (01, 02, 03, SEC-01, 1., 2.).
        ord_check = page.evaluate("""() => {
            const seen = new Set();
            const hits = [];
            const seqRe = /^(?:0?[1-9]|1[0-2])(?:\\s*[.\\-·:/]\\s*|\\s+)(?![0-9]|(?:h|hr|hrs|m|min|ms|s|kv|mw|gw|gb|tb|kg|km|k|m|b|%|-?dof)\\b)/i;
            const bareNumRe = /^0?[1-9]$|^1[0-2]$/;
            const secRe = /^(?:sec|mod|panel|part|step|blk)[-_\\s]?0?[1-9]\\b/i;
            for (const el of document.querySelectorAll('[data-chart-type]')) {
                const host = el.closest('section, article, .panel, .card, .module') || el;
                if (seen.has(host)) continue;
                seen.add(host);
                const hdr = host.querySelector('h2, h3, .panel-title, .card-title, .title, header');
                const hdrWrap = host.querySelector('.panel-head, .panel-header, .card-head, .card-header, .module-head, header') || (hdr && hdr.parentElement);
                const wrapTxt = hdrWrap ? (hdrWrap.innerText || hdrWrap.textContent || '').replace(/\\s+/g, ' ').trim() : '';
                const firstLine = (host.innerText || '').trim().split(/\\r?\\n/)[0].trim();
                const hit = seqRe.test(wrapTxt) || secRe.test(wrapTxt) || bareNumRe.test(firstLine) || seqRe.test(firstLine) || secRe.test(firstLine);
                if (hit) {
                    hits.push((wrapTxt || firstLine).slice(0, 56));
                }
            }
            return { status: hits.length >= 2 ? 'fail' : 'pass', decorativeOrdinalTitles: hits };
        }""")
        report["checks"]["decorativeOrdinals"] = ord_check
        if ord_check["status"] != "pass":
            fail("decorativeOrdinals", ord_check)

        # SVG text-overlap, Sankey/flow ribbon-over-card occlusion & inline table-bar baseline alignment check
        flow_align_check = page.evaluate("""() => {
            const svgTextOverlaps = [];
            const flowOcclusions = [];
            const misalignedTableBars = [];

            // 1. SVG text overlaps + flow/topology ribbon/badge occlusions
            for (const [svgIdx, svg] of [...document.querySelectorAll('svg')].entries()) {
                const sr = svg.getBoundingClientRect();
                if (sr.width < 120 || sr.height < 80) continue;
                const texts = [...svg.querySelectorAll('text')].map(t => {
                    const r = t.getBoundingClientRect();
                    return { txt: (t.textContent || '').trim(), l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height };
                }).filter(x => x.w > 1 && x.h > 1 && x.txt.length > 0);
                for (let i = 0; i < texts.length; i++) {
                    for (let j = i + 1; j < texts.length; j++) {
                        const a = texts[i], b = texts[j];
                        const ox = Math.min(a.r, b.r) - Math.max(a.l, b.l);
                        const oy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
                        if (ox > 2.5 && oy > 2.5) {
                            svgTextOverlaps.push({ svgIdx, a: a.txt.slice(0, 28), b: b.txt.slice(0, 28), ox: Math.round(ox), oy: Math.round(oy) });
                        }
                    }
                }

                // Flow / topology ribbon-over-card and badge-straddling-card occlusion probe
                const flowHost = svg.closest('[data-chart-type="flow"], [data-chart-type="topology"]');
                if (flowHost) {
                    const allEls = [...svg.querySelectorAll('rect, path, circle, ellipse')];
                    const orderMap = new Map(allEls.map((el, i) => [el, i]));
                    const allRects = [...svg.querySelectorAll('rect')].map(el => {
                        const b = el.getBoundingClientRect();
                        const cs = getComputedStyle(el);
                        return { el, idx: orderMap.get(el), l: b.left, r: b.right, t: b.top, b: b.bottom, w: b.width, h: b.height, stroke: cs.stroke, fill: cs.fill };
                    }).filter(r => r.w >= 14 && r.h >= 12);

                    // Stage background containers vs actual node cards (cards do NOT wrap >= 2 other cards)
                    const nodeCards = allRects.filter(rc => {
                        if (rc.w < 70 || rc.h < 28) return false;
                        const inside = allRects.filter(o => o !== rc && o.w >= 70 && o.h >= 28 && o.l >= rc.l - 2 && o.r <= rc.r + 2 && o.t >= rc.t - 2 && o.b <= rc.b + 2);
                        return inside.length < 2;
                    });
                    const stageBoxes = allRects.filter(rc => rc.w >= 160 && rc.h >= 180 && !nodeCards.includes(rc));

                    // Thick flow paths painted ABOVE nodeCards or protruding into card interiors
                    for (const p of svg.querySelectorAll('path')) {
                        const cs = getComputedStyle(p);
                        const sw = parseFloat(cs.strokeWidth) || 0;
                        const filled = cs.fill && cs.fill !== 'none' && cs.fill !== 'rgba(0, 0, 0, 0)';
                        const op = parseFloat(cs.opacity || '1');
                        if (op < 0.08) continue;
                        if (!filled && sw < 6) continue;
                        const pb = p.getBoundingClientRect();
                        if (pb.width < 12 && pb.height < 12) continue;
                        const pIdx = orderMap.get(p);
                        const pad = filled ? 0 : sw * 0.45;
                        const pl = pb.left - pad, pr = pb.right + pad, pt = pb.top - pad, pbot = pb.bottom + pad;
                        for (const card of nodeCards) {
                            // Only flag thick stroked ribbons drawn AFTER (on top of) card that intrude > 5px into card box
                            if (pIdx > card.idx && sw >= 8) {
                                const ox = Math.min(pr, card.r) - Math.max(pl, card.l);
                                const oy = Math.min(pbot, card.b) - Math.max(pt, card.t);
                                if (ox > 5 && oy > 8) {
                                    flowOcclusions.push({ issue: 'ribbon_painted_over_card', strokeWidth: Math.round(sw), overlapPx: [Math.round(ox), Math.round(oy)], card: [Math.round(card.l), Math.round(card.t), Math.round(card.w), Math.round(card.h)] });
                                    break;
                                }
                            }
                        }
                    }

                    // Small flow-value badges straddling stage-box borders or overlapping node cards
                    const badges = allRects.filter(rc => rc.w >= 16 && rc.w <= 56 && rc.h >= 14 && rc.h <= 30);
                    for (const bg of badges) {
                        for (const sb of stageBoxes) {
                            const crossesLeft = bg.l < sb.l - 2 && bg.r > sb.l + 2 && bg.b > sb.t && bg.t < sb.b;
                            const crossesRight = bg.l < sb.r - 2 && bg.r > sb.r + 2 && bg.b > sb.t && bg.t < sb.b;
                            if (crossesLeft || crossesRight) {
                                flowOcclusions.push({ issue: 'badge_straddles_stage_border', badge: [Math.round(bg.l), Math.round(bg.t), Math.round(bg.w), Math.round(bg.h)] });
                                break;
                            }
                        }
                    }
                }
            }

            // 2. Inline table micro-bar zero-baseline alignment
            for (const table of document.querySelectorAll('table')) {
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
                        misalignedTableBars.push({ colIdx, rows: items.length, leftSpreadPx: Math.round(lSpread), rightSpreadPx: Math.round(rSpread) });
                    }
                }
            }

            const ok = svgTextOverlaps.length === 0 && flowOcclusions.length === 0 && misalignedTableBars.length === 0;
            return { status: ok ? 'pass' : 'fail', svgTextOverlaps: svgTextOverlaps.slice(0, 8), flowOcclusions: flowOcclusions.slice(0, 8), misalignedTableBars };
        }""")
        report["checks"]["svgFlowAndAlignment"] = flow_align_check
        if flow_align_check["status"] != "pass":
            fail("svgFlowAndAlignment", flow_align_check)

        # Chart diversity, anti-duplicate-chart & anti-squished-temporal check
        div_cfg = cfg.get("chartDiversity", {})
        min_chart_types = int(div_cfg.get("minTypes", 2))
        min_temporal_h = int(div_cfg.get("minTemporalHeightPx", 135))
        div_check = page.evaluate("""([minTypes, minTempH]) => {
            const declared = [...document.querySelectorAll('[data-chart-type]')];
            const validTypes = new Set();
            const typeCounts = {};
            const details = [];
            const squishedTemporal = [];
            for (const el of declared) {
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden') continue;
                const r = el.getBoundingClientRect();
                const kind = (el.getAttribute('data-chart-type') || '').trim().toLowerCase();
                const area = Math.round(r.width * r.height);
                details.push({ kind, w: Math.round(r.width), h: Math.round(r.height), area });
                if (kind === 'temporal' && r.height < minTempH) {
                    squishedTemporal.push({ kind, h: Math.round(r.height), minRequired: minTempH });
                }
                if (r.width >= 160 && r.height >= 120 && area >= 22000) {
                    validTypes.add(kind);
                    typeCounts[kind] = (typeCounts[kind] || 0) + 1;
                }
            }
            const duplicates = Object.entries(typeCounts).filter(([, c]) => c > 1).map(([k, c]) => ({ kind: k, count: c }));
            const enforced = declared.length > 0;
            const ok = (!enforced || (validTypes.size >= minTypes && duplicates.length === 0)) && squishedTemporal.length === 0;
            return {
                status: ok ? 'pass' : 'fail',
                enforced,
                distinctCount: validTypes.size,
                distinctTypes: [...validTypes],
                duplicateTypes: duplicates,
                minRequired: minTypes,
                squishedTemporal,
                details
            };
        }""", [min_chart_types, min_temporal_h])
        report["checks"]["chartDiversity"] = div_check
        if div_check["status"] != "pass":
            fail("chartDiversity", div_check)

        # Chart optical aspect-ratio & golden-ratio proportion check (aesthetics/chart-proportions.json)
        prop_spec_path = ROOT / "aesthetics" / "chart-proportions.json"
        prop_bands = {}
        if prop_spec_path.exists():
            prop_bands = json.loads(prop_spec_path.read_text(encoding="utf-8")).get("plot_aspect_ratios", {})
        prop_check = page.evaluate("""(bands) => {
            const declared = [...document.querySelectorAll('[data-chart-type]')];
            const violations = [];
            const measured = [];
            for (const el of declared) {
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden') continue;
                const r = el.getBoundingClientRect();
                const kind = (el.getAttribute('data-chart-type') || '').trim().toLowerCase();
                if (r.width < 40 || r.height < 40) continue;
                const ratio = Number((r.width / r.height).toFixed(2));
                const band = bands[kind];
                measured.push({ kind, w: Math.round(r.width), h: Math.round(r.height), ratio });
                if (!band) continue;
                if (band.min_ratio && ratio < band.min_ratio) {
                    violations.push({ kind, issue: 'too_tall_stretched', ratio, minRatio: band.min_ratio, w: Math.round(r.width), h: Math.round(r.height) });
                }
                if (band.max_ratio && ratio > band.max_ratio) {
                    violations.push({ kind, issue: 'too_flat_squished', ratio, maxRatio: band.max_ratio, w: Math.round(r.width), h: Math.round(r.height) });
                }
                if (band.min_height_px && r.height < band.min_height_px) {
                    violations.push({ kind, issue: 'height_below_min', h: Math.round(r.height), minHeight: band.min_height_px });
                }
                if (band.max_height_px && r.height > band.max_height_px) {
                    violations.push({ kind, issue: 'height_above_max', h: Math.round(r.height), maxHeight: band.max_height_px });
                }
            }
            return {
                status: violations.length === 0 ? 'pass' : 'fail',
                measured,
                violations
            };
        }""", prop_bands)
        report["checks"]["chartProportions"] = prop_check
        if prop_check["status"] != "pass":
            fail("chartProportions", prop_check)

        # Universal automatic inner-panel dead-void detector (zero config needed):
        # Catches broken/empty sub-panels or panels using space-between/auto-margin that strand
        # a header at the top and content at the bottom with >56px empty holes.
        void_check = page.evaluate("""() => {
            const cands = [...document.querySelectorAll('section, article, [data-chart-type], .panel, .card, .module, .widget')];
            const voids = [];
            const checked = [];
            for (const el of cands) {
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
                const r = el.getBoundingClientRect();
                if (r.width < 200 || r.height < 140 || r.width > window.innerWidth * 0.88) continue;
                // Skip outer wing wrappers that contain >= 2 nested panels
                const nested = [...el.querySelectorAll('section, article, [data-chart-type], .panel, .card, .module, .widget')].filter(n => n !== el && n.getBoundingClientRect().height >= 100);
                if (nested.length >= 2) continue;
                // Skip large 3D/canvas focal stages
                const bigCanvas = [...el.querySelectorAll('canvas')].some(c => c.getBoundingClientRect().height >= 260);
                if (bigCanvas || el.getAttribute('data-chart-type') === '3d-globe') continue;

                const padT = parseFloat(cs.paddingTop) || 0;
                const padB = parseFloat(cs.paddingBottom) || 0;
                const kids = [...el.children].filter(ch => {
                    const kcs = getComputedStyle(ch);
                    if (kcs.display === 'none' || kcs.visibility === 'hidden' || parseFloat(kcs.opacity) === 0) return false;
                    if (kcs.position === 'absolute' || kcs.position === 'fixed') return false;
                    if (ch.getAttribute('aria-hidden') === 'true') return false;
                    const kr = ch.getBoundingClientRect();
                    return kr.width >= 20 && kr.height >= 8;
                }).map(ch => ch.getBoundingClientRect()).sort((a, b) => a.top - b.top);

                if (kids.length === 0) {
                    voids.push({ id: el.id || el.className.toString().slice(0, 32), issue: 'empty_panel', h: Math.round(r.height) });
                    continue;
                }
                let maxGap = 0;
                let curBottom = kids[0].bottom;
                for (let i = 1; i < kids.length; i++) {
                    const gap = kids[i].top - curBottom;
                    if (gap > maxGap) maxGap = gap;
                    if (kids[i].bottom > curBottom) curBottom = kids[i].bottom;
                }
                const topVoid = Math.max(0, (kids[0].top - r.top) - padT);
                const bottomVoid = Math.max(0, (r.bottom - curBottom) - padB);
                const label = (el.id || el.getAttribute('data-chart-type') || el.className.toString().slice(0, 32));
                checked.push({ label, h: Math.round(r.height), maxGap: Math.round(maxGap), topVoid: Math.round(topVoid), bottomVoid: Math.round(bottomVoid) });
                if (maxGap >= 56) {
                    voids.push({ label, issue: 'internal_dead_void', gapPx: Math.round(maxGap), panelH: Math.round(r.height) });
                } else if (r.height >= 170 && bottomVoid >= 72) {
                    voids.push({ label, issue: 'bottom_dead_void', bottomVoidPx: Math.round(bottomVoid), panelH: Math.round(r.height) });
                } else if (r.height >= 170 && topVoid >= 72) {
                    voids.push({ label, issue: 'top_dead_void', topVoidPx: Math.round(topVoid), panelH: Math.round(r.height) });
                }
            }
            return { status: voids.length === 0 ? 'pass' : 'fail', checkedCount: checked.length, voids };
        }""")
        report["checks"]["innerPanelVoid"] = void_check
        if void_check["status"] != "pass":
            fail("innerPanelVoid", void_check)

        # 3D Dark Globe optics check — applies ONLY to dark-surface 3D globe canvases,
        # never penalizing daylight wallboards or non-globe 2D topologies.
        optics_check = page.evaluate("""() => {
            const bgStr = getComputedStyle(document.body).backgroundColor || '';
            const m = bgStr.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/);
            if (m) {
                const bodyLum = (0.2126*Number(m[1]) + 0.7152*Number(m[2]) + 0.0722*Number(m[3])) / 255;
                if (bodyLum > 0.35) return { status: 'skip', reason: 'light/daylight wallboard surface' };
            }
            const globeCanvases = [...document.querySelectorAll('[data-chart-type="3d-globe"] canvas, canvas[data-chart-type="3d-globe"], canvas[data-globe]')].filter(c => {
                const r = c.getBoundingClientRect();
                return r.width >= 320 && r.height >= 320;
            });
            if (!globeCanvases.length) return { status: 'skip', reason: 'no 3d-globe canvas' };
            const c = globeCanvases[0];
            try {
                const ctx = c.getContext('2d');
                if (!ctx) return { status: 'skip', reason: 'non-2d canvas' };
                const w = c.width, h = c.height;
                const data = ctx.getImageData(0, 0, w, h).data;
                let sumLum = 0, bright = 0, vivid = 0, n = 0;
                const step = 4 * 6;
                for (let i = 0; i < data.length; i += step) {
                    const r = data[i], g = data[i+1], b = data[i+2], a = data[i+3];
                    if (a < 10) continue;
                    const lum = (0.2126*r + 0.7152*g + 0.0722*b) / 255;
                    const maxC = Math.max(r, g, b), minC = Math.min(r, g, b);
                    sumLum += lum;
                    if (lum >= 0.42) bright++;
                    if (maxC >= 165 && (maxC - minC) >= 55) vivid++;
                    n++;
                }
                const meanLum = n ? sumLum / n : 0;
                const brightRatio = n ? bright / n : 0;
                const vividRatio = n ? vivid / n : 0;
                const ok = meanLum <= 0.30 && brightRatio >= 0.008 && vividRatio >= 0.012;
                return {
                    status: ok ? 'pass' : 'fail',
                    meanLum: Number(meanLum.toFixed(4)),
                    brightRatio: Number(brightRatio.toFixed(4)),
                    vividRatio: Number(vividRatio.toFixed(4))
                };
            } catch (e) {
                return { status: 'skip', reason: String(e) };
            }
        }""")
        report["checks"]["globeOptics"] = optics_check
        if optics_check["status"] == "fail":
            fail("globeOptics", optics_check)

        # Universal automatic pixel-level visual gravity & optical balance check (视觉重心):
        # Detects off-balance panels (e.g. sparse left text vs bright right heatmap blocks,
        # corner-bunched scatters, or heavy left donut vs faint right legend) and tilted walls.
        vg_panels = page.evaluate("""() => {
            const seen = new Set();
            const out = [];
            for (const el of document.querySelectorAll('[data-chart-type]')) {
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
                const host = el.closest('section, article, .panel, .card, .module') || el;
                const r = host.getBoundingClientRect();
                if (r.width < 260 || r.height < 180) continue;
                const key = Math.round(r.x) + ',' + Math.round(r.y) + ',' + Math.round(r.width) + ',' + Math.round(r.height);
                if (seen.has(key)) continue;
                seen.add(key);
                const titleEl = host.querySelector('h2, h3, .panel-title, .card-title, .title');
                const title = ((titleEl && titleEl.textContent) || el.getAttribute('data-chart-type') || '').trim().slice(0, 42);
                out.push({
                    type: (el.getAttribute('data-chart-type') || '').trim().toLowerCase(),
                    title,
                    hx: r.x, hy: r.y, hw: r.width, hh: r.height
                });
            }
            return out;
        }""")
        if vg_panels:
            vg_check = compute_visual_gravity(page, native_png, vg_panels, native_vp["width"], native_vp["height"])
            report["checks"]["visualGravity"] = vg_check
            if vg_check["status"] != "pass":
                fail("visualGravity", vg_check)

        browser.close()

    report_path = out_dir / "gate-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--html", required=True, help="Path to built standalone wallboard HTML")
    ap.add_argument("--config", help="Path to JSON probe configuration")
    ap.add_argument("--out-dir", default="qa-gate", help="Directory for gate screenshots and gate-report.json")
    ap.add_argument("--viewport", help="Native viewport WxH (e.g. 1920x1080 or 5760x1080)")
    ap.add_argument("--narrow-viewport", help="Optional narrow viewport WxH (e.g. 1440x900)")
    ap.add_argument("--materials-toggle", help="CSS selector for materials on/off toggle button")
    ap.add_argument("--coincident-html", help="Optional coincident-coordinate negative fixture HTML")
    ap.add_argument("--empty-html", help="Optional empty-JSON negative fixture HTML")
    ap.add_argument("--chrome", help="Optional Chrome executable path")
    args = ap.parse_args()

    report = run_gate(args)
    print(json.dumps({
        "status": report["status"],
        "failures": report["failures"],
        "hierarchy": report["checks"].get("hierarchy", {}).get("summary"),
        "density": report["checks"].get("density", {}).get("containers"),
        "materialsDelta": report["checks"].get("materials", {}).get("delta"),
        "dragOrbit": report["checks"].get("dragOrbit"),
        "chartDiversity": report["checks"].get("chartDiversity"),
        "chartProportions": report["checks"].get("chartProportions"),
        "decorativeOrdinals": report["checks"].get("decorativeOrdinals"),
        "svgFlowAndAlignment": report["checks"].get("svgFlowAndAlignment"),
        "visualGravity": {
            "status": report["checks"].get("visualGravity", {}).get("status"),
            "canvas": report["checks"].get("visualGravity", {}).get("canvas"),
            "violations": report["checks"].get("visualGravity", {}).get("violations", []),
        } if "visualGravity" in report["checks"] else None,
        "globeOptics": report["checks"].get("globeOptics"),
        "screenshots": report["screenshots"],
    }, ensure_ascii=False))
    sys.exit(0 if report["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
