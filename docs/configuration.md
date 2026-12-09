# Cấu hình

## Vị trí file

| Đường dẫn | Nội dung |
| --- | --- |
| `~/.hermes/config.yaml` | Cấu hình hành vi (model, terminal, compression, gateway, cron...) |
| `~/.hermes/.env` | **Chỉ secret**: API key, bot token, mật khẩu SMTP... |
| `~/.hermes/logs/` | Log runtime, trajectory phiên |
| `~/.hermes/skills/` | Skill do người dùng/agent tạo |
| `~/.hermes/plugins/` | Plugin cài thêm |

Tên thư mục `~/.hermes` là định danh nội bộ kế thừa từ upstream, giữ nguyên để
tương thích dữ liệu.

## Nhà cung cấp model

TrZ-OIE hỗ trợ mọi endpoint tương thích OpenAI/Anthropic:

```yaml
model:
  provider: openrouter      # openrouter | openai | anthropic | google | ollama | custom
  default: anthropic/claude-sonnet-4.5
```

Với endpoint nội bộ:

```yaml
model:
  provider: custom
  base_url: http://10.0.0.5:8000/v1
  default: qwen3-32b
```

## Terminal backend

```yaml
terminal:
  backend: local   # local | docker | ssh | modal | daytona | vercel_sandbox
```

Doanh nghiệp nên dùng `docker` hoặc `ssh` để cô lập lệnh agent chạy.

## Gateway đa kênh

```bash
trz-oie gateway setup   # chọn Telegram/Discord/Slack/...
trz-oie gateway start
```

Allowlist người dùng theo từng kênh nằm trong `.env`
(`TELEGRAM_ALLOWED_USERS`, `DISCORD_ALLOWED_USERS`...). Không bật
`GATEWAY_ALLOW_ALL_USERS` trên môi trường thật.

## Cron

```bash
trz-oie cron add
```

Job cron chạy bằng ngôn ngữ tự nhiên, gửi kết quả về kênh đã cấu hình.

## Nâng cấp

```bash
trz-oie update
```

Nguồn cập nhật duy nhất là `https://github.com/SlncTrZ/TrZ-OIE`. Nếu bản cài là
fork nội bộ, đặt `HERMES_REPO_URL` khi chạy installer để trỏ về kho của bạn.
