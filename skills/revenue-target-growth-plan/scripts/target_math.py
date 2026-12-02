#!/usr/bin/env python3
"""Turn a monthly revenue target into the daily numbers it needs.

Prints, for one month:
  - store sales needed per day
  - ad spend needed per day and per month at each ratio you give (store sales / ad spend)
  - profit check against the break-even ratio
  - orders and units needed (from average order value and units per order)
  - stock gap, the day stock runs out at the target pace, and the last date to
    place a reorder so it lands by then (from lead time)
  - new ads needed per week to keep enough winners live
  - gap against the best run the account has already proved

Example:
  python3 target_math.py --target 6000000 --days 28 --ratios 2.8,3.2,3.5 \\
      --breakeven 2.7 --aov 1050 --units-per-order 1.8 \\
      --stock 9000 --lead-days 45 --month-start 2027-02-01 \\
      --winners 7 --ad-life-days 18 --hit-rate 0.2 \\
      --proven-daily-sales 150000 --proven-ratio 2.8

Standard library only. Any currency.
"""
import argparse
import datetime as dt
import math


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", type=float, required=True, help="store sales target for the month")
    ap.add_argument("--days", type=int, default=30, help="days in the month (default 30)")
    ap.add_argument("--ratios", default="3.0", help="comma list of store sales / ad spend ratios to plan at")
    ap.add_argument("--breakeven", type=float, help="blended break-even ratio (see offer-break-even-per-order)")
    ap.add_argument("--aov", type=float, help="average order value actually paid")
    ap.add_argument("--units-per-order", type=float, default=1.0)
    ap.add_argument("--stock", type=float, help="units on hand or confirmed to land before the month")
    ap.add_argument("--lead-days", type=int, help="supplier lead time in days")
    ap.add_argument("--month-start", help="YYYY-MM-DD, first day of the target month")
    ap.add_argument("--winners", type=float, help="proven ads you want live at any time")
    ap.add_argument("--ad-life-days", type=float, help="days a winning ad lasts at this spend before it tires")
    ap.add_argument("--hit-rate", type=float, help="share of new ads that become winners (e.g. 0.2 = 1 in 5)")
    ap.add_argument("--proven-daily-sales", type=float, help="best sustained daily store sales so far")
    ap.add_argument("--proven-ratio", type=float, help="ratio during that best run")
    a = ap.parse_args()

    daily = a.target / a.days
    print(f"Target {a.target:,.0f} in {a.days} days = {daily:,.0f} store sales a day")
    print()
    print("Ad spend needed:")
    ratios = [float(x) for x in a.ratios.split(",")]
    if any(r <= 0 for r in ratios) or a.days <= 0:
        ap.error("--ratios and --days must be above 0")
    for r in ratios:
        spend = daily / r
        line = f"  at {r:.2f}: {spend:,.0f} a day, {spend * a.days:,.0f} for the month"
        if a.breakeven:
            margin = r - a.breakeven
            if margin <= 0:
                line += f"  -> at or below break-even {a.breakeven:.2f}: no profit"
            else:
                line += f"  -> {margin:.2f} above break-even {a.breakeven:.2f}"
        print(line)

    if a.aov:
        orders = a.target / a.aov
        units = orders * a.units_per_order
        print()
        print(f"Orders: {orders:,.0f} in the month ({orders / a.days:,.0f} a day) at average order {a.aov:,.0f}")
        print(f"Units:  {units:,.0f} at {a.units_per_order:g} units per order")
        if a.stock is not None:
            gap = units - a.stock
            if gap > 0:
                print(f"Stock:  {a.stock:,.0f} on hand covers {a.stock / units * a.days:,.0f} days; short by {gap:,.0f} units")
            else:
                print(f"Stock:  {a.stock:,.0f} covers the month with {-gap:,.0f} spare")
            if a.lead_days and a.month_start and units > 0:
                start = dt.date.fromisoformat(a.month_start)
                # Stock lasts stock / (units per day) days from the month start; the reorder must land by then.
                runs_out = start + dt.timedelta(days=math.floor(a.stock / (units / a.days)))
                order_by = runs_out - dt.timedelta(days=a.lead_days)
                print(f"Reorder: stock runs out around {runs_out} at this pace; to land by then, "
                      f"order by {order_by} ({a.lead_days} days lead time)")

    if a.winners and a.ad_life_days and a.hit_rate:
        replaced_per_week = a.winners / (a.ad_life_days / 7)
        new_per_week = replaced_per_week / a.hit_rate
        print()
        print(f"Creative: {a.winners:g} winners live, each lasting {a.ad_life_days:g} days, "
              f"means {replaced_per_week:.1f} new winners a week.")
        print(f"          At a {a.hit_rate:.0%} hit rate that is about {math.ceil(new_per_week)} new ads a week.")

    if a.proven_daily_sales:
        print()
        pace = a.proven_daily_sales * a.days
        print(f"Best proven run: {a.proven_daily_sales:,.0f} a day = {pace:,.0f} a month "
              f"({pace / a.target:.0%} of target)"
              + (f" at ratio {a.proven_ratio:.2f}" if a.proven_ratio else ""))
        if pace < a.target:
            print(f"Gap to close: {daily - a.proven_daily_sales:,.0f} a day above anything the account has shown.")


if __name__ == "__main__":
    main()
