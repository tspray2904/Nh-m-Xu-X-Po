# MÔ ĐUN HUẤN LUYỆN VIÊN SÂN 4, QUẢN TRỊ ADMIN & CLOUD DEVOPS

* **Thành viên phụ trách**: **Hưng** (`[Điền Họ và tên đầy đủ - MSSV]`)
* **Vai trò**: QA-QC Lead / Quản trị Admin & Triển khai Cloud Server
* **Tài khoản GitHub**: `<Dien_Username_GitHub_Hung>`
* **Các API & Nghiệp vụ đảm nhận**:
  - `POST /api/coach/complete-session`: Xác nhận hoàn thành buổi dạy Sân 4, ghi nhận giờ công và thù lao huấn luyện viên.
  - `POST /api/coach/cancel-slot`: Quản lý quy chế báo hủy slot thuê bao B2B trước 24 giờ không phạt cọc, tự động giải phóng sân.
  - `POST /api/admin/backup`: Sao lưu toàn vẹn cơ sở dữ liệu kèm mã kiểm tra SHA-256 và ghi Audit Logs.
  - `GET /health`: Healthcheck endpoint cho Cloud Server (Render / Railway / Koyeb / Fly.io).
  - Quản lý cấu hình triển khai Production (`Procfile`, `render.yaml`, `railway.json`, `wsgi.py`, `requirements.txt`).
