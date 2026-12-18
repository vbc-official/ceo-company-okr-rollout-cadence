#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
