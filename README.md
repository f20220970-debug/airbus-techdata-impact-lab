# Airbus Tech-Data Impact Lab

Built for **Airbus India's Technical Data Analyst role**. All data is **simulated**; no Airbus documentation is used.

Question: when a design change (mod / service bulletin) changes a part, which maintenance-manual (AMM) tasks need updating, and for which aircraft configurations?

| Result (simulated) | |
| --- | --- |
| Parts / AMM tasks / mods | 3,000 / 6,000 / 150 across 7 ATA chapters (21, 24, 27, 29, 32, 36, 49) |
| Impacts found via part-to-task links (SQL) | **374 mod-task impacts**, median 3 tasks per mod (max 7) |
| Most impacted chapter | ATA 21 Air Conditioning (69 tasks) |
| Configuration applicability | 73 of 150 mods apply only to pre-mod aircraft, so the manual needs configuration-specific content |

Run: `pip install pandas numpy duckdb pytest && python run.py && pytest -q`
