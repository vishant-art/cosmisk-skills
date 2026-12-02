#!/usr/bin/env python3
"""Visitors needed per side before a site A/B test can be trusted.

Two-sided test on two conversion rates (standard formula, normal approximation).
Prints visitors per side, total, and how many days that takes at your traffic.

Examples:
  python3 ab_sample_size.py --base 0.02 --lift 0.5 --daily-visitors 300
  python3 ab_sample_size.py --base 0.06 --lift 0.2 --daily-visitors 300 --power 0.8 --alpha 0.05

--base   current conversion rate of the step you measure (0.02 = 2%)
--lift   relative change you want to detect (0.5 = +50%, so 2% -> 3%)

Use an earlier step (add-to-cart) as the early read when purchases are too few:
its higher base rate needs far fewer visitors. Standard library only.
"""
import argparse
import math
from statistics import NormalDist


def per_side(p1, lift, alpha, power):
    p2 = p1 * (1 + lift)
    pbar = (p1 + p2) / 2
    za = NormalDist().inv_cdf(1 - alpha / 2)
    zb = NormalDist().inv_cdf(power)
    num = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p2 - p1) ** 2), p2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", type=float, required=True, help="current rate, e.g. 0.02")
    ap.add_argument("--lift", type=float, required=True, help="relative lift to detect, e.g. 0.5")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--daily-visitors", type=float, help="visitors a day that reach the tested page (both sides together)")
    a = ap.parse_args()
    if not (0 < a.base < 1):
        ap.error("--base must be a rate between 0 and 1, e.g. 0.02 for 2%")
    if a.lift == 0 or not (0 < a.base * (1 + a.lift) < 1):
        ap.error("--lift must be non-zero and keep the new rate between 0 and 1, e.g. 0.5 for +50%")
    if not (0 < a.alpha < 1) or not (0 < a.power < 1):
        ap.error("--alpha and --power must be between 0 and 1")
    n, p2 = per_side(a.base, a.lift, a.alpha, a.power)
    print(f"From {a.base:.2%} to {p2:.2%} ({a.lift:+.0%}): {n:,} visitors per side, {2 * n:,} in total")
    if a.daily_visitors:
        days = 2 * n / a.daily_visitors
        print(f"At {a.daily_visitors:,.0f} visitors a day that takes about {math.ceil(days)} days.")
        if days > 28:
            print("Longer than four weeks: run one test at a time, test a bigger change, or read an earlier step.")


if __name__ == "__main__":
    main()
