#!/usr/bin/env python3
"""Check a creative test slate, or read first-round results.

Two modes:

  slate_check.py slate SLATE.csv
      Checks a concept slate before shooting.
      Columns: id, kind (creator|editor), angle, persona, awareness,
               format, owner, raw_sources (creator ids separated by '+'),
               proof_by_s (second the first proof appears), hooks (count)

  slate_check.py read RESULTS.csv [--target-cpp N] [--min-days 5] [--days D]
      Reads ad-level results and prints hook rate, hold rate, CTR and
      cost per purchase with a one-line diagnosis.
      Columns: ad, impressions, plays_3s, thruplays, outbound_clicks,
               spend, purchases

No network calls. Standard library only.
"""
import argparse
import csv
import statistics
import sys
from collections import Counter, defaultdict

MIN_IMPRESSIONS = 5000
AWARENESS = ["unaware", "problem", "solution", "product"]


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [{k.strip(): (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def check_slate(rows):
    problems, notes = [], []
    creators = {r["owner"] for r in rows if r.get("kind") == "creator" and r.get("owner")}

    # Awareness spread
    stages = Counter()
    for r in rows:
        a = r.get("awareness", "").lower()
        matched = [s for s in AWARENESS if a.startswith(s)]
        if not matched:
            problems.append(f"{r['id']}: awareness '{r.get('awareness')}' is not one of {AWARENESS}")
        else:
            stages[matched[0]] += 1
    for s in AWARENESS:
        if stages[s] == 0:
            problems.append(f"no concept at awareness stage '{s}'")
    notes.append("awareness split: " + ", ".join(f"{s} {stages[s]}" for s in AWARENESS))

    # Sameness: same angle + format + persona
    seen = defaultdict(list)
    for r in rows:
        seen[(r.get("angle", "").lower(), r.get("format", "").lower(), r.get("persona", "").lower())].append(r["id"])
    for key, ids in seen.items():
        if len(ids) > 1:
            problems.append(f"{' and '.join(ids)} share angle, format and persona {key}: same test twice")

    # Proof by second 8, hooks count
    for r in rows:
        try:
            if float(r.get("proof_by_s") or 99) > 8:
                problems.append(f"{r['id']}: first proof at {r.get('proof_by_s') or '?'} s, must be by 8 s")
        except ValueError:
            problems.append(f"{r['id']}: proof_by_s '{r.get('proof_by_s')}' is not a number")
        try:
            if int(r.get("hooks") or 0) < 2:
                problems.append(f"{r['id']}: only {r.get('hooks') or 0} hook(s); write 2-3")
        except ValueError:
            problems.append(f"{r['id']}: hooks '{r.get('hooks')}' is not a number")

    # Editor builds must draw on creators in the plan; each creator should feed 2+
    feeds = Counter()
    for r in rows:
        if r.get("kind") != "editor":
            continue
        srcs = [s.strip() for s in r.get("raw_sources", "").split("+") if s.strip()]
        if not srcs:
            problems.append(f"{r['id']}: editor-built but no raw_sources")
        for s in srcs:
            if s.lower() in ("all", "b-roll", "broll"):
                continue
            if s not in creators:
                problems.append(f"{r['id']}: raw source '{s}' is not a creator who owns a concept")
            feeds[s] += 1
    for c in sorted(creators):
        if feeds[c] < 2:
            problems.append(f"{c}: feeds {feeds[c]} editor build(s); aim for 2 or more so the raw pool is used")

    kinds = Counter(r.get("kind") for r in rows)
    notes.append(f"{len(rows)} concepts: {kinds['creator']} creator-led, {kinds['editor']} editor-built")
    return problems, notes


def pct(a, b):
    return (a / b * 100) if b else 0.0


def read_results(rows, target_cpp, days, min_days):
    out = []
    holds = []
    ctrs = []
    parsed = []
    for r in rows:
        try:
            imp = float(r["impressions"]); p3 = float(r["plays_3s"]); thru = float(r["thruplays"])
            clk = float(r["outbound_clicks"]); spend = float(r["spend"]); buys = float(r["purchases"])
        except (KeyError, ValueError) as e:
            out.append(f"{r.get('ad', '?')}: bad row ({e})")
            continue
        hook = pct(p3, imp); hold = pct(thru, p3); ctr = pct(clk, imp)
        cpp = spend / buys if buys else None
        parsed.append((r["ad"], hook, hold, ctr, cpp, buys, spend))
        holds.append(hold); ctrs.append(ctr)
    if not parsed:
        out.append("no readable rows: check the file has a header and at least one ad")
        return out
    med = statistics.median
    mh, mc = med(holds), med(ctrs)
    if days is not None and days < min_days:
        out.append(f"WARNING: only {days} day(s) of data; wait for {min_days} before judging.")
    out.append(f"{'ad':<14}{'hook%':>7}{'hold%':>7}{'ctr%':>7}{'cpp':>9}{'buys':>6}  read")
    for ad, hook, hold, ctr, cpp, buys, spend in parsed:
        if imp < MIN_IMPRESSIONS:
            read = f"not tested yet: under {MIN_IMPRESSIONS:,} impressions, move to a second ad set or next round"
        elif hook < 20:
            read = "hook problem: first second failed, rewrite hooks on this body"
        elif hold < mh * 0.8:
            read = "hold problem: proof lands late or weak, move it before 8 s"
        elif ctr < mc * 0.8:
            read = "CTR problem: watched but not sold, check offer and call to action"
        elif cpp is None:
            read = "no purchases yet" + (", spent over 2x target: likely cut" if target_cpp and spend >= target_cpp * 2 else "")
        elif not target_cpp:
            read = "funnel numbers fine: pass --target-cpp to judge cost per purchase"
        elif target_cpp and cpp <= target_cpp:
            read = "winner candidate: give it 5 new hooks on the same body"
        elif target_cpp and cpp > target_cpp * 1.5:
            read = "funnel numbers fine but cost too high: check landing page and price"
        else:
            read = "near target: keep running"
        cpp_s = f"{cpp:,.0f}" if cpp is not None else "-"
        out.append(f"{ad:<14}{hook:>7.1f}{hold:>7.1f}{ctr:>7.2f}{cpp_s:>9}{buys:>6.0f}  {read}")
    out.append(f"slate medians: hold {mh:.1f}%, CTR {mc:.2f}%. Hold and CTR are judged against the slate, hook rate against 20%.")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    s = sub.add_parser("slate", help="check a concept slate CSV")
    s.add_argument("csv")
    r = sub.add_parser("read", help="read ad-level results CSV")
    r.add_argument("csv")
    r.add_argument("--target-cpp", type=float, default=None, help="target cost per purchase")
    r.add_argument("--days", type=int, default=None, help="days the slate has been live")
    r.add_argument("--min-days", type=int, default=5)
    a = ap.parse_args()

    rows = load(a.csv)
    if a.mode == "slate":
        problems, notes = check_slate(rows)
        for n in notes:
            print(n)
        if problems:
            print(f"\n{len(problems)} problem(s):")
            for p in problems:
                print(" -", p)
            sys.exit(1)
        print("\nslate passes the checks")
    else:
        for line in read_results(rows, a.target_cpp, a.days, a.min_days):
            print(line)


if __name__ == "__main__":
    main()
