# TrZ-OIE

**Hệ thống AI Agents hỗ trợ chuyên sâu cho doanh nghiệp vừa và nhỏ và cá nhân ứng dụng AI vào công việc.**

TrZ-OIE là nền tảng agent tự trị, chạy được trên máy cá nhân, VPS hoặc cụm GPU. Một
lõi agent duy nhất phục vụ CLI, TUI, desktop app, web dashboard, editor (ACP) và
gateway nhắn tin (Telegram, Discord, Slack, WhatsApp, Signal, Email...).

> TrZ-OIE là bản fork của **Hermes Agent** (Nous Research, MIT License). Xem
> [`LICENSE`](LICENSE) và [`NOTICE.md`](NOTICE.md) để biết thông tin bản quyền và
> danh sách thay đổi của bản fork.

## Tính năng chính

| Nhóm | Nội dung |
| --- | --- |
| **Giao diện terminal** | TUI đầy đủ: sửa nhiều dòng, gợi ý slash-command, lịch sử hội thoại, ngắt và chuyển hướng giữa chừng |
| **Đa kênh** | Telegram, Discord, Slack, WhatsApp, Signal, Email, Microsoft Teams... từ một gateway process |
| **Vòng học khép kín** | Bộ nhớ do agent tự quản, tự tạo skill sau tác vụ phức tạp, skill tự cải thiện khi dùng, tìm kiếm phiên cũ (FTS5) |
| **Tự động hoá định kỳ** | Cron scheduler gửi kết quả về bất kỳ kênh nào: báo cáo ngày, backup đêm, audit tuần |
| **Uỷ thác song song** | Sinh subagent độc lập cho các nhánh công việc song song |
| **Chạy mọi nơi** | Backend terminal: local, Docker, SSH, Modal, Daytona, Vercel Sandbox, Singularity/Apptainer |
| **Model tuỳ chọn** | OpenRouter, OpenAI, Anthropic, Google, Ollama, vLLM/endpoint nội bộ... không khoá nhà cung cấp |

## Cài đặt

### Windows (PowerShell)

```powershell
git clone https://github.com/SlncTrZ/TrZ-OIE.git
cd TrZ-OIE
. .\activate.ps1      # tạo/khởi động môi trường PM
trz-oie               # bắt đầu hội thoại
```

### Linux / macOS / WSL2

```bash
git clone https://github.com/SlncTrZ/TrZ-OIE.git
cd TrZ-OIE
source ./activate
trz-oie
```

> Lệnh `hermes` vẫn tồn tại như alias tương thích cho các script nội bộ.

## Bắt đầu nhanh

```bash
trz-oie                 # CLI tương tác
trz-oie model           # chọn nhà cung cấp / model
trz-oie tools           # bật/tắt tool
trz-oie setup           # wizard cấu hình toàn bộ
trz-oie gateway start   # chạy gateway đa kênh
trz-oie doctor          # chuẩn đoán lỗi
trz-oie update          # cập nhật từ kho TrZ-OIE
```

Cấu hình người dùng nằm trong `~/.hermes/` (`config.yaml`, `.env`, `logs/`); đây là
tên thư mục kế thừa từ upstream, giữ nguyên để tương thích dữ liệu.

## Dành cho doanh nghiệp vừa và nhỏ

- **Một agent, nhiều vai trò**: trợ lý vận hành, CSKH, tổng hợp báo cáo, xử lý tài liệu.
- **Chi phí thấp**: chạy trên VPS 5 USD hoặc máy văn phòng; model nội bộ qua Ollama/vLLM.
- **Dữ liệu tại chỗ**: không phụ thuộc dịch vụ đám mây của bên thứ ba nào; mọi API key do
  doanh nghiệp tự cấp.
- **Mở rộng bằng skill/plugin**: thêm quy trình nghiệp vụ mà không sửa lõi.

## Kiểm thử trên thiết bị độc lập

Xem [`docs/independent-test.md`](docs/independent-test.md) — cài bằng `setup-hermes` + `activate`
hoặc `uv sync`, rồi chạy `python scripts/device_smoke.py` để kiểm tra toàn bộ.

## Bảo mật

Đọc [`SECURITY.md`](SECURITY.md) để biết mô hình tin cậy, phạm vi báo lỗi bảo mật và
cách gửi báo cáo riêng tư.

## Giấy phép

MIT — giữ nguyên thông báo bản quyền gốc của Nous Research. Xem [`LICENSE`](LICENSE),
[`NOTICE.md`](NOTICE.md).

TrZ-OIE không liên kết, không được bảo trợ và không được chứng thực bởi Nous Research.
