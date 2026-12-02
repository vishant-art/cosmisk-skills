#!/usr/bin/env python3
"""Production plan arithmetic and assembly-map checks.

  output_plan.py plan --creators 5 --hooks-a 3 --hooks-b 2 --formats 11 \
      --fee-min 3000 --fee-max 5000 [--videos-per-creator 2] [--product-cost 0] \
      [--start 2026-10-07 --delivery-days 2 --deadline 2026-10-31]

      Prints outputs by layer, distinct creatives vs hook variants,
      creator cost per output, and a dated schedule worked forward from
      the alignment call, checked against the deadline.

  output_plan.py map ASSEMBLY_MAP.csv
      Columns: id, type, source, concept, look, hook_family, opening_hook,
               treatment, funnel
      Flags rows that share look + hook family + treatment, empty or
      descriptive hooks, and prints the funnel mix.

Standard library only. No network calls.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta

# (step, gap in days after previous step). "DELIVERY" is replaced by --delivery-days.
CHAIN = [
    ("Alignment call, checklist answered in writing", 0),
    ("Creators confirmed, shoot kits and b-roll list ready", 2),
    ("Hooks approved by brand, products ordered", 1),
    ("Products delivered to creators", "DELIVERY"),
    ("All shoots done (5 days from delivery)", 5),
    ("Raw footage checked, reshoots requested", 2),
    ("Batch 1 delivered: hero script outputs plus date-bound ads", 5),
    ("Brand feedback on batch 1 (one round)", 2),
    ("Batch 2 delivered: remaining outputs plus batch 1 fixes", 5),
]


def plan(a):
    ugc_a = a.creators * a.hooks_a
    ugc_b = a.creators * a.hooks_b if a.videos_per_creator >= 2 else 0
    total = ugc_a + ugc_b + a.formats
    distinct = a.creators * a.videos_per_creator + a.formats
    variants = total - distinct
    print("Outputs by layer")
    print(f"  Script A (hero): {a.creators} creators x {a.hooks_a} hooks = {ugc_a}")
    if ugc_b:
        print(f"  Script B:        {a.creators} creators x {a.hooks_b} hooks = {ugc_b}")
    print(f"  Format ads (in-house, no extra shoot): {a.formats}")
    print(f"  Total outputs: {total}  ({distinct} distinct creatives + {variants} hook variants)")
    ugc_share = (ugc_a + ugc_b) / total * 100 if total else 0
    print(f"  Mix: {ugc_a + ugc_b} UGC ({ugc_share:.0f}%), {a.formats} format ({100 - ugc_share:.0f}%)")

    vids = a.creators * a.videos_per_creator
    lo, hi = vids * a.fee_min, vids * a.fee_max
    print("\nCost")
    print(f"  Creator fees: {vids} videos x {a.fee_min:,.0f}-{a.fee_max:,.0f} = {lo:,.0f}-{hi:,.0f}")
    if total:
        print(f"  Creator cost per output: {lo / total:,.0f}-{hi / total:,.0f}")
    if a.product_cost:
        per = (f"; all-in per output {(lo + a.product_cost) / total:,.0f}-{(hi + a.product_cost) / total:,.0f}"
               if total else "")
        print(f"  Product cost (no brand credit): {a.product_cost:,.0f}{per}")
    else:
        print("  Product cost: 0 (brand credit assumed; confirm in the alignment checklist)")

    if a.start:
        d = date.fromisoformat(a.start)
        print("\nSchedule")
        for step, gap in CHAIN:
            gap = a.delivery_days if gap == "DELIVERY" else gap
            d = d + timedelta(days=gap)
            print(f"  {d.isoformat()}  {step}")
        if a.deadline:
            dl = date.fromisoformat(a.deadline)
            slack = (dl - d).days
            if slack < 0:
                print(f"\n  MISSES the deadline {dl} by {-slack} day(s). Cut scope, shorten approvals, or start earlier.")
                sys.exit(1)
            print(f"\n  Meets the deadline {dl} with {slack} day(s) to spare.")


def check_map(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]
    if not rows:
        print("no rows: the map needs a header and one row per finished output")
        sys.exit(1)
    problems = []
    groups = defaultdict(list)
    for r in rows:
        key = (r.get("look", "").lower(), r.get("hook_family", "").lower(), r.get("treatment", "").lower())
        if all(key):
            groups[key].append(r["id"])
        hook = r.get("opening_hook", "")
        if not hook:
            problems.append(f"{r['id']}: no opening hook")
        elif not any(q in hook for q in ['"', "“", "On-screen", "on-screen"]) and r.get("type", "").lower() == "ugc":
            problems.append(f"{r['id']}: UGC hook is a description; write the spoken line in quotes")
    for key, ids in groups.items():
        if len(ids) > 1:
            problems.append(f"{', '.join(ids)} share look/hook family/treatment {key}: fix in the map, not the edit")
    funnel = Counter(r.get("funnel", "").lower() for r in rows)
    types = Counter(r.get("type", "").lower() for r in rows)
    print(f"{len(rows)} rows: " + ", ".join(f"{k or '?'} {v}" for k, v in types.items()))
    print("funnel mix: " + ", ".join(f"{k} {funnel[k]}" for k in ("tof", "mof", "bof")))
    other = sum(v for k, v in funnel.items() if k not in ("tof", "mof", "bof"))
    if other:
        problems.append(f"{other} row(s) with a funnel value other than tof/mof/bof")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("\nmap passes the checks")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("plan", help="output count, cost per output, schedule")
    p.add_argument("--creators", type=int, required=True)
    p.add_argument("--videos-per-creator", type=int, default=2, choices=[1, 2], help="1 or 2 scripts per creator")
    p.add_argument("--hooks-a", type=int, default=3)
    p.add_argument("--hooks-b", type=int, default=2)
    p.add_argument("--formats", type=int, default=0, help="in-house format ads")
    p.add_argument("--fee-min", type=float, required=True, help="creator fee per video, low end")
    p.add_argument("--fee-max", type=float, required=True, help="creator fee per video, high end")
    p.add_argument("--product-cost", type=float, default=0)
    p.add_argument("--start", help="alignment call date, YYYY-MM-DD")
    p.add_argument("--delivery-days", type=int, default=2, help="days for products to reach creators")
    p.add_argument("--deadline", help="final delivery date, YYYY-MM-DD")
    m = sub.add_parser("map", help="check an assembly map CSV")
    m.add_argument("csv")
    a = ap.parse_args()
    if a.mode == "plan":
        plan(a)
    else:
        check_map(a.csv)


if __name__ == "__main__":
    main()
