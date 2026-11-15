# Ontario Water Service Sizing Calculator (OBC 7.6.3)

Totals fixture hydraulic loads from OBC 2024 Table 7.6.3.2.-A and sizes the water service and distribution piping from Appendix Table A-7.6.3.1 by street pressure and developed length — the same tables Ontario municipalities use on their water service sizing forms.

**Live web tool:** https://dust2engineering.github.io/ontario-water-service-sizing-calculator/web/

## How it works

- Add fixture counts (private or public values); the tool totals the fixture units and lists every service/distribution combination whose Table A-7.6.3.1 capacity covers the load at your length column.
- Developed length is rounded up to the next table column (12 m to 305 m); street pressure picks one of the three table ranges.
- Minimum service size NPS 3/4 (7.6.3.4.(1)); loads beyond the table require a detailed engineering design method.

## Data in this repository

- `water-service-data.json` — 21 common fixtures from Table 7.6.3.2.-A (private/public total FU), the complete Appendix Table A-7.6.3.1 (3 pressure ranges x all rows x 15 lengths), Table 7.6.3.4, and the governing rules, from the 2024 Compendium Part 7 and the City of Kingston OBC sizing form, checked 2026-11-15.
- `water_service.py` — command-line sizer using the same JSON (`--list` prints fixture keys).

## Command line

```bash
python3 water_service.py private 2 30 bath_group=2 kitchen_dom=1 washer_small=1 hose_half=1
```

## Worked examples

- [house-12fu.md](examples/house-12fu.md)
- [restaurant-38fu.md](examples/restaurant-38fu.md)

## Scope and limits

Preliminary design aid only. It does not replace the current Ontario Building Code, the Canadian Electrical Code or CSA B149.1, or the judgement of the designer of record. Verify all values against the Code in force for your project before submitting drawings for permit.

## About

Maintained by **Dust 2 Engineering Inc.** (Mississauga, Ontario) — building permit drawings
(architectural, HVAC, plumbing, sprinkler, electrical) for restaurants and small commercial
projects across the Greater Toronto Area, stamped by an Ontario P.Eng. Flat rate $3,500–$5,000.

Category: Plumbing. More free Ontario code tools: see the full index at
https://github.com/dust2engineering
