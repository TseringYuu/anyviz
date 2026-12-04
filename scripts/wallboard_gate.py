#!/usr/bin/env python3
"""Unified real-browser delivery gate for AnyViz 1.1.0 analytical and monitoring wallboards.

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
        "screenshots": report["screenshots"],
    }, ensure_ascii=False))
    sys.exit(0 if report["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
