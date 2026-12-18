#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="293"
SKILL_SLUG="uxd-landing-page-visual-storytelling"
REPO_URL="https://github.com/vbc-official/uxd-landing-page-visual-storytelling.git"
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
  printf '  - %s: %s\n' "Target Audience & Pain Point" "Primary visitor persona, their current alternative, and top desired outcome."
  printf '  - %s: %s\n' "Primary & Secondary CTAs" "Main conversion goal (Start free trial, Book demo) and low-friction fallback (Watch 2-min demo)."
  printf '  - %s: %s\n' "Proof Assets" "Customer logos, quantified metrics, case studies, G2/review badges, or security certifications."
  printf '  - %s: %s\n' "Visual Assets" "Product screenshots, short looping demos, or architectural diagrams."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Full-page narrative wireframe from Hero to Closing CTA with section-by-section goals."
  printf '%s\n' "2. [ ] Above-the-fold copy & visual composition passing the 5-second clarity check on 1280x720 and 375x812."
  printf '%s\n' "3. [ ] Proof placement map pairing logos, metrics, and attributed testimonials with conversion points."
  printf '%s\n' "4. [ ] Performance & asset checklist (hero image LCP optimization, legible UI crops, zero auto-playing noisy video)."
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
