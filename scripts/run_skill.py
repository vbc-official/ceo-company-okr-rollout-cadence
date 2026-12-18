#!/usr/bin/env python3
"""Python runner and input validator for ceo-company-okr-rollout-cadence."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "477",
  "slug": "ceo-company-okr-rollout-cadence",
  "title": "Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý",
  "description": "Thiết kế và vận hành chu trình OKR (Objectives and Key Results) toàn doanh nghiệp từ cấp công ty đến đội nhóm, thiết lập nhịp check-in hàng tuần, chấm điểm cuối quý và tách bạch OKR với cơ chế thưởng phạt cứng nhắc.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Định hướng chiến lược năm (OGSM/Kế hoạch năm)",
      "detail": "Các ưu tiên chiến lược của năm làm đầu vào cho OKR quý."
    },
    {
      "field": "Cơ cấu tổ chức & Danh sách các nhóm",
      "detail": "Các khối, phòng ban, nhóm dự án liên chức năng và người đứng đầu từng đơn vị."
    },
    {
      "field": "Hiện trạng cơ chế lương thưởng",
      "detail": "Cách tính thưởng quý/năm hiện tại để thiết kế ranh giới hợp lý giữa OKR và đánh giá lương."
    },
    {
      "field": "Công cụ theo dõi dự kiến",
      "detail": "Bảng tính tập trung hoặc phần mềm quản trị OKR để cập nhật tiến độ công khai."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết kế kiến trúc OKR và quy tắc vận hành",
      "actions": [
        "Quy định rõ số tầng OKR (khuyến nghị 2-3 tầng: Công ty - Phòng ban - Nhóm/Cá nhân tùy quy mô) và chu kỳ 90 ngày/quý.",
        "Ban hành nguyên tắc tách bạch OKR khỏi công thức trừ lương trực tiếp để khuyến khích đặt mục tiêu tham vọng."
      ]
    },
    {
      "stepTitle": "Soạn thảo OKR cấp Công ty trước 2 tuần đầu quý",
      "actions": [
        "Ban giám đốc chốt 3-4 Objectives cấp công ty; mỗi Objective đi kèm 3-4 Key Results định lượng rõ chỉ số gốc (baseline) và đích đến (target).",
        "Phân loại rõ đâu là Committed OKR (bắt buộc đạt 1.0) và Aspirational OKR (đạt 0.7 đã là thành công)."
      ]
    },
    {
      "stepTitle": "Đồng bộ hóa OKR phòng ban (Top-down & Bottom-up)",
      "actions": [
        "Các phòng ban tự đề xuất khoảng 50-60% OKR đóng góp trực tiếp cho OKR công ty (bottom-up) kết hợp 40-50% yêu cầu từ trên xuống.",
        "Tổ chức phiên Alignment để kiểm tra các Key Results phụ thuộc chéo (ví dụ Sales phụ thuộc Marketing hoặc Tech) và ký cam kết phối hợp."
      ]
    },
    {
      "stepTitle": "Vận hành nhịp Check-in hàng tuần (Weekly Cadence)",
      "actions": [
        "Thiết lập buổi check-in 15-20 phút mỗi thứ Hai đầu tuần theo cấu trúc: Tiến độ KR (0.0-1.0), Mức độ tự tin (Đỏ/Vàng/Xanh), Trở ngại và Việc ưu tiên tuần này.",
        "Cập nhật trạng thái công khai trên hệ thống trước giờ họp để không mất thời gian đọc báo cáo."
      ]
    },
    {
      "stepTitle": "Đánh giá giữa kỳ, Chấm điểm cuối quý và Retrospective",
      "actions": [
        "Thực hiện rà soát giữa quý (tuần 6-7) để điều chỉnh hành động kịp thời với các KR đang ở trạng thái Vàng/Đỏ.",
        "Cuối quý tổ chức chấm điểm (0.0 - 1.0), tổng kết bài học kinh nghiệm (Retrospective) và dùng kết quả làm đầu vào cho chu kỳ quý mới."
      ]
    }
  ],
  "rules": [
    "Thang chấm điểm Google OKR: 0.0 - 0.3 (Đỏ - không đạt), 0.4 - 0.6 (Vàng - có tiến bộ nhưng chưa tới đích), 0.7 - 1.0 (Xanh - hoàn thành tốt/đột phá).",
    "Quy tắc 3x3: Tối đa 3 Objectives cho mỗi cấp và tối đa 3-4 Key Results cho mỗi Objective.",
    "Bài kiểm tra Key Result chuẩn: KR phải chứa con số đo lường được và phản ánh kết quả (Outcome), không phải đầu việc (Output/Task)."
  ],
  "pitfalls": [
    "Viết Key Results dưới dạng 'Hoàn thành dự án X' hoặc 'Ra mắt tính năng Y' thay vì chỉ số tác động thực tế của dự án/tính năng đó.",
    "Gắn 100% thưởng/phạt theo điểm OKR khiến nhân viên cố tình đặt mục tiêu thấp (sandbagging) để dễ đạt 1.0.",
    "Bỏ bê nhịp check-in hàng tuần sau 3 tuần đầu tiên, dẫn đến cuối quý mới phát hiện mục tiêu trễ hạn."
  ],
  "checklist": [
    "Tài liệu Hướng dẫn triển khai OKR nội bộ (OKR Playbook) dài 3-5 trang.",
    "Bộ OKR cấp Công ty và các phòng ban cho quý hiện tại đã được rà soát chuẩn hóa.",
    "Mẫu biên bản Check-in hàng tuần (Confidence level + Blockers + Priorities).",
    "Bảng chấm điểm OKR cuối quý và báo cáo bài học kinh nghiệm (Retrospective)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
