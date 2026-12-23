# TẦNG MODEL — QUẢN LÝ DỮ LIỆU & NGHIỆP VỤ CSDL (3NF)

* **Thành viên phụ trách**: **Lê Xuân Quốc Tịnh** (Lớp: 24CNTT2 — Ngày sinh: 09/07/2006 — Tỷ lệ đóng góp: **20%**)
* **Vai trò**: Data Architect / Thiết kế Cơ sở dữ liệu 3NF
* **Phạm vi mã nguồn**:
  - `db_connection.py`: Kết nối CSDL SQLite, tự động khởi tạo schema/seed trên Cloud Server, ghi nhật ký `audit_logs`.
  - `court_booking_model.py`: Tính tiền theo khung giờ (Giờ vàng 17h-21h, Giờ khuya 21h-23h), tra cứu ma trận lịch trống, chống đặt trùng slot.
  - `pos_inventory_model.py`: Tạo đơn POS đa món, kiểm tra tồn kho và tự động trừ kho.
  - `incident_voucher_model.py`: Khóa sân khẩn cấp, phát hành voucher bồi thường tự động, nghiệm thu mở lại sân.
  - `coach_audit_model.py`: Tổng hợp trạng thái toàn hệ thống, quản lý buổi dạy HLV Sân 4 và sao lưu CSDL.
