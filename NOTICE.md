# NOTICE

TrZ-OIE — Hệ thống AI Agents cho doanh nghiệp vừa và nhỏ và cá nhân.

## Nguồn gốc (upstream)

TrZ-OIE là bản fork của **Hermes Agent**, phát triển bởi Nous Research:

- Kho gốc: `https://github.com/NousResearch/hermes-agent`
- Commit gốc tại thời điểm fork: `d84593ea`
- Giấy phép: MIT (xem `LICENSE`)

## Bản quyền

```
Copyright (c) 2025 Nous Research        (mã nguồn gốc, giữ nguyên theo MIT License)
Copyright (c) 2026 TrZ-OIE              (các thay đổi của bản fork này)
```

Toàn bộ thông báo bản quyền và giấy phép MIT của upstream được giữ nguyên
trong `LICENSE`. Không có phần nào của thông báo gốc bị sửa đổi hay loại bỏ.

## Thay đổi của bản fork

Bản fork này đã thực hiện các thay đổi sau so với upstream:

1. Gỡ bỏ toàn bộ thương hiệu, logo, tên sản phẩm và nội dung quảng bá của
   Nous Research khỏi bề mặt người dùng.
2. Gỡ bỏ mọi thông tin xác thực, endpoint dịch vụ và OAuth client của Nous
   Research (portal, inference API, welcome/free-tier API, cloud agents,
   telemetry và hạ tầng phát hành).
3. Gỡ bỏ provider "nous", gói plugin dashboard auth và cloud agents liên quan.
4. Trỏ cơ chế cập nhật và installer về kho phát hành của TrZ-OIE.
5. Thay tài liệu, README và cấu hình mặc định bằng nội dung của TrZ-OIE.
6. Loại bỏ nội dung quảng bá/phát triển nội bộ của upstream (docs site,
   plugin catalog, evals, contributors) khỏi cây sản phẩm.

## Ghi chú pháp lý

Giấy phép MIT áp dụng cho mã nguồn. Giấy phép này **không** cấp quyền sử dụng
thông tin xác thực đã đăng ký, nhãn hiệu hay tài sản thương hiệu của Nous
Research. Bản fork này không sử dụng bất kỳ thông tin xác thực nào như vậy;
mọi tích hợp bên thứ ba (Google, OpenAI, Anthropic, ...) đều do người triển
khai tự đăng ký client và khoá riêng.

TrZ-OIE không liên kết, không được bảo trợ và không được chứng thực bởi
Nous Research.
