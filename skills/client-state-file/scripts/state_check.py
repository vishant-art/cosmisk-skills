#!/usr/bin/env python3
"""Check a client state file: short, current, complete, and free of secrets and ids.

Usage:
  python3 state_check.py <STATE.md> [--max-lines 80] [--max-age-days 3]
                         [--require "Scope,Live,Last changes,Next"] [--today YYYY-MM-DD]

Exit code 1 if anything needs fixing, 0 if clean.
"""
import argparse
import datetime as dt
import re
import sys

DATE_PATTERNS = [
    (re.compile(r"updated[^0-9]{0,20}(\d{4}-\d{2}-\d{2})", re.I), "%Y-%m-%d"),
    (re.compile(r"updated[^0-9]{0,20}(\d{1,2} [A-Za-z]{3,9} \d{4})", re.I), "%d %b %Y"),
]

SECRET_PATTERNS = [
    ("ACCESS_TOKEN", re.compile(r"\bEAA[A-Za-z0-9]{20,}")),
    ("SHOPIFY_TOKEN", re.compile(r"\bshp(?:at|ca|pa|ss)_[A-Za-z0-9]{10,}")),
    ("API_KEY", re.compile(r"\b(?:sk|pk|rk)_(?:live|test)?_?[A-Za-z0-9]{16,}")),
    ("AD_ACCOUNT_ID", re.compile(r"\bact_\d{6,}")),
    ("LONG_NUMERIC_ID", re.compile(r"(?<![\d,.])\d{12,}(?![\d,.])")),
    ("STORE_ADMIN_DOMAIN", re.compile(r"\b[a-z0-9-]+\.myshopify\.com\b", re.I)),
    ("EMAIL", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")),
    ("SECRET_PATH", re.compile(r"(?:~|/Users/|/home/)[^\s]*(?:secret|token|cred)[^\s]*", re.I)),
]

DATED_HEADING = re.compile(
    r"^#{2,3}\s.*\b(?:\d{4}-\d{2}-\d{2}|\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*)\b")


def parse_updated(text):
    for rx, fmt in DATE_PATTERNS:
        m = rx.search(text)
        if m:
            raw = m.group(1)
            for f in (fmt, "%d %B %Y"):
                try:
                    return dt.datetime.strptime(raw, f).date()
                except ValueError:
                    continue
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("path")
    ap.add_argument("--max-lines", type=int, default=80)
    ap.add_argument("--max-age-days", type=int, default=3)
    ap.add_argument("--require", default="Scope,Live,Last changes,Next",
                    help="comma-separated words that must appear in ## headings")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for testing")
    a = ap.parse_args()

    with open(a.path, encoding="utf-8") as fh:
        text = fh.read()
    lines = text.splitlines()
    problems = []

    if len(lines) > a.max_lines:
        problems.append(f"LENGTH: {len(lines)} lines, ceiling {a.max_lines}. Move history out.")

    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    updated = parse_updated(text)
    if not updated:
        problems.append('UPDATED: no "updated <date>" found near the top.')
    else:
        age = (today - updated).days
        if age > a.max_age_days:
            problems.append(f"STALE: updated {updated}, {age} days ago (limit {a.max_age_days}). Re-pull before acting.")

    headings = [l for l in lines if l.startswith("## ")]
    for word in [w.strip() for w in a.require.split(",") if w.strip()]:
        if not any(word.lower() in h.lower() for h in headings):
            problems.append(f"MISSING SECTION: no heading containing '{word}'.")

    dated = [l for l in lines if DATED_HEADING.match(l)]
    if len(dated) > 3:
        problems.append(f"APPENDING: {len(dated)} dated headings. Rewrite the file; move old blocks to history.")

    for n, line in enumerate(lines, 1):
        for tag, rx in SECRET_PATTERNS:
            m = rx.search(line)
            if m:
                problems.append(f"{tag} at line {n}: '{m.group(0)[:24]}...' Keep secrets in env vars and ids in a private log.")

    print(f"{a.path}: {len(lines)} lines, updated {updated or 'unknown'}")
    for p in problems:
        print("  - " + p)
    print("OK" if not problems else f"{len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
