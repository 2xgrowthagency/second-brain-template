#!/usr/bin/env bash
# Set up a fresh clone of the second-brain template. Safe to run more than once.
#
# Usage:
#   ./bootstrap.sh                                  # asks for your name and company
#   ./bootstrap.sh --name "Sam Lee" --company "Acme" # no prompts
#   ./bootstrap.sh --no-hook                         # skip the git pre-commit hook
set -euo pipefail
cd "$(dirname "$0")"

NAME=""; COMPANY=""; HOOK=1
while [ $# -gt 0 ]; do
  case "$1" in
    --name) NAME="${2:-}"; shift 2 ;;
    --company) COMPANY="${2:-}"; shift 2 ;;
    --no-hook) HOOK=0; shift ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

# Re-use saved answers on a re-run.
if [ -f .brain-config ]; then
  # shellcheck disable=SC1091
  . ./.brain-config
  NAME="${NAME:-${BRAIN_NAME:-}}"; COMPANY="${COMPANY:-${BRAIN_COMPANY:-}}"
fi
if [ -z "$NAME" ] && [ -t 0 ]; then read -r -p "Your name: " NAME; fi
if [ -z "$COMPANY" ] && [ -t 0 ]; then read -r -p "Your company: " COMPANY; fi
[ -n "$NAME" ] || { echo "A name is required (use --name)." >&2; exit 2; }
COMPANY="${COMPANY:-My Company}"

slug="$(printf '%s' "$NAME" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+|-+$//g')"
today="$(date +%Y-%m-%d)"

# 1. Make sure every folder exists.
for d in inbox profile work/clients/active work/people work/meetings work/sops work/ideas \
         research plans knowledge/concepts docs templates scripts tests; do
  mkdir -p "$d"
done

# 2. Fill in the name placeholders (only the two ours; {{title}} and {{date}} are left for templates).
esc() { printf '%s' "$1" | sed -e 's/[\/&|]/\\&/g'; }
n_esc="$(esc "$NAME")"; c_esc="$(esc "$COMPANY")"
find . -type f -name '*.md' -not -path './.git/*' -not -path './.obsidian/*' -not -path './templates/*' | while read -r f; do
  if grep -q -e '{{YOUR_NAME}}' -e '{{COMPANY}}' "$f"; then
    sed -i.bak -e "s|{{YOUR_NAME}}|$n_esc|g" -e "s|{{COMPANY}}|$c_esc|g" "$f" && rm -f "$f.bak"
  fi
done

# 3. Create your profile note from the template (never overwrites an existing one).
profile="profile/$slug.md"
if [ ! -f "$profile" ]; then
  sed -e "s|{{YOUR_NAME}}|$n_esc|g" -e "s|{{date}}|$today|g" templates/profile-note.md > "$profile"
  echo "created $profile"
else
  echo "kept existing $profile"
fi
# Home.md is stamped with today's date the first time only.
sed -i.bak "s|^updated: 2000-01-01|updated: $today|" Home.md && rm -f Home.md.bak

# 4. Save answers so re-runs are quiet.
printf 'BRAIN_NAME=%q\nBRAIN_COMPANY=%q\nBRAIN_PROFILE=%q\n' "$NAME" "$COMPANY" "$profile" > .brain-config

# 5. Optional: block commits that have broken links.
if [ "$HOOK" -eq 1 ] && [ -d .git ]; then
  cat > .git/hooks/pre-commit <<'HOOK'
#!/usr/bin/env bash
python3 scripts/check_links.py >/dev/null || { echo "pre-commit: broken links, run: python3 scripts/check_links.py"; exit 1; }
HOOK
  chmod +x .git/hooks/pre-commit
  echo "installed git pre-commit hook (link check)"
fi

# 6. Prove it works.
python3 scripts/check_links.py
bash tests/test_structure.sh
echo "Bootstrap done for $NAME ($COMPANY). Next: paste START-PROMPT.md into your agent."
