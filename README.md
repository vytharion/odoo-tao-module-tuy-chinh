# odoo-tao-module-tuy-chinh

Hướng dẫn tạo một custom module Odoo 19 từ scratch:
manifest, model với fields, view XML (form/tree/search), security rules,
menu + action — toàn bộ gói gọn trong ~200 dòng code.

Module mẫu: `dx_service_request` — quản lý phiếu yêu cầu dịch vụ
(service request) với state machine 4 bước (`draft → confirmed → in_progress → done`).

## Cài đặt nhanh

```bash
git clone https://github.com/vytharion/odoo-tao-module-tuy-chinh.git
cp -r odoo-tao-module-tuy-chinh/dx_service_request /path/to/odoo/addons/
# Restart Odoo, vào Apps → Update Apps List → tìm "DX Service Request" → Install
```

## Bài viết gốc

https://odoo.nicedx.com/odoo-tao-module-tuy-chinh/
