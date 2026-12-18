#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="308"
SKILL_SLUG="seo-content-pruning-refresh-playbook"
REPO_URL="https://github.com/vbc-official/seo-content-pruning-refresh-playbook.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "12-16 Month Performance Data" "Google Search Console clicks/impressions/position trends and GA4 organic sessions + conversions per URL."
  printf '  - %s: %s\n' "Backlink & Authority Metrics" "Referring domains count per URL from Ahrefs, Semrush, or Search Console Links report."
  printf '  - %s: %s\n' "URL Publication & Update Dates" "CMS inventory showing publish dates, last modified dates, word counts, and categories."
  printf '  - %s: %s\n' "Current Product & Positioning Notes" "Updated features, pricing, screenshots, and deprecated offerings that must be reflected."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale."
  printf '%s\n' "2. [ ] 301 redirect and internal-link cleanup map for all consolidated and pruned URLs."
  printf '%s\n' "3. [ ] Refresh briefs for top 10-20 high-upside decaying pages."
  printf '%s\n' "4. [ ] 90-day post-audit tracking dashboard measuring click recovery and indexed-page efficiency."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
