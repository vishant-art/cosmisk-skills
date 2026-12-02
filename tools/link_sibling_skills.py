#!/usr/bin/env python3
"""Turn `other-skill` mentions in a skill's .md files into links to its repo.
Skips fenced code blocks and mentions already inside a link. Usage: link_sibling_skills.py [--dry]"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = os.environ.get("OWNER", "vishant-art")
skills = sorted(d for d in os.listdir(f"{ROOT}/skills") if not d.startswith("."))
dry = "--dry" in sys.argv
total = 0
for me in skills:
    for d, _, fs in os.walk(f"{ROOT}/skills/{me}"):
        for f in fs:
            if not f.endswith(".md") or f == ".readme.md":
                continue
            p = os.path.join(d, f); text = open(p).read()
            parts = re.split(r"(```.*?```)", text, flags=re.S)
            cnt = [0]
            for i in range(0, len(parts), 2):
                def sub(m):
                    name = m.group(1)
                    if name == me or name not in skills:
                        return m.group(0)
                    cnt[0] += 1
                    return f"[`{name}`](https://github.com/{OWNER}/{name})"
                parts[i] = re.sub(r"(?<!\[)`([a-z0-9-]+)`(?!\]\()", sub, parts[i])
            if cnt[0]:
                total += cnt[0]
                print(f"{os.path.relpath(p, ROOT)}: {cnt[0]}")
                if not dry:
                    open(p, "w").write("".join(parts))
print("links added:", total)
