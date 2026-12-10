# Triển khai cho doanh nghiệp vừa và nhỏ

## 1. Bài toán điển hình

| Vai trò | Việc agent làm |
| --- | --- |
| Trợ lý điều hành | Tổng hợp email/tin nhắn, nhắc việc, soạn thảo văn bản |
| CSKH | Trả lời theo kịch bản, phân loại ticket, tra cứu tài liệu nội bộ |
| Kế toán – vận hành | Trích xuất hoá đơn, đối chiếu bảng tính, báo cáo định kỳ |
| Nhân sự | Sàng lọc CV, lịch phỏng vấn, onboarding checklist |
| Kỹ thuật | Đọc log, chạy kiểm tra, tổng hợp sự cố |

## 2. Kiến trúc khuyến nghị

```
Nhân viên ── Telegram/Slack ──► TrZ-OIE Gateway ──► Agent core
                                      │                 │
                                      │                 ├─ Terminal backend (Docker/SSH)
                                      │                 ├─ Skills nội bộ (quy trình)
                                      │                 └─ Model nội bộ (Ollama/vLLM)
                                      └─ Cron: báo cáo ngày/tuần
```

- **Một gateway** chạy trên VPS nội bộ hoặc máy chủ văn phòng.
- **Docker backend** cho mọi lệnh shell để giới hạn phạm vi.
- **Skill riêng** đóng gói quy trình nghiệp vụ (không sửa lõi): xem `optional-skills/sme/` (`vn-customer-support`, `vn-invoice-ops`, `vn-hr-screening`, `vn-daily-ops-brief`).
- **Preset cấu hình sẵn**: xem [`presets/sme/`](../presets/sme/README.md) (`individual-personal.yaml`, `sme-team-docker.yaml`, `sme-onprem-ollama.yaml`).
- **Model nội bộ** nếu dữ liệu không được ra ngoài.

## 3. Phân quyền

- Mỗi kênh có allowlist riêng; không dùng `GATEWAY_ALLOW_ALL_USERS` ở production.
- Bật `approval` cho lệnh nguy hiểm; cấu hình `security.*` trong `config.yaml`.
- Với nhiều phòng ban, tạo profile riêng: `trz-oie profile create <ten>`.

## 4. Chi phí

- Hạ tầng: 1 VPS 2 vCPU/4 GB là đủ cho 5–20 người dùng.
- Model: ưu tiên model mở chạy nội bộ; dùng API trả phí chỉ cho tác vụ khó.
- Theo dõi bằng `trz-oie insights` và `trz-oie usage`.

## 5. Vận hành

```bash
trz-oie doctor            # kiểm tra sức khoẻ
trz-oie gateway status    # trạng thái gateway
trz-oie logs              # xem log
trz-oie backup            # sao lưu trạng thái
```

Lịch khuyến nghị: backup hằng đêm, kiểm tra `doctor` hằng tuần, nâng cấp theo
nhịp tháng sau khi chạy thử trên profile staging.
