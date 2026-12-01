#!/bin/bash
# Copies each skill in skills/ to its own public repo github.com/<owner>/<skill>.
# Usage: tools/sync-skill-repos.sh [skill ...]   (no args = all skills)
set -euo pipefail
OWNER="${OWNER:-vishant-art}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${OUT:-$HOME/cosmisk-skill-repos}"
mkdir -p "$OUT"
names=("$@"); [ ${#names[@]} -eq 0 ] && names=($(ls "$ROOT/skills"))
for n in "${names[@]}"; do
  src="$ROOT/skills/$n"; dst="$OUT/$n"
  [ -f "$src/SKILL.md" ] || { echo "skip $n (no SKILL.md)"; continue; }
  what=$(grep -E "^\| \[$n\]" "$ROOT/README.md" | awk -F'|' '{print $3}' | sed 's/^ *//; s/ *$//')
  case "$n" in
    meta-*|d2c-meta-account-audit) caution="Read the rules in SKILL.md before letting Claude change a live ad account. Start with dry runs and check every change it reports." ;;
    *) caution="Read the rules in SKILL.md and check what Claude produces before you use it." ;;
  esac
  mkdir -p "$dst"; [ -d "$dst/.git" ] || git -C "$dst" init -q -b main
  rsync -a --delete --exclude .git --exclude .readme.md --exclude __pycache__ --exclude '*.pyc' "$src/" "$dst/"
  cp "$ROOT/LICENSE" "$dst/LICENSE"
  cat > "$dst/README.md" <<MD
# $n

$what

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/$OWNER/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

\`\`\`bash
git clone https://github.com/$OWNER/$n ~/.claude/skills/$n
\`\`\`

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's \`.claude/skills/\` folder.

$( [ -f "$src/.readme.md" ] && cat "$src/.readme.md" )

## Inside

- \`SKILL.md\`: the method and the rules, with the reason for each.
$( [ -d "$src/scripts" ] && echo "- \`scripts/\`: helper scripts. Run any of them with \`--help\` first." )
$( [ -d "$src/references" ] && echo "- \`references/\`: longer reference material the skill reads when needed." )
$( [ -d "$src/examples" ] && echo "- \`examples/\`: sample data to try the scripts on." )

## Use with care

$caution Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
MD
  sed -i '' '/^$/N;/^\n$/D' "$dst/README.md"
  git -C "$dst" add -A
  git -C "$dst" -c user.name=Cosmisk -c user.email=noreply@cosmisk.com commit -q -m "Sync from cosmisk-skills" || echo "$n: no changes"
  if ! gh repo view "$OWNER/$n" >/dev/null 2>&1; then
    # GitHub refuses repo creation after ~9 in a row; retry with waits and space out new repos.
    for try in 1 2 3 4 5 6 7 8 9 10; do
      gh repo create "$OWNER/$n" --public --source="$dst" --remote=origin --push --description "$(echo "$what" | cut -c1-340)" >/dev/null 2>&1 && break
      gh repo view "$OWNER/$n" >/dev/null 2>&1 && { git -C "$dst" remote get-url origin >/dev/null 2>&1 || git -C "$dst" remote add origin "https://github.com/$OWNER/$n.git"; git -C "$dst" push -q -u origin main; break; }
      echo "$n: create refused (try $try), waiting ${RETRY_WAIT:-300}s" >&2; sleep "${RETRY_WAIT:-300}"
    done
    gh repo edit "$OWNER/$n" --add-topic claude-code --add-topic claude-skills --add-topic meta-ads >/dev/null
    sleep "${CREATE_GAP:-60}"
  else
    git -C "$dst" push -q origin main
  fi
  echo "https://github.com/$OWNER/$n"
done
