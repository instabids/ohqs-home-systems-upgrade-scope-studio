# OHQS Home Systems Upgrade Scope Studio (`v1.1.0`)

Offline-first, zero-cookie, zero-fetch, zero-`innerHTML` **Home Systems Upgrade Adaptive Scope Studio** for **Mini-Split HVAC, Tankless Water Heaters, Sump Pumps, and Whole-House Rewire** powered by **Open Home Quote Standard (OHQS) `v1.17.0`**:

- **All `95/95` Published Adaptive Trade Packs (`93` Live 5-Module Packs):** Spotlights Wave 24 (`mini_split.installation`, `tankless_water_heater.installation`, `sump_pump.installation`, `whole_house_rewire.replacement`) plus companion mechanical, electrical, and plumbing packs (`electrical_panel.replacement`, `hvac.replacement`, `ev_charger.installation`, `standby_generator.installation`, `plumbing.replacement`, `water_heater.replacement`) and every published OHQS `v1.17.0` pack.
- **`77/77` Flagship Municipal `.gov` Permit Overlays (`45` U.S. States + DC / `63` Cities, incl. Phoenix, AZ & Tampa, FL):** Automatically surfaces mechanical/electrical/plumbing permit checklists on heavy upgrade packs while streamlining low-permit service packs with a 1-tap toggle.
- **Strict `§3.5` Physical-Safety Boundaries:** Enforces closed-panel and dry-footing documentation across electrical and basement scopes (never open the panel door; never step into standing water near energized equipment).
- **4 Pure-Math Mechanical & Electrical Sizing Helpers (Zero Invented Prices):** Mini-split BTU/tonnage & zones, tankless peak GPM & BTU/hr temp-rise, sump pump GPH & vertical head lift, and whole-house 240V demand load estimation.
- **1-Tap `Send to Any Contractor` Exports:** Print/PDF (`@media print`), Markdown (`.md`), CSV (`.csv`), and JSON (`.json`) anonymous `Bidder A / Bidder B / Bidder C` comparison packets.

## Live Studio

- **GitHub Pages:** <https://instabids.github.io/ohqs-home-systems-upgrade-scope-studio/>

## Local Verification

```bash
python3 scripts/sync_systems_data.py
python3 tests/validate_systems_studio.py
```

## License

- Studio source code (`site/index.html`, `scripts/`, `tests/`): **MIT License** ([LICENSE](./LICENSE))
- Bundled OHQS `v1.17.0` trade packs & municipal `.gov` overlays (`site/systems-data.js`): **CC BY 4.0** ([DATA-LICENSE.md](./DATA-LICENSE.md))

*Disclaimer: Municipal permit summaries are informational public-record excerpts only and are not legal or engineering advice. InstaBids does not check, verify, or require contractor licenses or insurance.*
