---
name: client-data-leak-scan
description: Before any push, publish or share, scan files, the diff and commit messages for private client data. It checks your own list of client, staff, competitor and campaign names plus generic patterns (ad account ids, Shopify admin domains, access tokens and API keys, emails, phone numbers, home folder paths). Includes leak_scan.py, which exits 1 on any hit. Use for "before I push", "is this safe to publish", "scan for client names", "open-source this repo".
---

# Client data leak scan

Agents that work on live client accounts pick up real data all day: campaign names, store figures, competitor names, ids, tokens. The convenient next step is to paste a real sentence into a test, a code comment or a doc. Once that is pushed to a shared or public remote, removing it means rewriting history, and anyone who cloned it already has it.

This skill is the check before anything leaves your machine.

## When to use

- Before every push of a branch that came out of a real-data run (validation, debugging on a live account, a report built from live numbers).
- Before making a repo public, publishing a skill, or sharing a folder.
- Before shipping anything that runs on users' machines (a browser extension, a CLI, a mobile app). Any key inside it is public.
- After a sub-agent writes tests or docs from live data.

## Inputs you need

- A private terms file, kept outside the repo. One term per line: client and brand names (every spelling), client staff names, your own team's names, competitor names the client told you in private, campaign and ad set names, and exact real figures you quoted. See `examples/private-terms.example.txt`.
- Optional: an allow file of regexes for safe matches (placeholder ids, a public contact address). See `examples/allow.example.txt`.
- Python 3.8 or newer. No packages.

## Method

### 1. Tell writers to synthesise first

Every brief to an agent (or person) that touches real client data must include this line:

> Synthesise any live sentence before it goes into a test, fixture, comment or doc. Replace names, ids, domains and figures with made-up ones, and label example numbers as examples.

Why: in one case, a validation run on a real account left real campaign names, the client's named competitors and real store figures in regression tests and code comments. It was caught by a grep before the push. An earlier repo had to be force-rewritten for the same kind of leak.

### 2. Build the terms file

Keep it in your home folder or a password manager, never in the repo. Point the scanner to it with `--terms` or the `LEAK_SCAN_TERMS` env var (paths separated by `:`).

Add every spelling: "Brand Name", "brandname", "brand-name", the name with and without accents, the store's short handle. Add the team's own names too; commit messages and file paths carry them.

### 3. Run the scan

```bash
# Files in the working tree
python3 scripts/leak_scan.py ./ --terms ~/private-terms.txt

# Also commit messages and the diff against main
python3 scripts/leak_scan.py ./ --terms ~/private-terms.txt --git-log --git-diff origin/main

# One file, JSON output for another tool
python3 scripts/leak_scan.py docs/report.md --terms ~/private-terms.txt --json
```

Output is one line per hit, then a PASS or FAIL line. Tokens and keys are masked in the output so the scan itself does not print them into your chat log.

```
notes.md:2: [meta-ad-account-id] act_000000000
notes.md:4: [meta-access-token] EAABxx...(44 chars)
FAIL: 2 hit(s) in 14 text file(s) (meta-access-token 1, meta-ad-account-id 1)
```

Exit code 0 means clean, 1 means hits, 2 means a usage error or a git check that could not run (for example `--git-diff` with a base that does not exist). A git check that fails never prints PASS. Use it as a pre-push hook:

```bash
# .git/hooks/pre-push
python3 path/to/leak_scan.py . --terms "$HOME/private-terms.txt" --git-diff origin/main || {
  echo "Leak scan failed. Fix the hits or add a reviewed allow rule."; exit 1; }
```

### 4. What the generic rules catch

Run `--list-rules` to see the exact patterns.

| Rule | Catches |
|---|---|
| meta-ad-account-id | `act_` followed by 6 or more digits |
| long-numeric-id | 15 to 19 digit numbers (Meta campaign, ad set, ad, page, pixel ids) |
| shopify-admin-domain | Shopify admin store domains |
| meta-access-token, github-token, openai-style-key, shopify-token, aws-access-key, slack-token, google-api-key, private-key-block | Access tokens and API keys by their known prefixes |
| email | Any email address, except example.com and noreply addresses |
| phone-intl, phone-india-mobile | Numbers with a country code, and 10-digit Indian mobiles |
| home-path | Absolute home folder paths on macOS, Linux and Windows that name a real user |

It skips `.git`, `node_modules`, `__pycache__` and virtualenv folders, files over 5 MB, and binary files. It does scan build output (`dist`, `build`, `.next`), because keys ship inside bundles. Skip a folder you have checked with `--ignore-path`.

Switch a rule off with `--skip <rule>` only when you have read its hits and they are all safe.

### 5. Fix each hit

- **Names and figures:** replace with made-up ones. Mark numbers "Example:".
- **Ids and domains:** replace with obvious placeholders (`<ad set id>`, `your-store`).
- **Tokens and keys:** remove from the file, read them from an env var, and **rotate the key**. Removing it from the latest commit does not remove it from history or from anyone's clone.
- **In commit messages or old commits:** if the repo has never been pushed, rewrite the history before the first push. If it has, treat the data as exposed: rotate keys and tell the owner.
- **Allow rule:** only for matches you have read and judged safe. Keep the allow file short and specific.

Run the scan again until it prints PASS.

### 6. Read it once as an outsider

The scanner only catches what it knows. After PASS, skim the changed files for things no pattern covers: a client's product names, a distinctive offer line, a screenshot with an account name in the corner, a store's unusual price. Images and PDFs are skipped by the script; open them.

## Rules for credentials

- Scripts read keys from env vars, never from a file path written into the code.
- Never print a credential to check it. Print a boolean or its length.
- Never pipe a credential through a masking step that can fail open. One audit printed about a dozen plaintext keys into a session log when a masking command failed.
- When filtering an env dump, match exact variable names (`^API_URL=`), not partial patterns that also match `API_KEY`.
- Any key printed to a log or chat is treated as exposed and rotated.

## Common traps

- Real data in test fixtures because it was "just there".
- The terms file committed into the repo it protects.
- Scanning only the working tree while the leak sits in a commit message or an earlier commit.
- Trusting PASS when the terms file is missing a spelling of the client's name.
- Assuming a minified or bundled build hides a key. It does not.
- Allow rules that are too broad (allowing every email on a domain you also use for clients).

## Worked example

A developer finishes a bug fix found on a live account and wants to push.

1. `python3 leak_scan.py . --terms ~/private-terms.txt --git-diff origin/main --git-log`
2. Output: 3 hits. A test fixture holds a real campaign name and a real daily revenue figure. A comment holds a long numeric ad set id.
3. Fix: campaign name to `TEST_SALE_CATALOG`, figure to `10,000` with an "example" comment, id to `<ad set id>`.
4. Second run: PASS.
5. Skim of the diff finds a product name the terms file did not have. Replaced, and the name added to the terms file.
6. Push.

## What good output looks like

- The scan runs before every push and prints PASS.
- Every hit was fixed or covered by a narrow, reviewed allow rule.
- Any exposed key was rotated, not just deleted.
- The terms file grows each time a new name is found by eye.
