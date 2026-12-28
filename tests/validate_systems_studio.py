#!/usr/bin/env python3
"""Validate ohqs-home-systems-upgrade-scope-studio bundled OHQS v1.17.0 data (95/93/77), Wave 24 packs, widened §3.5 safety, DOM safety, and link hygiene."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

EXCLUDED_STATES = {"UT", "NJ", "CT", "RI", "ID"}
REQUIRED_WAVE24_PACKS = {
    "mini_split.installation",
    "tankless_water_heater.installation",
    "sump_pump.installation",
    "whole_house_rewire.replacement",
}
REQUIRED_COMPANION_PACKS = {
    "electrical_panel.replacement",
    "hvac.replacement",
    "ev_charger.installation",
    "standby_generator.installation",
    "plumbing.replacement",
    "water_heater.replacement",
}
REQUIRED_LINKS = [
    "https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder",
    "https://instabids.ai/us/tools/contractor-written-scope-and-change-order-builder",
    "https://instabids.ai/us/building-permits",
    "https://instabids.ai/us/scope-checklists/coverage",
    "https://instabids.ai",
]
WIDENED_UNSAFE_PAT = re.compile(
    r"(?<!never\s)(?<!not\s)(?<!don't\s)(?:open\s+(?:only\s+)?the\s+(?:hinged\s+)?(?:outer\s+)?(?:hinged\s+)?(?:panel|breaker|door)|open\s+the\s+panel|open\s+the\s+breaker|remove\s+the\s+panel\s+cover)"
    r"|inside\s+the\s+breaker"
    r"|(?<!nunca\s)(?<!no\s)(?<!sin\s)(?:abra\s+(?:solo\s+)?la\s+puerta|abrir\s+(?:la\s+puerta\s+del\s+|el\s+)?panel)"
    r"|dentro\s+del\s+panel"
    r"|walk\s+slowly\s+from\s+the\s+leak\s+origin\s+through\s+every\s+wet\s+room"
    r"|recorra\s+lentamente\s+desde\s+el\s+origen\s+de\s+la\s+fuga\s+por\s+cada\s+habitaci"
    r"|with\s+outer\s+door\s+open|con\s+la\s+puerta\s+abatible\s+abierta"
    r"|read\s+the\s+(?:rating|number)\s+(?:stamped|printed)\s+on\s+the\s+main\s+(?:breaker|shutoff)"
    r"|lea\s+el\s+(?:valor|número)\s+(?:grabado|impreso)\s+en\s+(?:la\s+palanca\s+del|el)\s+interruptor\s+principal"
    r"|count\s+breaker\s+handles\s+visible\s+inside\s+the\s+outer\s+door"
    r"|cuente\s+los\s+interruptores\s+visibles\s+dentro\s+de\s+la\s+puerta\s+exterior"
    r"|printed\s+on\s+top\s+switch|if\s+visible\s+on\s+handle|if\s+printed\s+on\s+main\s+breaker"
    r"|brand\s+on\s+the\s+panel\s+door\s+label",
    re.I,
)


def main() -> None:
    data_js = (SITE / "systems-data.js").read_text(encoding="utf-8")
    marker = "window.OHQS_SYSTEMS_DATA = "
    idx = data_js.index(marker)
    bundle = json.loads(data_js[idx + len(marker):].strip().rstrip(";"))

    trades = bundle["trades"]
    overlays = bundle["overlays"]
    assert bundle["ohqs_version"] == "1.17.0"
    assert len(trades) == 95, f"Expected 95 published trades, got {len(trades)}"
    trade_ids = {t["pack_id"] for t in trades}
    assert REQUIRED_WAVE24_PACKS.issubset(trade_ids), f"Missing Wave 24 packs: {REQUIRED_WAVE24_PACKS - trade_ids}"
    assert REQUIRED_COMPANION_PACKS.issubset(trade_ids), f"Missing companion packs: {REQUIRED_COMPANION_PACKS - trade_ids}"

    for t in trades:
        assert t["complexity_tier"] in {"light", "standard", "heavy"}
        assert t["permit_relevance"] in {"none", "conditional", "typical"}

    five_mod = [t for t in trades if t["has_five_module"]]
    assert len(five_mod) == 93, f"Expected 93 5-module packs, got {len(five_mod)}"
    for t in five_mod:
        assert len(t["scope_items"]) > 0 and len(t["exclusions"]) > 0

    assert len(overlays) == 77
    ov_ids = {o["overlay_id"] for o in overlays}
    assert "az-phoenix__work-exempt-from-permit-building-and-electrical" in ov_ids
    assert "fl-tampa__work-exempt-and-express-permits" in ov_ids

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 46 and "DC" in states and len(cities) == 63
    assert not (states & EXCLUDED_STATES)

    for o in overlays:
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        assert len(o["source_urls"]) >= 1

    html = (SITE / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for forbidden in ("innerHTML", "outerHTML", "document.write", "insertAdjacentHTML", "localStorage", "sessionStorage", "document.cookie", "indexedDB", "fetch("):
        assert forbidden not in html, f"Forbidden token {forbidden!r} in site/index.html"

    assert "Send to Any Contractor" in html
    assert "complexity_tier" in html and "permit_relevance" in html
    assert "Bidder A" in html and "Bidder B" in html and "Bidder C" in html
    assert "@media print" in html
    assert "never open the panel door" in html.lower()

    for label, text in (("site/index.html", html), ("README.md", readme), ("site/systems-data.js", data_js)):
        assert not WIDENED_UNSAFE_PAT.search(text), f"Widened §3.5 unsafe instruction in {label}"
        assert not re.search(r"\$\d", text), f"Unexpected dollar figure in {label}"
        assert "instabids.ai/r/" not in text, f"Unprefixed /r/ URL in {label}"
        assert "cornell" not in text.lower(), f"Cornell mention in {label}"

    for label, text in (("site/index.html", html), ("README.md", readme)):
        scrubbed = text.replace("InstaBids does not check, verify, or require contractor licenses or insurance.", "")
        for banned in (
            r"\bpilot\b", r"\bnon-pilot\b", r"\bbacked by\b", r"\bvetted\b", r"\bverified\b",
            r"\bapproved\b", r"\blicensed\b", r"\bcheapest\b", r"\blowest\b", r"\bguarantees?\b", r"\bguaranteed\b",
        ):
            assert not re.search(banned, scrubbed, flags=re.I), f"Banned wording {banned} in {label}"

    for url in REQUIRED_LINKS:
        assert url in html, f"Missing required canonical link {url}"

    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on {tag}"

    print(
        f"SYSTEMS_STUDIO_OK trades={len(trades)} five_module={len(five_mod)} "
        f"overlays={len(overlays)} jurisdictions={len(states)} cities={len(cities)} "
        f"wave24=4/4 companion=6/6 zero_fetch=true zero_innerHTML=true"
    )


if __name__ == "__main__":
    main()
