#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="477"
SKILL_SLUG="ceo-company-okr-rollout-cadence"
REPO_URL="https://github.com/vbc-official/ceo-company-okr-rollout-cadence.git"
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
  printf '  - %s: %s\n' "Định hướng chiến lược năm (OGSM/Kế hoạch năm)" "Các ưu tiên chiến lược của năm làm đầu vào cho OKR quý."
  printf '  - %s: %s\n' "Cơ cấu tổ chức & Danh sách các nhóm" "Các khối, phòng ban, nhóm dự án liên chức năng và người đứng đầu từng đơn vị."
  printf '  - %s: %s\n' "Hiện trạng cơ chế lương thưởng" "Cách tính thưởng quý/năm hiện tại để thiết kế ranh giới hợp lý giữa OKR và đánh giá lương."
  printf '  - %s: %s\n' "Công cụ theo dõi dự kiến" "Bảng tính tập trung hoặc phần mềm quản trị OKR để cập nhật tiến độ công khai."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu Hướng dẫn triển khai OKR nội bộ (OKR Playbook) dài 3-5 trang."
  printf '%s\n' "2. [ ] Bộ OKR cấp Công ty và các phòng ban cho quý hiện tại đã được rà soát chuẩn hóa."
  printf '%s\n' "3. [ ] Mẫu biên bản Check-in hàng tuần (Confidence level + Blockers + Priorities)."
  printf '%s\n' "4. [ ] Bảng chấm điểm OKR cuối quý và báo cáo bài học kinh nghiệm (Retrospective)."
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
