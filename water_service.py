#!/usr/bin/env python3
"""Water service sizing — OBC 2024: Table 7.6.3.2.-A loads + Appendix Table A-7.6.3.1.
Usage: python3 water_service.py private|public RANGE(1|2|3) DEVELOPED_LENGTH_M fixture=count [...]
Ranges: 1 = 200-310 kPa, 2 = 311-413 kPa, 3 = over 413 kPa street pressure.
Fixture keys are printed with --list. Service pipe minimum NPS 3/4 (7.6.3.4.(1)).
"""
import json, os, sys

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "water-service-data.json")))
RANGES = ["200-310 kPa (30-45 psi)", "311-413 kPa (46-60 psi)", "over 413 kPa (over 60 psi)"]

def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--list":
        for f in DATA["fixtures_table_7_6_3_2_A_subset"]:
            print(f"{f['key']:16s} private={f['private_total_fu']} public={f['public_total_fu']}  {f['label']}")
        return
    if len(sys.argv) < 5:
        print(__doc__); return
    use, rng, length = sys.argv[1], RANGES[int(sys.argv[2]) - 1], float(sys.argv[3])
    fix = {f["key"]: f for f in DATA["fixtures_table_7_6_3_2_A_subset"]}
    col = "private_total_fu" if use == "private" else "public_total_fu"
    total = 0.0
    for arg in sys.argv[4:]:
        k, _, n = arg.partition("=")
        fu = fix[k][col]
        if fu is None:
            print(f"WARNING: {k} has no {use} value in Table 7.6.3.2.-A — skipped"); continue
        total += fu * float(n)
        print(f"  {fix[k]['label']}: {n} x {fu} = {fu * float(n):.2f} FU")
    print(f"Total hydraulic load: {total:.2f} FU")
    lengths = DATA["lengths_m"]
    ci = next((i for i, L in enumerate(lengths) if L >= length), None)
    if ci is None:
        print("Developed length beyond the table (305 m). Detailed engineering design required."); return
    print(f"Design length column: {lengths[ci]} m; street pressure range: {rng}")
    table = DATA["appendix_table_A_7_6_3_1"][rng]
    ok = [(combo, caps[ci]) for combo, caps in table.items() if caps[ci] >= total]
    if not ok:
        print("No table combination carries this load — detailed engineering design method required."); return
    for combo, cap in ok:
        print(f"  Service / distribution NPS {combo}: capacity {cap} FU OK")
    print(f"RESULT: smallest listed combination is NPS {ok[0][0]} (service / distribution), capacity {ok[0][1]} FU")

if __name__ == "__main__":
    main()
