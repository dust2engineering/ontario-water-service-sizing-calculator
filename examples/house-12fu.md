# Worked example 1 — house, 12.5 FU, mid-range pressure

Fixtures (private): 2 bathroom groups (2 × 3.6), kitchen sink 1.4, clothes
washer 1.4, hose bibb 2.5 → total **12.5 FU**. Street pressure 311–413 kPa,
developed length 30 m.

Table A-7.6.3.1 at the 30 m column: 3/4 / 1/2 serves 5 FU (too small),
**3/4 / 3/4 serves 17 FU** → service NPS 3/4, distribution NPS 3/4.

Command: `python3 water_service.py private 2 30 bath_group=2 kitchen_dom=1 washer_small=1 hose_half=1`
