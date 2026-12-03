# MÔ ĐUN ĐẶT SÂN TRỰC TUYẾN, TIMELINE & CHECK-IN QR

* **Thành viên phụ trách**: **Đồng Ngọc Phúc** (MSSV: 2100004567)
* **Vai trò**: Backend Engineer / Integration Lead
* **Tài khoản GitHub**: `<Dien_Username_GitHub_DongNgocPhuc>`
* **Các API & Nghiệp vụ đảm nhận**:
  - `GET /api/state`: Đồng bộ trạng thái toàn bộ 4 sân, đơn đặt, thành viên VIP, voucher.
  - `GET /api/schedule`: Ma trận lịch trống theo block 30 phút (06:00 - 22:30).
  - `POST /api/bookings/guest`: Đặt sân khách vãng lai (Guest Checkout + VietQR).
  - `POST /api/bookings/member`: Đặt sân thành viên Gold (Giảm 10% + Voucher + Trừ ví).
  - `POST /api/bookings/walkin`: Lễ tân tạo đơn trực tiếp cho khách tại quầy.
  - `POST /api/bookings/checkin`: Quét mã QR Check-in khách vào sân.
