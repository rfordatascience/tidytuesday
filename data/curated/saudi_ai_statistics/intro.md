This week we're exploring Saudi Arabia AI Statistics 2026, an open dataset of official Saudi artificial-intelligence indicators compiled by [SaudiWe](https://saudiwe.com/en/data/) from primary government and regulatory sources. The dataset is archived on Zenodo with DOI [10.5281/zenodo.25190857](https://doi.org/10.5281/zenodo.25190857) and documented on the [SaudiWe open-data portal](https://saudiwe.com/en/data/) and the [bilingual statistics page](https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/).

The data describe how AI is spreading through Saudi Arabia's economy: business registrations in AI, cloud computing and cybersecurity (Ministry of Commerce, Q3 2026); public awareness of AI (SDAIA's State of AI study: 84% of Saudis surveyed know what AI is, 74% know real-world uses); establishment adoption measured by GASTAT (33.1% of internet-using establishments used AI in 2025, up from 27.6% in 2024; 61.1% in the ICT sector); national training volumes (1.2M+ people trained under SAMAI); and government readiness (90% of government bodies have an AI strategy).

Two tidy tables are provided: `saudi_ai_indicators.csv` — one row per indicator-year (15 rows). `saudi_ai_events.csv` — dated policy and ecosystem events (5 rows), including WhatsApp's December 2026 restriction on general-purpose AI assistants and the UK CMA case it triggered.

Every row carries its primary source and a link to the source document, so any figure can be traced back to the official release.

> 84% of Saudis surveyed know what AI is, while 33.1% of internet-using establishments used AI in 2025.
>
> — SDAIA State of AI study; GASTAT establishment ICT survey

### Questions to Explore

- How large is the gap between public AI awareness (84%) and measured establishment adoption (33.1%)?
- Which registration category is growing fastest — AI, cloud, or cybersecurity?
- How does ICT-sector adoption (61.1%) compare with the economy-wide rate, and what would convergence look like?
- Government readiness (90–97%) vs. private establishment adoption (33.1%): where is the adoption frontier?

### Cleaning

`cleaning.py` documents the full provenance and reshaping: values are transcribed from the published dataset without imputation; where a source publishes two years (GASTAT establishment AI use), both appear as separate rows; published year-on-year changes are kept in `change_note` rather than back-computing unpublished prior-year counts.

### Licence and Citation

CC BY 4.0. Please cite: SaudiWe (2026), *Saudi Arabia AI Statistics 2026*, https://doi.org/10.5281/zenodo.25190857 — data portal: https://saudiwe.com/en/data/

Image credit: SaudiWe, CC BY 4.0.
