# Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-company-okr-rollout-cadence` | **Giấy phép:** MIT

Thiết kế và vận hành chu trình OKR (Objectives and Key Results) toàn doanh nghiệp từ cấp công ty đến đội nhóm, thiết lập nhịp check-in hàng tuần, chấm điểm cuối quý và tách bạch OKR với cơ chế thưởng phạt cứng nhắc.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn chuyển từ giao KPI áp đặt sang cơ chế mục tiêu linh hoạt, thúc đẩy tính chủ động và đột phá theo quý.
- Đã từng áp dụng OKR nhưng thất bại do nhân viên coi OKR như danh sách công việc thường ngày hoặc sợ đặt mục tiêu cao vì gắn chặt với lương thưởng.
- Cần đồng bộ hóa tiến độ các nhóm chức năng (Cross-functional) trong các dự án tăng trưởng nhanh.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-company-okr-rollout-cadence` để thực hiện: Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung quản trị mục tiêu OKR (John Doerr - Measure What Matters & Radical Focus của Christina Wodtke).
- Nguyên tắc phân tách Committed OKRs (cam kết đạt 100%) và Aspirational/Moonshot OKRs (mục tiêu đột phá, kỳ vọng đạt 70%).
- Quy chế nội bộ doanh nghiệp về đánh giá hiệu suất lao động (KPI/OKR) phù hợp Bộ luật Lao động 2019.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Định hướng chiến lược năm (OGSM/Kế hoạch năm)** | Các ưu tiên chiến lược của năm làm đầu vào cho OKR quý. |
| **Cơ cấu tổ chức & Danh sách các nhóm** | Các khối, phòng ban, nhóm dự án liên chức năng và người đứng đầu từng đơn vị. |
| **Hiện trạng cơ chế lương thưởng** | Cách tính thưởng quý/năm hiện tại để thiết kế ranh giới hợp lý giữa OKR và đánh giá lương. |
| **Công cụ theo dõi dự kiến** | Bảng tính tập trung hoặc phần mềm quản trị OKR để cập nhật tiến độ công khai. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Định hướng chiến lược năm (OGSM/Kế hoạch năm)": "<Các ưu tiên chiến lược của năm làm đầu vào cho O>",
  "Cơ cấu tổ chức & Danh sách các nhóm": "<Các khối, phòng ban, nhóm dự án liên chức năng v>",
  "Hiện trạng cơ chế lương thưởng": "<Cách tính thưởng quý/năm hiện tại để thiết kế ra>",
  "Công cụ theo dõi dự kiến": "<Bảng tính tập trung hoặc phần mềm quản trị OKR đ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết kế kiến trúc OKR và quy tắc vận hành
  - Quy định rõ số tầng OKR (khuyến nghị 2-3 tầng: Công ty - Phòng ban - Nhóm/Cá nhân tùy quy mô) và chu kỳ 90 ngày/quý.
  - Ban hành nguyên tắc tách bạch OKR khỏi công thức trừ lương trực tiếp để khuyến khích đặt mục tiêu tham vọng.

### Bước 2: Soạn thảo OKR cấp Công ty trước 2 tuần đầu quý
  - Ban giám đốc chốt 3-4 Objectives cấp công ty; mỗi Objective đi kèm 3-4 Key Results định lượng rõ chỉ số gốc (baseline) và đích đến (target).
  - Phân loại rõ đâu là Committed OKR (bắt buộc đạt 1.0) và Aspirational OKR (đạt 0.7 đã là thành công).

### Bước 3: Đồng bộ hóa OKR phòng ban (Top-down & Bottom-up)
  - Các phòng ban tự đề xuất khoảng 50-60% OKR đóng góp trực tiếp cho OKR công ty (bottom-up) kết hợp 40-50% yêu cầu từ trên xuống.
  - Tổ chức phiên Alignment để kiểm tra các Key Results phụ thuộc chéo (ví dụ Sales phụ thuộc Marketing hoặc Tech) và ký cam kết phối hợp.

### Bước 4: Vận hành nhịp Check-in hàng tuần (Weekly Cadence)
  - Thiết lập buổi check-in 15-20 phút mỗi thứ Hai đầu tuần theo cấu trúc: Tiến độ KR (0.0-1.0), Mức độ tự tin (Đỏ/Vàng/Xanh), Trở ngại và Việc ưu tiên tuần này.
  - Cập nhật trạng thái công khai trên hệ thống trước giờ họp để không mất thời gian đọc báo cáo.

### Bước 5: Đánh giá giữa kỳ, Chấm điểm cuối quý và Retrospective
  - Thực hiện rà soát giữa quý (tuần 6-7) để điều chỉnh hành động kịp thời với các KR đang ở trạng thái Vàng/Đỏ.
  - Cuối quý tổ chức chấm điểm (0.0 - 1.0), tổng kết bài học kinh nghiệm (Retrospective) và dùng kết quả làm đầu vào cho chu kỳ quý mới.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thang chấm điểm Google OKR: 0.0 - 0.3 (Đỏ - không đạt), 0.4 - 0.6 (Vàng - có tiến bộ nhưng chưa tới đích), 0.7 - 1.0 (Xanh - hoàn thành tốt/đột phá).
- Quy tắc 3x3: Tối đa 3 Objectives cho mỗi cấp và tối đa 3-4 Key Results cho mỗi Objective.
- Bài kiểm tra Key Result chuẩn: KR phải chứa con số đo lường được và phản ánh kết quả (Outcome), không phải đầu việc (Output/Task).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Viết Key Results dưới dạng 'Hoàn thành dự án X' hoặc 'Ra mắt tính năng Y' thay vì chỉ số tác động thực tế của dự án/tính năng đó.
- [!] Gắn 100% thưởng/phạt theo điểm OKR khiến nhân viên cố tình đặt mục tiêu thấp (sandbagging) để dễ đạt 1.0.
- [!] Bỏ bê nhịp check-in hàng tuần sau 3 tuần đầu tiên, dẫn đến cuối quý mới phát hiện mục tiêu trễ hạn.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu Hướng dẫn triển khai OKR nội bộ (OKR Playbook) dài 3-5 trang.
- [ ] Bộ OKR cấp Công ty và các phòng ban cho quý hiện tại đã được rà soát chuẩn hóa.
- [ ] Mẫu biên bản Check-in hàng tuần (Confidence level + Blockers + Priorities).
- [ ] Bảng chấm điểm OKR cuối quý và báo cáo bài học kinh nghiệm (Retrospective).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-company-okr-rollout-cadence.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-company-okr-rollout-cadence` (Windows) hoặc `~/.gemini/config/plugins/ceo-company-okr-rollout-cadence` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-company-okr-rollout-cadence/` vào `.agents/skills/ceo-company-okr-rollout-cadence` hoặc `.claude/skills/ceo-company-okr-rollout-cadence`.

### Cấu trúc tệp trong Repository
```text
ceo-company-okr-rollout-cadence/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-company-okr-rollout-cadence/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
