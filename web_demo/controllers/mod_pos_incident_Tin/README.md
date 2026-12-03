# MÔ ĐUN BÁN HÀNG POS QUẦY & XỬ LÝ SỰ CỘ SÂN KHẨN CẤP

* **Thành viên phụ trách**: **Tín** (`[Điền Họ và tên đầy đủ - MSSV]`)
* **Vai trò**: Business Analyst (BA) & Nghiệp vụ Quầy/Sự cố
* **Tài khoản GitHub**: `<Dien_Username_GitHub_Tin>`
* **Các API & Nghiệp vụ đảm nhận**:
  - `POST /api/pos/order`: Lập đơn POS đa món (nước uống, bóng, thuê vợt), kiểm tra tồn kho và tự động trừ kho.
  - `POST /api/incidents/emergency-lock`: Quy trình First Responder khóa sân khẩn cấp trong 30 giây, tự động cấp Voucher đền bù 50%.
  - `POST /api/incidents/resolve`: Quy trình Quản lý nghiệm thu sửa chữa và phê duyệt mở lại sân.
