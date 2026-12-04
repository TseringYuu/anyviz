# Energy watch

An offline-first, synthetic monitoring wallboard. Open [index.html](index.html) directly. There is no server, install, cloud service, live data, or equipment control.

The intended reader is a shift operator viewing a 1920×1080 wall display. The first question is **what needs attention, where, and how current is the information?** The top band answers in words without hover, scrolling, or relying on color. The trace adds temporal context beneath it; simple measures and an event register come from the same accepted observation.

| Checkpoint (UTC) | What to see |
| --- | --- |
| 14:00:00 · No data | No known operating state; there is not even a known zero. |
| 14:00:10 · Normal | One accepted snapshot; no alerts in that observation. |
| 14:00:20 · Critical event | TX-07 is over 95 °C; two alerts with the critical incident ranked first. |
| 14:00:30–40 · Next steps | Duplicate and older packets do not replace the last accepted observation. |
| 14:00:50 · Source stale | Age is 30 s; keep the last known incident, two alerts and its values without calling them current. |
| 14:01:00 · Signal returns | Newer, fresh snapshot accepted. The critical incident has cleared, but the gateway warning remains. |
| 14:01:20 · All clear | No active alerts in the accepted observation. |

“Source as-of” is the accepted observation’s timestamp, not the replay cursor or browser time. The synthetic source normally samples every ten seconds. Freshness is **stale** when the replay cursor exceeds the latest accepted observation by more than 20 seconds; exactly 20 seconds is still current. A rejected duplicate or older packet cannot extend freshness or reopen a superseded incident. A new but still-old observation does not qualify as recovery. Null measures render as unavailable, not zero, and a missing register does not mean no alerts. The replay has no acknowledgement control: only the newest accepted snapshot determines whether an incident remains active. The fixture skips samples to simulate the outage and supplies explicit late packets. The chart does not join observations across the gap.

The page starts paused on the critical event. Use checkpoints, **Next step** or **Rewind** (returns to no data), or explicitly start play. Playback speed is relative to the authored replay tempo: at 1×, ten synthetic seconds advance per 1.25 seconds of viewing time. It does not change source timestamps or thresholds. Reduced-motion users get the same static evidence; a newly enabled reduced-motion preference pauses running playback, and hiding the tab also pauses. If the bundled scripts fail to load, the wallboard leaves state unknown.

All values in this specimen are not claims about real grid operations. The fixture is deliberately small, bounded and auditable; adding production observability, threshold configuration or infrastructure controls is outside scope.

## Source & checks

- `fixture.js`: authored observations, timestamps and checkpoints.
- `replay.js`: pure time, acceptance, freshness and severity model; usable from Node to test counterfactuals.
- `screen.js`: DOM and inline-SVG rendering of one described state at a time.
- `screen.css`: local wallboard styles.

From the repository root: `node --test examples/iot-energy/replay.test.cjs`.

Optional offline Chromium interaction check, with Python Playwright and Chrome already installed:

```sh
python3 examples/iot-energy/browser.test.py --screenshots /tmp/anyviz-energy-review
```
