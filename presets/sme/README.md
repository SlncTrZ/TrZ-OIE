# Preset cấu hình TrZ-OIE cho Doanh nghiệp vừa & nhỏ và Cá nhân

Sao chép một preset phù hợp vào `~/.hermes/config.yaml` (hoặc vào profile riêng:
`~/.hermes/profiles/<ten>/config.yaml`), rồi đặt API key tương ứng trong `.env`.

| Preset | Đối tượng | Model | Cô lập lệnh |
|---|---|---|---|
| `individual-personal.yaml` | Cá nhân làm việc hàng ngày | OpenRouter (tuỳ chọn model) | `local` + duyệt lệnh nguy hiểm |
| `sme-team-docker.yaml` | Nhóm 5–30 người chạy gateway chung | OpenRouter / OpenAI / Anthropic | `docker` sandbox + `redact_secrets` |
| `sme-onprem-ollama.yaml` | Doanh nghiệp yêu cầu dữ liệu tại chỗ | Ollama / vLLM nội bộ | `docker` + `allow_private_urls: true` (cho endpoint nội bộ) |

## Cách áp dụng nhanh

```bash
cp presets/sme/individual-personal.yaml ~/.hermes/config.yaml
trz-oie model     # hoặc đặt OPENROUTER_API_KEY trong ~/.hermes/.env
trz-oie doctor
```

Cài thêm bộ skill nghiệp vụ SME (tự chọn):

```bash
trz-oie skills install official/sme/vn-customer-support
trz-oie skills install official/sme/vn-invoice-ops
trz-oie skills install official/sme/vn-hr-screening
trz-oie skills install official/sme/vn-daily-ops-brief
```
