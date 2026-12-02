#!/usr/bin/env python3
"""Apply hiring score bars to a tracker CSV and flag stuck candidates.

  hiring_tracker.py TRACKER.csv [--today YYYY-MM-DD] [--reply-days 5]
                    [--screen-bar 3.5] [--call-bar 4] [--task-bar 4] [--task-floor 3]

CSV columns: id, source, applied, last_contact, stage, next_action,
             next_action_date, screen, call, task, reference
Scores are 1-5 per criterion, separated by '/' (e.g. 4/3/5).
reference is 'yes', 'no' or empty.

For each candidate prints stage averages, whether each bar is met, a
suggested next step, and flags: next action overdue, and no contact for
more than --reply-days days. Standard library only.
"""
import argparse
import csv
import sys
from datetime import date


def scores(s):
    s = (s or "").strip()
    if not s:
        return None
    return [float(x) for x in s.split("/") if x.strip()]


def avg(xs):
    return sum(xs) / len(xs) if xs else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--today", default=date.today().isoformat())
    ap.add_argument("--reply-days", type=int, default=5)
    ap.add_argument("--screen-bar", type=float, default=3.5)
    ap.add_argument("--call-bar", type=float, default=4.0)
    ap.add_argument("--task-bar", type=float, default=4.0)
    ap.add_argument("--task-floor", type=float, default=3.0, help="no task criterion may be below this")
    a = ap.parse_args()
    today = date.fromisoformat(a.today)

    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]

    counts = {}
    flags_total = 0
    if not rows:
        sys.exit("No candidate rows in the tracker.")
    print(f"{'id':<6}{'stage':<11}{'screen':>7}{'call':>6}{'task':>6}  next step / flags")
    for r in rows:
        try:
            line = check_row(r, a, today, counts)
        except ValueError as e:
            sys.exit(f"Row {r.get('id') or '?'}: {e}. Scores look like 4/3/5; dates like 2026-11-20.")
        flags_total += line[1]
        print(line[0])

    print("\npipeline: " + ", ".join(f"{k} {v}" for k, v in counts.items()) + f"; flags {flags_total}")


def check_row(r, a, today, counts):
        stage = r.get("stage", "").lower()
        counts[stage] = counts.get(stage, 0) + 1
        sc, ca, ta = scores(r.get("screen")), scores(r.get("call")), scores(r.get("task"))
        sa, cav, tav = avg(sc), avg(ca), avg(ta)

        if ta is not None:
            low = min(ta)
            if tav >= a.task_bar and low >= a.task_floor:
                ref = r.get("reference", "").lower()
                if ref == "yes":
                    step = "PASSED all bars and reference: verbal offer within 48 hours"
                elif ref == "no":
                    step = "reference negative: pass, move to runner-up"
                else:
                    step = "task bar met: debrief, then reference call"
            elif tav >= a.task_bar:
                step = f"task average {tav:.1f} but one criterion at {low:.0f}: below floor, pass"
            else:
                step = f"task average {tav:.1f} under {a.task_bar}: pass"
        elif ca is not None:
            step = "call bar met: send paid task within 24 hours" if cav >= a.call_bar else f"call average {cav:.1f} under {a.call_bar}: pass"
        elif sc is not None:
            step = "screen bar met: send outreach, book call" if sa >= a.screen_bar else f"screen average {sa:.1f} under {a.screen_bar}: pass"
        else:
            step = "not scored yet: score the screen"

        flags = []
        nad = r.get("next_action_date")
        if nad and date.fromisoformat(nad) < today:
            flags.append(f"next action overdue by {(today - date.fromisoformat(nad)).days}d")
        lc = r.get("last_contact") or r.get("applied")
        if lc and (today - date.fromisoformat(lc)).days > a.reply_days and "pass" not in step:
            flags.append(f"no contact for {(today - date.fromisoformat(lc)).days}d (rule: {a.reply_days})")
        f = lambda x: f"{x:.2f}" if x is not None else "-"
        line = f"{r.get('id', ''):<6}{stage:<11}{f(sa):>7}{f(cav):>6}{f(tav):>6}  {step}"
        if flags:
            line += "  [FLAG: " + "; ".join(flags) + "]"
        return line, len(flags)


if __name__ == "__main__":
    main()
