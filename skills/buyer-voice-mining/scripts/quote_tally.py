#!/usr/bin/env python3
"""Count buyer quotes per theme, once per quote and once per person, and flag problems.

Usage:
  python3 quote_tally.py quotes.csv [--min-people 3] [--max-words 15] [--md out.md]

CSV columns (header row required):
  id, person, side, country, source_url, date, verified, themes, quote
  side      buyer | vendor   (vendor rows are listed but never counted)
  verified  y | n          (y = read word for word on the live page this run)
  themes    semicolon-separated theme labels, e.g. "fixed fee risk; roas vs real sales"

Prints a theme table sorted by distinct people, then warnings:
duplicates, unverified rows, vendor rows, missing sources, long quotes
(over --max-words, worth paraphrasing before you publish them).
Unverified and empty rows are not counted. Exit code 1 if any buyer row is unverified,
empty or has no source.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict

REQUIRED = ["id", "person", "side", "country", "source_url", "date", "verified", "themes", "quote"]


def norm(text):
    return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--min-people", type=int, default=3, help="themes with fewer distinct people are marked thin")
    ap.add_argument("--max-words", type=int, default=15, help="flag quotes longer than this for publishing")
    ap.add_argument("--md", help="also write the theme table as markdown to this file")
    a = ap.parse_args()

    with open(a.csv, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            print("Missing columns: " + ", ".join(missing))
            return 2
        rows = list(reader)

    seen = {}
    theme_quotes = defaultdict(list)
    theme_people = defaultdict(set)
    warnings = []
    buyers, vendors, people, countries = 0, 0, set(), defaultdict(set)
    hard_fail = False

    for r in rows:
        rid = r["id"].strip()
        side = r["side"].strip().lower()
        if side == "vendor":
            vendors += 1
            warnings.append(f"VENDOR: {rid} ({r['person'].strip()}) is seller-side; listed, not counted.")
            continue
        if not r["quote"].strip():
            warnings.append(f"EMPTY: {rid} has no quote text; not counted.")
            hard_fail = True
            continue
        if r["verified"].strip().lower() != "y":
            warnings.append(f"UNVERIFIED: {rid} was not read word for word on the live page; not counted. Re-read or drop.")
            hard_fail = True
            continue
        key = norm(r["quote"])
        if key in seen:
            warnings.append(f"DUPLICATE: {rid} repeats {seen[key]}; counted once.")
            continue
        seen[key] = rid
        buyers += 1
        people.add(r["person"].strip())
        countries[r["country"].strip() or "unknown"].add(r["person"].strip())
        if not r["source_url"].strip():
            warnings.append(f"NO SOURCE: {rid} has no URL.")
            hard_fail = True
        words = len(r["quote"].split())
        if words > a.max_words:
            warnings.append(f"LONG: {rid} is {words} words. Paraphrase or trim before publishing.")
        for t in dict.fromkeys(t.strip().lower() for t in r["themes"].split(";") if t.strip()):
            theme_quotes[t].append(rid)
            theme_people[t].add(r["person"].strip())

    lines = ["| Theme | Quotes | Distinct people | Quote ids |", "|---|---|---|---|"]
    for t in sorted(theme_quotes, key=lambda t: (-len(theme_people[t]), -len(theme_quotes[t]))):
        thin = " (thin)" if len(theme_people[t]) < a.min_people else ""
        lines.append(f"| {t}{thin} | {len(theme_quotes[t])} | {len(theme_people[t])} | {', '.join(theme_quotes[t])} |")
    table = "\n".join(lines)

    print(f"Counted: {buyers} buyer quotes from {len(people)} people. Not counted: {vendors} vendor-side rows.")
    print("By country (people): " + ", ".join(f"{c} {len(p)}" for c, p in sorted(countries.items())))
    print()
    print(table)
    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print("  - " + w)
    if a.md:
        with open(a.md, "w", encoding="utf-8") as fh:
            fh.write(table + "\n")
        print(f"\nwrote {a.md}")
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
