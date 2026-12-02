#!/usr/bin/env python3
"""Fresh-install test for published skills, the way a viewer would install them.

For each skill: clone github.com/<owner>/<skill> into an empty folder, then check
  - SKILL.md frontmatter has name + description, and name matches the folder
  - README has Needs and First run sections
  - every script parses (python compile, node --check, bash -n) and answers --help
  - python imports outside the standard library are mentioned in the docs
  - CLIs the scripts call (ffmpeg, whisper, yt-dlp, ...) are mentioned in the docs
  - env vars the scripts read are mentioned in the docs
  - paths named in the docs (scripts/x, references/x, examples/x) exist
  - other skills named in backticks are linked to their repo
  - leaks: act_ ids, myshopify domains, home paths, emails, tokens, private terms

Usage:
  python3 -I tools/fresh_install_test.py [--terms private-terms.txt] [--json out.json] [skill ...]
No skill names = every folder in skills/. Prints one block per skill, worst first.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = os.environ.get("OWNER", "vishant-art")
STDLIB = set(getattr(sys, "stdlib_module_names", ())) | {"__future__"}
CLIS = ["ffmpeg", "ffprobe", "whisper", "yt-dlp", "node", "npx", "puppeteer", "chrome", "jq", "gh",
        "convert", "magick", "sips", "swift", "curl", "sox", "rsync", "playwright"]
LEAKS = [
    (r"\bact_(?!0+\b)\d{6,}", "ad account id"),
    (r"\b[a-z0-9-]+\.myshopify\.com", "myshopify domain"),
    (r"/Users/[A-Za-z0-9_.-]+", "home path"),
    (r"/home/[a-z0-9_.-]+/", "home path"),
    (r"\b[A-Za-z0-9._%+-]+@(?!example\.|noreply|\dx\.)[A-Za-z0-9.-]+\.[a-z]{2,}\b", "email"),
    (r"\bEAA[A-Za-z0-9]{20,}", "Meta token"),
    (r"\b(?:sk|pk|shpat|shpss|ghp|github_pat)_[A-Za-z0-9_]{16,}", "API key"),
    (r"\+91[\s-]?\d{5}[\s-]?\d{5}\b", "phone"),
]
LOCAL = False
PLACEHOLDER = re.compile(r"(your|example|store|brand|shop|demo|test|placeholder|xxx|<)", re.I)


def run(cmd, cwd, timeout=20):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr)[-600:]
    except subprocess.TimeoutExpired:
        return 124, "timed out"
    except FileNotFoundError as e:
        return 127, str(e)


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def test_skill(name, base, terms, all_skills):
    issues, notes = [], []
    dst = os.path.join(base, name)
    if LOCAL:
        shutil.copytree(os.path.join(ROOT, "skills", name), dst, ignore=shutil.ignore_patterns("__pycache__", ".readme.md"))
        code, out = 0, ""
    else:
        code, out = run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{OWNER}/{name}", dst], base, 60)
    if code:
        return {"skill": name, "issues": [f"BLOCKER clone failed: {out.strip()}"], "notes": []}

    files = []
    for d, _, fs in os.walk(dst):
        if "/.git" in d:
            continue
        files += [os.path.join(d, f) for f in fs]
    rel = lambda p: os.path.relpath(p, dst)
    texts = {}
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                texts[rel(f)] = fh.read()
        except (UnicodeDecodeError, OSError):
            pass
    skill = texts.get("SKILL.md", "")
    readme = texts.get("README.md", "")
    docs = "\n".join(v for k, v in texts.items() if k.endswith(".md"))
    if LOCAL and os.path.exists(os.path.join(ROOT, "skills", name, ".readme.md")):
        docs += "\n" + open(os.path.join(ROOT, "skills", name, ".readme.md")).read()

    fm = frontmatter(skill)
    if not skill:
        issues.append("BLOCKER no SKILL.md")
    elif fm.get("name") != name:
        issues.append(f"BLOCKER frontmatter name {fm.get('name')!r} != folder {name!r}")
    if skill and len(fm.get("description", "")) < 40:
        issues.append("frontmatter description missing or under 40 chars")
    if LOCAL:
        rm = os.path.join(ROOT, "skills", name, ".readme.md")
        readme = open(rm).read() if os.path.exists(rm) else ""
    if "## Needs" not in readme:
        notes.append("README has no Needs section")
    if "## First run" not in readme:
        notes.append("README has no First run section")

    scripts = [rel(f) for f in files if re.search(r"\.(py|mjs|js|sh)$", f) and "/node_modules/" not in f]
    for s in scripts:
        path = os.path.join(dst, s)
        src = texts.get(s, "")
        if s.endswith(".py"):
            c, o = run([sys.executable, "-I", "-m", "py_compile", path], dst)
            if c:
                issues.append(f"BLOCKER {s} does not compile: {o.strip()[-200:]}")
                continue
            for mod in sorted(set(re.findall(r"^\s*(?:from|import)\s+([a-zA-Z_][\w]*)", src, re.M))):
                if mod not in STDLIB and mod not in {os.path.splitext(os.path.basename(x))[0] for x in scripts}:
                    pip = {"PIL": "pillow", "cv2": "opencv", "yaml": "pyyaml"}.get(mod, mod)
                    if not re.search(rf"\b({re.escape(mod)}|{re.escape(pip)}|{re.escape(mod.replace('_', '-'))})\b", docs, re.I):
                        issues.append(f"{s} imports {mod} but no doc says to install it")
            c, o = run([sys.executable, "-I", path, "--help"], dst)
        elif s.endswith((".mjs", ".js")):
            c, o = run(["node", "--check", path], dst)
            if c:
                issues.append(f"BLOCKER {s} does not parse: {o.strip()[-200:]}")
                continue
            for mod in sorted(set(re.findall(r"""(?:from|require\()\s*['"]([^'"./][^'"]*)['"]""", src))):
                m0 = mod.split("/")[0] if not mod.startswith("@") else "/".join(mod.split("/")[:2])
                if not m0.startswith("node:") and m0 not in {"fs", "path", "os", "child_process", "url", "util", "crypto", "readline", "process", "http", "https", "stream", "zlib", "events", "assert", "buffer", "module", "net", "timers", "worker_threads"}:
                    if m0 not in docs:
                        issues.append(f"{s} needs npm package {m0} but no doc says to install it")
            c, o = run(["node", path, "--help"], dst)
        else:
            c, o = run(["bash", "-n", path], dst)
            if c:
                issues.append(f"BLOCKER {s} has a bash syntax error: {o.strip()[-200:]}")
                continue
            c, o = run(["bash", path, "--help"], dst)
        if c not in (0, 1, 2) or re.search(r"Traceback|Error:|ReferenceError|TypeError|unbound variable", o):
            issues.append(f"{s} --help fails (exit {c}): {o.strip()[-160:]}")
        elif c != 0 and "usage" not in o.lower():
            notes.append(f"{s} --help exits {c} without usage text")
        for cli in CLIS:
            if re.search(rf"""(['"\s(]|^){re.escape(cli)}(['"\s]|$)""", src, re.M) and cli.lower() not in docs.lower():
                issues.append(f"{s} calls {cli} but no doc mentions it")
        env_re = r"\$\{([A-Z][A-Z0-9_]{2,}):-" if s.endswith(".sh") else r"""(?:os\.environ(?:\.get)?[\[(]\s*['"]|os\.getenv\(\s*['"]|process\.env\.)([A-Z][A-Z0-9_]{2,})"""
        for env in sorted(set(re.findall(env_re, src))):
            if env not in docs and env not in {"HOME", "PATH", "PWD", "TMPDIR"}:
                (notes if s.endswith(".sh") else issues).append(f"{s} reads env {env} but no doc mentions it")

    for p in sorted(set(re.findall(r"\b((?:scripts|references|examples|templates|assets)/[\w./-]+\.\w+)", docs))):
        if not os.path.exists(os.path.join(dst, p)):
            issues.append(f"docs name {p} but the file is not in the repo")

    for other in all_skills:
        if other != name and re.search(rf"`{re.escape(other)}`", docs) and f"/{other})" not in docs and f"/{other}" not in docs:
            notes.append(f"names skill `{other}` without a link to github.com/{OWNER}/{other}")

    for k, v in texts.items():
        for pat, label in LEAKS:
            for m in re.finditer(pat, v):
                hit = m.group(0)
                if label in ("myshopify domain", "email", "home path") and PLACEHOLDER.search(hit):
                    continue
                if label == "home path" and re.search(r"/Users/(you|me|name|user|username|someone)\b", hit, re.I):
                    continue
                issues.append(f"LEAK? {label} in {k}: {hit[:50]}")
        low = v.lower()
        for t in terms:
            if re.search(rf"\b{re.escape(t)}\b", low):
                line = low[:low.find(t)].count("\n") + 1
                ctx = v.splitlines()[line - 1][:80] if v.splitlines() else ""
                if f"github.com/{OWNER}".lower() in ctx.lower() or "cosmisk.com" in ctx.lower():
                    continue
                issues.append(f"LEAK? private term {t!r} in {k}:{line}: {ctx.strip()}")
    return {"skill": name, "scripts": scripts, "issues": issues, "notes": notes}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skills", nargs="*")
    ap.add_argument("--terms", help="file with one private term per line (client, staff, brand names)")
    ap.add_argument("--json", help="also write results as JSON here")
    ap.add_argument("--local", action="store_true", help="test the local skills/ folders instead of cloning from GitHub")
    a = ap.parse_args()
    global LOCAL
    LOCAL = a.local
    all_skills = sorted(d for d in os.listdir(os.path.join(ROOT, "skills")) if not d.startswith("."))
    names = a.skills or all_skills
    terms = []
    if a.terms:
        terms = [t.strip().lower() for t in open(a.terms) if t.strip() and not t.startswith("#")]
        terms = [t for t in terms if t not in {"cosmisk", "smashed", "vishant"}]
    base = tempfile.mkdtemp(prefix="fresh-install-")
    results = [test_skill(n, base, terms, all_skills) for n in names]
    shutil.rmtree(base, ignore_errors=True)
    score = lambda r: (sum(i.startswith("BLOCKER") for i in r["issues"]) * 100 + sum(i.startswith("LEAK") for i in r["issues"]) * 10 + len(r["issues"]))
    results.sort(key=score, reverse=True)
    for r in results:
        print(f"== {r['skill']}  issues {len(r['issues'])}  notes {len(r['notes'])}")
        for i in r["issues"]:
            print(f"   ! {i}")
        for n in r["notes"]:
            print(f"   - {n}")
    clean = sum(1 for r in results if not r["issues"])
    print(f"\n{len(results)} skills: {clean} with no issues, {len(results) - clean} with issues.")
    if a.json:
        with open(a.json, "w") as f:
            json.dump(results, f, indent=1)
    sys.exit(1 if clean < len(results) else 0)


if __name__ == "__main__":
    main()
