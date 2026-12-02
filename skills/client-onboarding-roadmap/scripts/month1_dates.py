#!/usr/bin/env python3
"""Turn the month-1 onboarding steps into real dates.

  month1_dates.py --onboard 2026-11-03 [--feedback-days 2] [--samples-days 3]
                  [--batch-days 7] [--shoot-gap 4] [--edit-days 10]
                  [--months 6] [--bill-every 3]

Prints: sample scripts due, full batch approved, shoot day (invoicing
starts), editing and posting window, then the start date of each month
of the engagement and the billing dates (every --bill-every months from
the shoot day). Standard library only.
"""
import argparse
import calendar
from datetime import date, timedelta


def add_months(d, n):
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--onboard", required=True, help="onboarding call date, YYYY-MM-DD")
    ap.add_argument("--samples-days", type=int, default=3, help="days from call to 3 sample scripts (2-3)")
    ap.add_argument("--feedback-days", type=int, default=2, help="days the client takes to give feedback on samples")
    ap.add_argument("--batch-days", type=int, default=7, help="days from feedback to full batch approved")
    ap.add_argument("--shoot-gap", type=int, default=4, help="days from approval to shoot (3-4)")
    ap.add_argument("--edit-days", type=int, default=10, help="editing and posting window")
    ap.add_argument("--months", type=int, default=6)
    ap.add_argument("--bill-every", type=int, default=3, help="billing period in months (3 = quarterly)")
    a = ap.parse_args()

    try:
        d0 = date.fromisoformat(a.onboard)
    except ValueError:
        ap.error("--onboard must be a date like 2026-11-03")
    if a.months < 1 or a.bill_every < 1:
        ap.error("--months and --bill-every must be 1 or more")
    if min(a.samples_days, a.feedback_days, a.batch_days, a.shoot_gap, a.edit_days) < 0:
        ap.error("day gaps cannot be negative")
    samples = d0 + timedelta(days=a.samples_days)
    feedback = samples + timedelta(days=a.feedback_days)
    approved = feedback + timedelta(days=a.batch_days)
    shoot = approved + timedelta(days=a.shoot_gap)
    edit_end = shoot + timedelta(days=a.edit_days)

    fmt = lambda d: d.strftime("%a %d %b %Y")
    print("Month 1")
    print(f"  {fmt(d0)}  Onboarding call, recorded and shared")
    print(f"  {fmt(samples)}  3 sample scripts sent")
    print(f"  {fmt(feedback)}  Client feedback on samples due")
    print(f"  {fmt(approved)}  Full script batch approved")
    print(f"  {fmt(shoot)}  Shoot day. Invoicing starts")
    print(f"  {fmt(edit_end)}  Editing and posting window ends")
    if (edit_end - d0).days > 31:
        print(f"  NOTE: month 1 runs {(edit_end - d0).days} days. Tighten feedback or approval gaps, "
              "or tell the client now that the first posts land in month 2.")

    print(f"\nEngagement months (from the onboarding call)")
    for i in range(a.months):
        print(f"  Month {i + 1}: starts {fmt(add_months(d0, i))}")

    print(f"\nBilling (every {a.bill_every} months from the shoot day)")
    i = 0
    while i < a.months:
        last = min(i + a.bill_every, a.months)
        span = f"months {i + 1}-{last}" if last > i + 1 else f"month {i + 1}"
        print(f"  Invoice for {span}: {fmt(add_months(shoot, i))}")
        i += a.bill_every


if __name__ == "__main__":
    main()
