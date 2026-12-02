#!/usr/bin/env python3
"""Launch budget maths for a small D2C brand on Meta.

Given a monthly ad budget, average order value and gross margin, it prints:
  - break-even ratio (store sales / ad spend) and a target ratio
  - the most you can pay for one order (break-even and target)
  - daily budget, and a suggested split between the test and scale campaigns
  - how many orders a day the budget buys at the target cost per order
  - how many ad sets the budget can feed while still getting enough orders
    to judge them (default: 8 orders per ad set in 3 days)

Usage:
  python3 launch_math.py --monthly-budget 90000 --aov 2400 --margin 0.55
  python3 launch_math.py --monthly-budget 90000 --aov 2400 --margin 0.55 \
      --other-costs 250 --target-buffer 1.3 --test-share 0.3 --currency Rs

All numbers are planning estimates. Replace them with real numbers after week one.
"""
import argparse
import math
import sys


def main():
    ap = argparse.ArgumentParser(description="Launch budget maths for a small D2C brand on Meta.")
    ap.add_argument("--monthly-budget", type=float, required=True, help="ad budget for the month")
    ap.add_argument("--aov", type=float, required=True, help="average order value, including tax as the store reports it")
    ap.add_argument("--margin", type=float, required=True, help="gross margin as a fraction, e.g. 0.55 (price minus product cost, over price)")
    ap.add_argument("--other-costs", type=float, default=0.0, help="cost per order outside product cost: shipping, payment fees, packaging, expected returns (default 0)")
    ap.add_argument("--target-buffer", type=float, default=1.3, help="target ratio = break-even ratio x this (default 1.3)")
    ap.add_argument("--test-share", type=float, default=0.3, help="share of daily budget for the test campaign (default 0.3)")
    ap.add_argument("--min-orders-3d", type=int, default=8, help="orders an ad set needs in 3 days before you judge or raise it (default 8)")
    ap.add_argument("--days", type=int, default=30, help="days in the month (default 30)")
    ap.add_argument("--currency", default="", help="label for money values, e.g. Rs, USD")
    a = ap.parse_args()

    if not (0 < a.margin < 1):
        print("--margin must be between 0 and 1, e.g. 0.55")
        return 1
    if a.monthly_budget <= 0 or a.aov <= 0 or a.days <= 0 or a.min_orders_3d <= 0:
        print("--monthly-budget, --aov, --days and --min-orders-3d must be above 0")
        return 1
    if not (0 <= a.test_share <= 1):
        print("--test-share must be between 0 and 1, e.g. 0.3")
        return 1
    c = (a.currency + " ") if a.currency else ""

    profit_per_order = a.aov * a.margin - a.other_costs
    if profit_per_order <= 0:
        print(f"Each order loses money before ads: {c}{a.aov:,.0f} x {a.margin:.0%} - {c}{a.other_costs:,.0f} = {c}{profit_per_order:,.0f}.")
        print("Fix price, product cost or shipping before spending on ads.")
        return 1

    breakeven_cpa = profit_per_order
    breakeven_ratio = a.aov / breakeven_cpa
    target_ratio = breakeven_ratio * a.target_buffer
    target_cpa = a.aov / target_ratio

    daily = a.monthly_budget / a.days
    test_daily = daily * a.test_share
    scale_daily = daily - test_daily
    orders_day = daily / target_cpa
    orders_3d = orders_day * 3
    max_adsets = max(0, math.floor(orders_3d / a.min_orders_3d))

    print("Launch maths (planning estimate)\n")
    print(f"Profit per order before ads:  {c}{profit_per_order:,.0f}  ({c}{a.aov:,.0f} x {a.margin:.0%} - {c}{a.other_costs:,.0f})")
    print(f"Break-even cost per order:    {c}{breakeven_cpa:,.0f}")
    print(f"Break-even ratio:             {breakeven_ratio:.2f}  (store sales / ad spend)")
    print(f"Target ratio (x{a.target_buffer}):".ljust(30) + f"{target_ratio:.2f}")
    print(f"Target cost per order:        {c}{target_cpa:,.0f}\n")
    print(f"Daily budget:                 {c}{daily:,.0f}")
    print(f"  Until the first ad graduates: all of it in the test campaign")
    print(f"  After that, test ({a.test_share:.0%}):     {c}{test_daily:,.0f}")
    print(f"  After that, scale ({1 - a.test_share:.0%}):    {c}{scale_daily:,.0f}\n")
    print(f"Orders a day at target cost:  {orders_day:.1f}  ({orders_3d:.1f} in 3 days)")
    shown = str(max_adsets) if max_adsets else "under 1"
    print(f"Ad sets the budget can judge: {shown}  (each needs {a.min_orders_3d}+ orders in 3 days)")
    if max_adsets == 0:
        print("\nRead: even one ad set will get fewer orders than you need to judge it in 3 days.")
        print("Run one broad ad set, judge on 7 days, and keep the creative count small (3-4 ads).")
    elif max_adsets == 1:
        print("\nRead: the budget supports one ad set at most. Run one broad ad set and test")
        print("creatives inside it. Do not split by audience or by collection yet.")
    elif max_adsets <= 3:
        print(f"\nRead: keep to {max_adsets} ad sets or fewer. More will split the orders too thin to judge.")
    else:
        print(f"\nRead: up to {max_adsets} ad sets can be judged. Fewer is still easier to read.")
    if a.margin < 0.4:
        print("Margin under 40%: lead with bundles, gifts and free shipping thresholds, not percentage discounts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
