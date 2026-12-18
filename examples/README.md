# Choose the work surface

[Open the offline inspection desk](index.html). All business data here is synthetic. These are authored examples, not benchmark recordings or live services.

| If the reader needs to… | Reference |
| --- | --- |
| Inspect one period, reconcile the numbers and export the exact rows | [FY 2025 operating review](report-studio/operating/index.html) · [source and tests](report-studio/operating/) |
| Know the highest-priority incident and whether that reading is still fresh | [Energy watch](iot-energy/index.html) · [replay contract](iot-energy/README.md) |
| Insert a fixed, publication-ready figure into a document | [Three-page publication edition](report-studio/index.html) · [six SVGs](report-studio/charts/) · [reproduction](report-studio/README.md) |

Open the HTML files directly: those three references use only local assets. No install or server is needed. For a simple localhost preview of all the examples, run `python3 -m http.server 8000 --bind 127.0.0.1` at the repository root and visit `http://127.0.0.1:8000/examples/`. Operating and publication use the three synthetic commerce CSVs at different grains; Energy Watch uses a separate, explicitly labeled equipment replay. The old FY paper is fixed artwork, not an adaptive reporting engine.

## Other visual studies

[Retail](ecommerce-retail/), [Finance](finance-trading/) and [City geography](city-geo/) remain multi-chart reference compositions. These three load pinned ECharts from its CDN and need network access. Geography additionally uses a local map file. None provides live business observations. The anyviz website's 3D city is a website identity, not a data-processing feature.

[Project overview](../README.md) · [Skill instructions](../skills/anyviz/SKILL.md)
