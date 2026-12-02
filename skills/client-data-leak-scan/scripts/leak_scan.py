#!/usr/bin/env python3
"""Scan files for private client data before a push or publish.

Checks two things:
  1. Your own list of private terms (client names, staff names, competitor
     names, campaign names, real figures). One term per line in a text file.
  2. Generic patterns: ad account ids, Shopify admin domains, access tokens
     and API keys, emails, phone numbers, absolute home folder paths and
     long numeric object ids.

Exit codes: 0 = clean, 1 = hits found, 2 = usage error.
Standard library only. Python 3.8+.
"""
import argparse
import json
import os
import re
import subprocess
import sys

# Build output (dist, build, .next) is scanned on purpose: keys ship inside bundles.
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}
MAX_BYTES = 5 * 1024 * 1024  # skip files larger than 5 MB

# name -> (regex, mask the match in output?)
GENERIC = {
    "meta-ad-account-id": (r"\bact_\d{6,}\b", False),
    "long-numeric-id": (r"(?<![\d.,])\d{15,19}(?![\d.,])", False),
    "shopify-admin-domain": (r"(?i)\b[a-z0-9][a-z0-9-]*\.myshop[i]fy\.com\b", False),
    "meta-access-token": (r"\bEAA[A-Za-z0-9]{30,}", True),
    "github-token": (r"\b(?:gh[opsur]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})", True),
    "openai-style-key": (r"\bsk-[A-Za-z0-9_-]{20,}", True),
    "shopify-token": (r"\bshp(?:at|ca|pa|ss)_[a-fA-F0-9]{20,}", True),
    "aws-access-key": (r"\bAKIA[0-9A-Z]{16}\b", True),
    "slack-token": (r"\bxox[abprs]-[A-Za-z0-9-]{10,}", True),
    "google-api-key": (r"\bAIza[0-9A-Za-z_-]{30,}", True),
    "private-key-block": (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", True),
    "email": (r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", False),
    "phone-intl": (r"(?<![\w+])\+\d{1,3}[\s-]?\(?\d{2,5}\)?[\s-]?\d{3,5}[\s-]?\d{3,5}(?!\w)", False),
    "phone-india-mobile": (r"(?<![\w.,+])[6-9]\d{4}[\s-]?\d{5}(?![\w.,])", False),
    "home-path": (r"(?:/(?:Users|home)/(?!<|\$|\{|you\b|username\b|user\b|name\b|runner\b|me\b)[A-Za-z0-9._-]+|[A-Za-z]:\\\\?Users\\\\?(?!<|%)[A-Za-z0-9._-]+)", False),
}

# Matches that are almost always safe. Extend with --allow.
DEFAULT_ALLOW = [
    r"@example\.(?:com|org|net)\b",
    r"\bnoreply@",
    r"\bno-reply@",
    r"@users\.noreply\.github\.com",
    r"\bgit@github\.com",
    r"@[1-4]x\.(?:png|jpe?g|webp|gif|svg|avif)$",  # retina image names like logo@2x.png
]


def load_lines(path):
    out = []
    with open(path, encoding="utf-8-sig") as fh:  # -sig: a BOM must not hide the first term
        for raw in fh:
            line = raw.strip()
            if line and not line.startswith("#"):
                out.append(line)
    return out


def mask(text):
    return text[:6] + "..." + "(%d chars)" % len(text) if len(text) > 8 else "***"


def build_rules(terms, skip, only_terms):
    rules = []
    for term in terms:
        # Whole-word, case-insensitive literal match.
        rx = r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])"
        rules.append(("term:" + term, re.compile(rx, re.IGNORECASE), False))
    if not only_terms:
        for name, (rx, hide) in GENERIC.items():
            if name not in skip:
                rules.append((name, re.compile(rx), hide))
    return rules


def is_text(path):
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return False
        with open(path, "rb") as fh:
            chunk = fh.read(4096)
        return b"\x00" not in chunk
    except OSError:
        return False


def iter_files(paths, ignore_rx):
    for root in paths:
        if os.path.isfile(root):
            yield root
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                if ignore_rx and any(r.search(full) for r in ignore_rx):
                    continue
                yield full


def scan_text(label, text, rules, allow_rx, hits):
    for lineno, line in enumerate(text.splitlines(), 1):
        for name, rx, hide in rules:
            for m in rx.finditer(line):
                found = m.group(0)
                if any(a.search(found) for a in allow_rx):
                    continue
                hits.append({
                    "where": label,
                    "line": lineno,
                    "rule": name,
                    "match": mask(found) if hide else found,
                })


def git_text(repo, args):
    try:
        res = subprocess.run(["git", "-C", repo] + args, capture_output=True, text=True, check=True)
        return res.stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        # Fail closed: a git check that did not run must not print PASS.
        err = ((getattr(exc, "stderr", "") or str(exc)).strip().splitlines() or [""])[0]
        print("error: git %s failed in %s: %s" % (" ".join(args), repo, err), file=sys.stderr)
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser(
        description="Scan folders or files for private client data. Exits 1 if anything is found.",
        epilog="Example: leak_scan.py ./skills --terms private-terms.txt --git-log",
    )
    ap.add_argument("paths", nargs="*", help="folders or files to scan")
    ap.add_argument("--terms", action="append", default=[],
                    help="text file of private terms, one per line, # for comments (repeatable). "
                         "Also read from the LEAK_SCAN_TERMS env var (path list separated by ':').")
    ap.add_argument("--allow", help="text file of regexes; a hit whose matched text matches one is ignored")
    ap.add_argument("--ignore-path", action="append", default=[],
                    help="regex of file paths to skip (repeatable)")
    ap.add_argument("--skip", action="append", default=[],
                    help="generic rule to switch off, e.g. --skip email (repeatable). See --list-rules")
    ap.add_argument("--only-terms", action="store_true", help="check only your private terms")
    ap.add_argument("--git-log", action="store_true",
                    help="also scan commit messages of the git repo at the first path")
    ap.add_argument("--git-diff", metavar="BASE",
                    help="also scan the diff from BASE to HEAD plus staged changes, e.g. origin/main")
    ap.add_argument("--json", action="store_true", help="print hits as JSON")
    ap.add_argument("--list-rules", action="store_true", help="print the generic rules and exit")
    args = ap.parse_args()

    if args.list_rules:
        for name, (rx, _) in GENERIC.items():
            print("%-22s %s" % (name, rx))
        return 0
    if not args.paths:
        ap.print_usage(sys.stderr)
        print("error: give at least one folder or file to scan", file=sys.stderr)
        return 2

    term_files = list(args.terms)
    env = os.environ.get("LEAK_SCAN_TERMS")
    if env:
        term_files += [p for p in env.split(":") if p]
    terms = []
    for tf in term_files:
        if not os.path.isfile(tf):
            print("error: terms file not found: %s" % tf, file=sys.stderr)
            return 2
        terms += load_lines(tf)
    if not terms:
        print("note: no private terms given; only generic patterns are checked. "
              "Pass --terms <file> with your client and staff names.", file=sys.stderr)
        if args.only_terms:
            print("error: --only-terms needs --terms", file=sys.stderr)
            return 2

    unknown = [s for s in args.skip if s not in GENERIC]
    if unknown:
        print("error: unknown rule(s) for --skip: %s" % ", ".join(unknown), file=sys.stderr)
        return 2

    for p in args.paths:
        if not os.path.exists(p):
            print("error: path not found: %s" % p, file=sys.stderr)
            return 2

    allow_rx = [re.compile(a) for a in DEFAULT_ALLOW]
    if args.allow:
        allow_rx += [re.compile(a) for a in load_lines(args.allow)]
    ignore_rx = [re.compile(r) for r in args.ignore_path]
    rules = build_rules(terms, set(args.skip), args.only_terms)

    hits = []
    nfiles = 0
    for path in iter_files(args.paths, ignore_rx):
        if not is_text(path):
            continue
        nfiles += 1
        with open(path, encoding="utf-8", errors="replace") as fh:
            scan_text(path, fh.read(), rules, allow_rx, hits)

    repo = args.paths[0] if os.path.isdir(args.paths[0]) else os.path.dirname(args.paths[0]) or "."
    if args.git_log:
        scan_text("git-log", git_text(repo, ["log", "--all", "--format=%H%n%an <%ae>%n%B"]), rules, allow_rx, hits)
    if args.git_diff:
        diff = git_text(repo, ["diff", args.git_diff + "...HEAD"]) + git_text(repo, ["diff", "--cached"])
        added = "\n".join(l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
        scan_text("git-diff", added, rules, allow_rx, hits)

    if args.json:
        print(json.dumps({"files_scanned": nfiles, "hits": hits}, indent=2))
    else:
        for h in hits:
            print("%s:%d: [%s] %s" % (h["where"], h["line"], h["rule"], h["match"]))
        by_rule = {}
        for h in hits:
            by_rule[h["rule"]] = by_rule.get(h["rule"], 0) + 1
        summary = ", ".join("%s %d" % kv for kv in sorted(by_rule.items()))
        status = "FAIL" if hits else "PASS"
        print("%s: %d hit(s) in %d text file(s)%s" % (status, len(hits), nfiles, (" (" + summary + ")") if summary else ""))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
