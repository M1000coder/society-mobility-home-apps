# Wave 3 — Society, Mobility & Home

**40 free, autonomous HTML apps** about society & rights, environment, mobility & travel, and home & family.
Every app is a single self-contained `.html` file: open it in any modern browser, including directly from
`file://` with no internet connection. No account, no ads, no tracking, no build step.

## Quick start

1. Open `index.html` and search the catalogue, **or** open any file in `apps/` directly.
2. Adjust the inputs — results update live. Each app has a real, specific calculation engine
   (deadline maths, AQI breakpoints, Shannon diversity, haversine + 2-opt routing, Naismith hiking pace,
   EV charging taper, solar geometry, …), not just a form.
3. **Save record** stores entries in your browser's `localStorage`; **Export/Import JSON** moves them anywhere.
4. To use on a phone, copy the folder (or a single app file) to the device and open it in the browser.

## The 40 apps

| # | App | Category | What it does |
|---|-----|----------|--------------|
| 1 | [Civic Steps](apps/01-civic-steps.html) | Society & Rights | Turn an administrative procedure into dated, checkable steps with business-day deadlines. |
| 2 | [Aid Navigator](apps/02-aid-navigator.html) | Society & Rights | Screen possible social aids with transparent, editable rules — then verify on official simulators. |
| 3 | [Housing Evidence](apps/03-housing-evidence.html) | Society & Rights | Build a dated, exportable evidence dossier for housing problems and follow-ups. |
| 4 | [Energy Label Lab](apps/04-energy-label.html) | Environment | Decode a home energy rating: class, yearly cost and CO₂ from kWh/m². |
| 5 | [Retrofit Planner](apps/05-retrofit-planner.html) | Environment | Prioritise home retrofit works by savings, payback and comfort — without sponsored advice. |
| 6 | [Carbon Ledger](apps/06-carbon-ledger.html) | Environment | A transparent personal carbon ledger with visible factors and reduction scenarios. |
| 7 | [Biodiversity Log](apps/07-biodiversity-log.html) | Environment | Log species counts and compute diversity (Shannon, richness, evenness) for a place over time. |
| 8 | [River Watch](apps/08-river-watch.html) | Environment | Score a simple river water sample and track trends — an educational index, not a lab result. |
| 9 | [Air Diary](apps/09-air-diary.html) | Environment | Convert PM2.5 / PM10 / NO₂ readings into an AQI-style band and a personal exposure diary. |
| 10 | [Heat Safety Planner](apps/10-heat-safety.html) | Environment | Heat index, shade/water planning and a check-in routine for hot days. |
| 11 | [Flood Ready](apps/11-flood-ready.html) | Environment | Estimate flood exposure at home and score your household readiness checklist. |
| 12 | [Vote Planner](apps/12-vote-planner.html) | Society & Rights | A non-partisan voting-day planner: registration checks, documents and time budget. |
| 13 | [Public Budget Explorer](apps/13-public-budget.html) | Society & Rights | Allocate a public budget, see per-person amounts and compare priorities transparently. |
| 14 | [Civic Report Desk](apps/14-civic-report.html) | Society & Rights | Draft and prioritise neighbourhood reports (potholes, lighting, dumping) with follow-up dates. |
| 15 | [Mutual Aid Matcher](apps/15-mutual-aid.html) | Society & Rights | Match neighbourhood needs and offers by category, distance and availability. |
| 16 | [Fact-Check Lab](apps/16-fact-check-lab.html) | Society & Rights | Slow down a viral claim: evidence quality, source diversity and what would change your mind. |
| 17 | [Worker Hours Check](apps/17-worker-hours.html) | Society & Rights | Check worked hours, overtime and rest with configurable thresholds you set from your contract. |
| 18 | [Consumer Shield](apps/18-consumer-shield.html) | Society & Rights | Track purchase dates, warranty windows and cooling-off countdowns with letter-ready summaries. |
| 19 | [City Access Audit](apps/19-city-access-audit.html) | Society & Rights | Audit a route or building for accessibility barriers with weighted scoring. |
| 20 | [School Access Plan](apps/20-school-access-plan.html) | Society & Rights | Map learning barriers to supports and review dates for an inclusive school plan. |
| 21 | [Multimodal Trip Compare](apps/21-multimodal-trip.html) | Mobility & Travel | Compare walk/bike/transit/car legs on time, cost and CO₂ with a Pareto-style ranking. |
| 22 | [Transit Headway Lab](apps/22-transit-headway.html) | Mobility & Travel | Generate a timetable from headways and estimate waiting time and connection buffers. |
| 23 | [Bike Route Safety](apps/23-bike-route-safety.html) | Mobility & Travel | Score a cycling route by protected lanes, traffic, junctions and climb. |
| 24 | [Parking Optimizer](apps/24-parking-optimizer.html) | Mobility & Travel | Hourly vs daily cap vs monthly pass: find the break-even point before you pay. |
| 25 | [Travel Budget FX](apps/25-travel-budget-fx.html) | Mobility & Travel | Multi-currency trip budget with daily burn rate and end-of-trip forecast. |
| 26 | [Itinerary Optimizer](apps/26-itinerary-optimizer.html) | Mobility & Travel | Order stops with nearest-neighbour + 2-opt on haversine distances. |
| 27 | [Offline Map Pack Planner](apps/27-offline-map-pack.html) | Mobility & Travel | Estimate map tile counts and storage for an offline area before you download anything. |
| 28 | [Hike Safety Planner](apps/28-hike-safety.html) | Mobility & Travel | Naismith pace, water, energy and daylight margin for a day hike. |
| 29 | [EV Charge Planner](apps/29-ev-charge-planner.html) | Mobility & Travel | Charging time with taper curve, cost and battery-friendly target charge. |
| 30 | [Carpool Matcher](apps/30-carpool-match.html) | Mobility & Travel | Detour, seats and fair cost split for a shared ride. |
| 31 | [Timezone Meeting Planner](apps/31-timezone-planner.html) | Mobility & Travel | Find humane meeting hours across time zones using your browser Intl data. |
| 32 | [Address Cleaner](apps/32-address-cleaner.html) | Mobility & Travel | Normalise a French-style address and score completeness before any official lookup. |
| 33 | [Room Layout Planner](apps/33-room-layout.html) | Home & Family | Check furniture fit, walkways and free floor area on a simple grid model. |
| 34 | [Solar Roof Estimator](apps/34-solar-roof.html) | Home & Family | Panels, yearly yield and payback from roof area, orientation and local sun hours. |
| 35 | [Water Leak Lab](apps/35-water-leak-lab.html) | Home & Family | Spot leaks from meter readings: night flow, daily use and cost of a drip. |
| 36 | [Waste Sort Lab](apps/36-waste-sort-lab.html) | Home & Family | Learn sorting rules with a quiz engine and track your diversion rate. |
| 37 | [Repair Café Decider](apps/37-repair-cafe.html) | Home & Family | Repair vs replace: cost, remaining life, parts availability and embodied carbon. |
| 38 | [Neighbour Lending](apps/38-neighbour-lending.html) | Home & Family | Lend tools and gear with due dates, condition notes and gentle overdue maths. |
| 39 | [Family Tree Explorer](apps/39-family-tree.html) | Home & Family | Generations, ancestor counts and relationship distance on a simple pedigree model. |
| 40 | [Sunlight Rooms](apps/40-sunlight-rooms.html) | Home & Family | Solar altitude, shadow length and daylight hours for a latitude and date. |

## Design rules

- **Offline & private by construction:** zero network calls (enforced by the test suite), data never leaves the device.
- **Accessible & responsive:** skip link, labelled inputs, `aria-live` results, visible focus, dark-mode support, works at phone width, printable.
- **Own identity per app:** distinct name, icon and colour; generic inspiration only, no copied brands or code.
- **Honest limits:** rights/aid/health-adjacent apps are educational simulations with stated assumptions.
  They are **not legal or medical advice**; each app names the official source to verify with
  (e.g. service-public.fr, mesdroitssociaux.gouv.fr, france-renov.gouv.fr, ADIL, Vigicrues/Géorisques).

## Optional APIs — deliberately not integrated

The catalogue research verified free APIs, but this wave integrates **none**, so the MIT bundle stays clean:

- **Base Adresse Nationale (data.gouv.fr)** — no key, Licence Ouverte 2.0: compatible; Address Cleaner documents it as an optional official check and sends nothing.
- **OpenStreetMap data** — ODbL with attribution/share-alike; public tile servers forbid bulk offline downloading, so Offline Map Pack only *estimates* pack size.
- **Open-Meteo free tier** — **non-commercial only**, which conflicts with an MIT redistribution promise: excluded.
- **ADEME open data (DPE, Base Carbone)** — reusable with attribution; factors here are stated in-app as educational approximations instead of live calls.

Any future online feature must keep the local fallback and re-verify price/licence on the official site.

## Tests

```bash
node tests/run.mjs   # 563 checks: 2 engine cases per app + sample smoke + offline/a11y/import-export/anonymisation scans
python3 tools/build.py  # regenerate apps/, index.html and manifest.json from tools/specs.py
```

See `TEST_REPORT.md` for the latest run and `manifest.json` for machine-readable metadata.

## Licence

MIT — see `LICENSE`. Free to use, copy, modify and redistribute, including commercially.
