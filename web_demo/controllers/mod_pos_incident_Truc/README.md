# MÔ ĐUN BÁN HÀNG POS QUẦY & XỬ LÝ SỰ CỘ SÂN KHẨN CẤP

* **Thành viên phụ trách**: **Huỳnh Cát Thanh Trúc** (MSSV: 2100003456)
* **Vai trò**: Senior Business Analyst (BA)
* **Tài khoản GitHub**: `<Dien_Username_GitHub_HuynhCatThanhTruc>`
* **Các API & Nghiệp vụ đảm nhận**:
  - `POST /api/pos/order`: Lập đơn POS đa món (nước uống, bóng, thuê vợt), kiểm tra tồn kho và tự động trừ kho.
  - `POST /api/incidents/emergency-lock`: Quy trình First Responder khóa sân khẩn cấp trong 30 giây, tự động cấp Voucher đền bù 50%.
  - `POST /api/incidents/resolve`: Quy trình Quản lý nghiệm thu sửa chữa và phê duyệt mở lại sân.
