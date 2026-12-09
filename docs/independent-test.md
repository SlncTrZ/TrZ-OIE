# Kiểm thử trên thiết bị độc lập

Mục tiêu: cài TrZ-OIE trên một máy khác (không có sẵn mã nguồn, không có `.venv`
của máy phát triển) và chạy được các lệnh cơ bản.

## 0. Yêu cầu tối thiểu

| Thành phần | Phiên bản | Ghi chú |
| --- | --- | --- |
| Python | 3.11 – 3.14 (khuyến nghị 3.14) | Có thể dùng `uv` để tự tải |
| uv | ≥ 0.11 | `pip install uv` hoặc winget/brew |
| Git | bất kỳ | để clone |
| Node.js + pnpm | Node ≥ 26, pnpm 12 | **chỉ cần** cho TUI/desktop/web; CLI Python chạy không cần |

## 1. Cài bằng PM (đường chính thức, có sẵn tool pin)

### Windows

```powershell
git clone --depth 1 https://github.com/SlncTrZ/TrZ-OIE.git $env:TEMP\trz-oie
cd $env:TEMP\trz-oie
powershell -NoProfile -ExecutionPolicy Bypass -File .\setup-hermes.ps1 -RuntimeOnly
. .\activate.ps1
trz-oie --version
python scripts\device_smoke.py
```

### Linux / macOS

```bash
git clone --depth 1 https://github.com/SlncTrZ/TrZ-OIE.git ~/trz-oie
cd ~/trz-oie
./setup-hermes.sh --runtime-only
source ./activate
trz-oie --version
python scripts/device_smoke.py
```

`activate` đưa `trz-oie` (và alias `hermes`) vào shell hiện tại; `deactivate` gỡ ra.

## 2. Cài nhanh bằng uv (không cần PM)

### Windows (PowerShell)

```powershell
git clone --depth 1 https://github.com/SlncTrZ/TrZ-OIE.git $env:TEMP\trz-oie
cd $env:TEMP\trz-oie
py -3.14 -m pip install uv        # nếu chưa có uv
uv sync --frozen --no-dev
.\.venv\Scripts\trz-oie.exe --version
.\.venv\Scripts\trz-oie.exe doctor
```

### Linux / macOS

```bash
git clone --depth 1 https://github.com/SlncTrZ/TrZ-OIE.git ~/trz-oie
cd ~/trz-oie
python3 -m pip install uv
uv sync --frozen --no-dev
./.venv/bin/trz-oie --version
./.venv/bin/trz-oie doctor
```

## 3. Cấu hình lần đầu

```bash
trz-oie setup        # wizard: chọn provider + API key của bạn
trz-oie model        # hoặc chọn model trực tiếp
```

TrZ-OIE **không** có provider/portal mặc định của nhà cung cấp gốc: lần chạy đầu
tiên luôn hỏi API key hoặc endpoint của chính bạn (`OPENROUTER_API_KEY`,
`OPENAI_API_KEY`, Ollama/vLLM nội bộ...).

## 4. Checklist nghiệm thu

| # | Lệnh | Kỳ vọng |
| --- | --- | --- |
| 1 | `trz-oie --version` | in `TrZ-OIE v0.1.0` (hoặc tag mới hơn), không lỗi mạng |
| 2 | `trz-oie --help` | usage hiển thị `trz-oie`, không có lệnh `portal` |
| 3 | `trz-oie doctor` | chạy hết, chỉ nhắc "Run 'trz-oie setup'" khi chưa có key |
| 4 | `trz-oie setup --non-interactive` | không crash, in hướng dẫn |
| 5 | `trz-oie model --help` | liệt kê provider, **không** có `nous` |
| 6 | `trz-oie chat -q "xin chào"` | chỉ chạy khi đã cấu hình key; trả lời bình thường |
| 7 | `trz-oie gateway --help` | gateway khả dụng |
| 8 | `trz-oie update --check` | trỏ `github.com/SlncTrZ/TrZ-OIE`, báo đã mới nhất |

Kiểm tra một lệnh (khuyến nghị chạy đầu tiên trên máy mới):

```bash
python scripts/device_smoke.py
```

Kỳ vọng toàn bộ dòng là `[PASS]` và dòng cuối `OK: device smoke checks passed`.

Chỉ kiểm tra dấu vết thương hiệu:

```bash
python scripts/audit_brand_residue.py
# OK: no unexpected Nous Research branding or credentials
```

## 5. Docker (tuỳ chọn)

Máy test cần Docker Engine + compose plugin:

```bash
HERMES_UID=$(id -u) HERMES_GID=$(id -g) docker compose up -d --build
docker compose logs -f gateway
```

Compose build từ chính mã nguồn (`build: .`), không kéo image đã publish — nên
máy test không cần registry riêng.

## 6. Dữ liệu & gỡ cài đặt

- Dữ liệu người dùng: `~/.hermes/` (`config.yaml`, `.env`, `logs/`, `skills/`).
  Tên thư mục là định danh kế thừa, cố ý giữ để tương thích dữ liệu.
- Gỡ: xoá thư mục clone và `~/.hermes/` (không có service hệ thống nào được cài
  trừ khi bạn chạy `trz-oie gateway install`).
