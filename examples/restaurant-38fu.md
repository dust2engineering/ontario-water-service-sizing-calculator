# Worked example 2 — small restaurant, 38 FU, low pressure

Public-use fixtures totalling **38 FU** (e.g., 4 flush-tank water closets at
2.2, 4 lavatories at 2.0, a commercial kitchen sink at 4.0, plus showers,
service sink and hose bibb). Street pressure 200–310 kPa, developed length 46 m.

At the 46 m column: 1 / 1 serves 20 FU (too small); **1-1/2 / 1-1/4 serves
exactly 38 FU** → service NPS 1-1/2, distribution NPS 1-1/4.

Command: `python3 water_service.py public 1 46 wc_tank_low=4 lavatory=4 kitchen_com=1 shower=2 service_sink=1 hose_34=1`
(4×2.2 + 4×2.0 + 4.0 + 2×4.0 + 3.0 + 6.0 = 37.8 FU ≈ 38 FU)
