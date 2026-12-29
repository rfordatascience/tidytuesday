#!/usr/bin/env python3
"""TidyTuesday cleaning script: Saudi Arabia AI Statistics 2026.

Provenance
----------
Source dataset: Saudi Arabia AI Statistics 2026 (SaudiWe, CC BY 4.0),
DOI 10.5281/zenodo.25190857 — a compilation of primary official Saudi
statistics (Ministry of Commerce via SPA, SDAIA, GASTAT, UK CMA, Meta).
Canonical page: https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/
Open-data portal: https://saudiwe.com/en/data/

This script downloads the published CSV (from the source repository
below; the same file is archived under the DOI above) and reshapes it
into two tidy tables:

1. saudi_ai_indicators.csv — one row per indicator-year for the numeric
indicators (registrations, awareness, training, adoption). Where an
official source publishes two years (GASTAT establishment AI use:
27.6% in 2024, 33.1% in 2025), both years appear as separate rows.
Year-on-year changes published by the source are kept in `change_note`
rather than back-computing unpublished prior-year counts.
2. saudi_ai_events.csv — one row per dated policy/ecosystem event.

No values are imputed or derived; every number is transcribed from the
source dataset, which cites its primary source per row.
"""

import csv
import re
import urllib.request
from pathlib import Path

SRC_URL = "https://raw.githubusercontent.com/saudiwe/saudi-arabia-ai-statistics-2026/main/saudi-arabia-ai-statistics-2026.csv"
SRC = Path(__file__).resolve().parent / "saudi-arabia-ai-statistics-2026.csv"
OUT = Path(__file__).resolve().parent

# indicator -> (tidy name, category, unit)
NUMERIC = {
    "AI-related business registrations (active)": ("ai_business_registrations", "business_registrations", "count"),
    "Cloud computing business registrations (active)": ("cloud_business_registrations", "business_registrations", "count"),
    "Cybersecurity business registrations (active)": ("cybersecurity_business_registrations", "business_registrations", "count"),
    "Know what AI is (% of Saudis surveyed)": ("know_what_ai_is", "public_awareness", "percent"),
    "Know real-world AI uses (% of Saudis surveyed)": ("know_real_world_ai_uses", "public_awareness", "percent"),
    "People trained under SAMAI": ("people_trained_samai", "training", "count"),
    "Total AI training beneficiaries": ("total_training_beneficiaries", "training", "count"),
    "Tech graduates 2021-2025": ("tech_graduates_2021_2025", "talent", "count"),
    "AI talent density growth (% per year)": ("ai_talent_density_growth", "talent", "percent_per_year"),
    "Government bodies with an AI strategy (%)": ("gov_bodies_ai_strategy", "government", "percent"),
    "Government bodies using or developing AI (%)": ("gov_bodies_using_or_developing_ai", "government", "percent"),
    "AI use among internet-using establishments (%)": ("establishment_ai_use", "establishment_adoption", "percent"),
    "AI use in ICT sector (%)": ("ict_sector_ai_use", "establishment_adoption", "percent"),
    "HUMAIN+ Riyadh learner places per year": ("humain_plus_places_per_year", "training", "count"),
}

EVENTS = {
    "WhatsApp general-purpose AI assistants enforcement date": "whatsapp_ai_enforcement",
    "Twin WhatsApp assistant deadline outside EEA/Turkey/Brazil": "twin_whatsapp_deadline",
    "UK CMA WhatsApp AI case opened": "uk_cma_whatsapp_case_opened",
    "HUMAIN+ launch date": "humain_plus_launch",
    "Muse Gulf launch date": "muse_gulf_launch",
}


def year_of(as_of: str) -> int:
    return int(as_of[:4])


def main() -> None:
    if not SRC.exists():
        urllib.request.urlretrieve(SRC_URL, SRC)
    with SRC.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    indicators, events = [], []
    for r in rows:
        name = r["statistic"]
        if name in NUMERIC:
            tidy, category, unit = NUMERIC[name]
            indicators.append({
                "indicator": tidy,
                "indicator_label": name,
                "category": category,
                "year": year_of(r["as_of"]),
                "value": r["value"],
                "unit": unit,
                "change_note": r["change"],
                "source": r["source"],
                "source_url": r["source_url"],
                "as_of": r["as_of"],
            })
            # GASTAT publishes both years for establishment AI use
            m = re.match(r"([\d.]+)% in (\d{4})", r["change"] or "")
            if name == "AI use among internet-using establishments (%)" and m:
                indicators.append({
                    "indicator": tidy,
                    "indicator_label": name,
                    "category": category,
                    "year": int(m.group(2)),
                    "value": m.group(1),
                    "unit": unit,
                    "change_note": "",
                    "source": r["source"],
                    "source_url": r["source_url"],
                    "as_of": m.group(2),
                })
        elif name in EVENTS:
            events.append({
                "event": EVENTS[name],
                "event_label": name,
                "date": r["value"],
                "source": r["source"],
                "source_url": r["source_url"],
                "as_of": r["as_of"],
            })
        else:
            raise ValueError(f"Unmapped statistic: {name}")

    indicators.sort(key=lambda d: (d["category"], d["indicator"], d["year"]))
    events.sort(key=lambda d: d["date"])

    ind_fields = ["indicator", "indicator_label", "category", "year", "value", "unit", "change_note", "source", "source_url", "as_of"]
    with (OUT / "saudi_ai_indicators.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ind_fields)
        w.writeheader()
        w.writerows(indicators)

    ev_fields = ["event", "event_label", "date", "source", "source_url", "as_of"]
    with (OUT / "saudi_ai_events.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ev_fields)
        w.writeheader()
        w.writerows(events)

    print(f"indicators: {len(indicators)} rows; events: {len(events)} rows")


if __name__ == "__main__":
    main()
