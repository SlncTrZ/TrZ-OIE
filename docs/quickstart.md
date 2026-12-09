# Bắt đầu nhanh

## 1. Yêu cầu

- Python 3.11–3.14 (khuyến nghị 3.14)
- Node.js ≥ 26 và pnpm (chỉ cần khi dùng TUI/desktop/web)
- Git

## 2. Cài đặt

```bash
git clone https://github.com/SlncTrZ/TrZ-OIE.git
cd TrZ-OIE
source ./activate          # Linux/macOS/WSL2
# hoặc: . .\activate.ps1   # Windows PowerShell
```

`activate` tạo môi trường Python/Node do PM quản lý, không đụng môi trường hệ thống.

## 3. Cấu hình model

```bash
trz-oie model
```

Hoặc đặt khoá trực tiếp trong `~/.hermes/.env`:

```dotenv
OPENROUTER_API_KEY=...
```

`~/.hermes/config.yaml` giữ cấu hình phi bí mật (model mặc định, terminal backend,
compression...). Quy tắc: **`.env` chỉ chứa secret**, thiết lập hành vi nằm trong
`config.yaml`.

## 4. Chạy

```bash
trz-oie               # CLI tương tác
trz-oie gateway start # gateway Telegram/Discord/Slack/...
trz-oie setup         # wizard từng bước
```

## 5. Kiểm tra sức khoẻ

```bash
trz-oie doctor
trz-oie --version
```
