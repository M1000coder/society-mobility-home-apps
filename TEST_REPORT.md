# Test report — Wave 3

- Command: `node tests/run.mjs`
- Result: **563 passed, 0 failed** across **40 apps**
- Per app: 2 known-answer engine cases (80 total), sample-input smoke (verdict + finite numeric output),
  viewport, skip link, aria-live, localStorage, import/export presence, zero external calls
  (no http src/href, no fetch/XHR), anonymisation scan.
- Catalogue: index lists exactly 40 apps and is searchable.
- Regeneration: `python3 tools/build.py` rebuilds all apps, `index.html` and `manifest.json` deterministically from `tools/specs.py`.

## Not verified

- No real-browser or iPhone visual pass was run in this environment; layout is responsive CSS with
  system fonts, but a human device check is still recommended before publication.
- Calculation factors (emissions, AQI breakpoints, taper curves, solar geometry) are documented
  educational approximations, not certified measurements.
