# HỆ THỐNG QUẢN LÝ VÀ KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU

> **Đồ án môn học**: Phân tích & Thiết kế Hệ thống Thông tin  
> **Giảng viên hướng dẫn**: TS. Đặng Hùng Vĩ  
> **Nhóm thực hiện**: Nhóm Xu Xì Po  
> **Thành viên nhóm**:
> 1. Phan Thị Thanh Huyền (Nhóm trưởng / PM & Lead Architect)
> 2. Lý Thị Dung (Data Architect / Database Specialist)
> 3. Huỳnh Cát Thanh Trúc (Senior Business Analyst - BA)
> 4. Đồng Ngọc Phúc (Backend Engineer / Integration Lead)
> 5. Huỳnh Anh Tài (Frontend Lead / UI-UX Designer)
> 6. Nguyễn Đức Hoàng (QA-QC Lead / DevOps Specialist)

---

## 📌 DANH MỤC HỒ SƠ & TÀI LIỆU BÀN GIAO TRỌNG TÂM

| STT | Tài Liệu / Sản Phẩm | Tên Tệp / Thư Mục | Quy Mô & Nội Dung Trọng Tâm |
| :---: | :--- | :--- | :--- |
| **1** | **Báo cáo đồ án toàn diện** | [`Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx`](Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx) | **150+ trang A4, 110 bảng biểu, 34.000+ từ**, chuẩn 100% mẫu 7 mục của TS. Đặng Hùng Vĩ. |
| **2** | **Slide thuyết trình bảo vệ** | [`Quan_Ly_San_Pickleball_Updated.pptx`](Quan_Ly_San_Pickleball_Updated.pptx) | **14 slide chuyên nghiệp**, tích hợp bảng phân rã chức năng, sơ đồ ERD, workflow và kịch bản demo. |
| **3** | **Ứng dụng Web Demo hoàn chỉnh** | Thư mục [`web_demo/`](web_demo/) | Mã nguồn Python/Flask tích hợp đầy đủ **4 Cổng tương tác trực quan (Khách, Ca trực, Quản lý, Admin)**. |
| **4** | **Hệ thống CSDL chuẩn 3NF** | Thư mục [`database/`](database/) | `schema.sql`, `seed.sql`, CSDL SQLite **20 bảng thực thể** chuẩn hóa Dạng chuẩn 3 (3NF). |
| **5** | **Bộ sơ đồ kiến trúc & luồng** | Thư mục gốc (`.png`) | Sơ đồ luồng công việc chuẩn Thầy Vĩ, ERD 3NF, Kiến trúc 3 tầng, Ma trận đối chuẩn 5 website. |

---

## 🏸 CÁC SƠ ĐỒ HỆ THỐNG TRỌNG YẾU (CHUẨN PHƯƠNG PHÁP TS. ĐẶNG HÙNG VĨ)

### 1. Sơ đồ Luồng Công Việc (Workflow) & Ánh Xạ Truy Vấn CSDL
Mô hình chuẩn 4 chu trình khép kín, phân định rõ mô đun tham gia và câu lệnh SQL (`SELECT`, `INSERT`, `UPDATE`) tác động lên từng bảng CSDL:
![Sơ đồ Workflow chuẩn Thầy Vĩ](diagram_workflow_lecture_style.png)

### 2. Sơ đồ Thực Thể Quan Hệ Cơ Sở Dữ Liệu (ERD chuẩn 3NF)
Bao gồm 20 bảng thực thể, hơn 30 cặp quan hệ 1 – N, quan hệ N – M và quan hệ 1 – 1 toàn vẹn:
![Sơ đồ ERD](erd_diagram.png)

### 3. Sơ đồ Kiến Trúc Hệ Thống Tổng Thể
Mô hình phân tầng bảo mật (Presentation Layer, Business Logic Layer, Data Storage Layer):
![Sơ đồ Kiến Trúc](diagram_architecture.png)

### 4. Bảng Ma Trận Đối Chuẩn 5 Website Thể Thao Đẹp Nhất
Khảo sát chuyên sâu CourtReserve, Playtomic, Sân Đôi VN, Reclub, Pickleball Central:
![Ma trận đối chuẩn 5 website](diagram_benchmark_5_websites.png)

---

## 🚀 HƯỚNG DẪN CÀI ĐẶT & CHẠY ỨNG DỤNG WEB DEMO

### Yêu cầu môi trường:
* **Hệ điều hành**: Windows, macOS hoặc Linux.
* **Ngôn ngữ**: Python 3.10 trở lên.
* **Trình duyệt**: Google Chrome, Microsoft Edge, Firefox.

### Các bước khởi chạy nhanh:

#### Cách 1: Chạy trực tiếp bằng tệp batch (Windows)
* Nhấp đúp chuột vào tệp [`run.bat`](run.bat) trong thư mục gốc.

#### Cách 2: Chạy qua Terminal / Command Prompt
```bash
# 1. Cài đặt các thư viện phụ thuộc (nếu chưa có)
pip install -r requirements.txt

# 2. Di chuyển vào thư mục web_demo và khởi động server
cd web_demo
python app.py
```

Sau khi máy chủ khởi động thành công, mở trình duyệt web và truy cập:  
👉 **http://127.0.0.1:5000**

---

## 🎯 KỊCH BẢN KIỂM THỬ & THUYẾT TRÌNH TRÊN 4 CỔNG TƯƠNG TÁC

Thanh chuyển đổi nhanh 4 cổng được gắn cố định ở đầu trang web để phục vụ hội đồng chấm điểm:

### 1. CỔNG KHÁCH HÀNG (PORTAL A) - Đường dẫn: `/`
* **Đặt sân nhanh không cần đăng nhập (Guest Checkout)**: Khách vãng lai nhập Họ tên + Số điện thoại $\rightarrow$ Chọn khung giờ trên timeline $\rightarrow$ Hệ thống tự động sinh mã VietQR động với mã đơn và số tiền.
* **Thành viên VIP (Member Checkout)**: Nhận diện khách Đặng Thành Viên (Hạng Gold) sở hữu số dư ví 1.500.000đ $\rightarrow$ Tự động giảm giá 10% và cho phép áp dụng Voucher đền bù sự cố (-100.000đ) trừ thẳng vào số dư ví.
* **Phát hành vé điện tử QR**: Sinh vé QR bảo mật và tính năng tra cứu đơn hàng theo số điện thoại / mã đơn.

### 2. CỔNG VẬN HÀNH CA & TIẾP TÂN (PORTAL B) - Đường dẫn: `/staff`
* **Live Court Matrix**: Ma trận 4 sân trực quan theo thời gian thực (Trống, Đang chơi, Bảo trì).
* **Quét QR Check-in**: Tiếp đón khách, xác nhận vé điện tử chỉ với 1 click.
* **Khóa Sân Khẩn Cấp (First Responder)**: Khi phát sinh sự cố rách lưới hoặc mưa dột, nhân viên trực ca khóa sân tức thì trong 30 giây $\rightarrow$ Hệ thống tự động sinh biên bản sự cố và cấp Voucher đền bù 50.000đ - 100.000đ cho khách.
* **Máy Bán Hàng POS Quầy**: Chọn nước uống Lavie, nước giải khát Revive, thuê vợt Joola $\rightarrow$ In hóa đơn nhiệt tức thì và tự động trừ tồn kho.
* **Điều phối Huấn luyện viên**: Xem lớp K12 của HLV Phạm, điểm danh học viên từng buổi.

### 3. CỔNG QUẢN LÝ CƠ SỞ (PORTAL D) - Đường dẫn: `/manager`
* **Báo cáo Doanh thu & Tỷ lệ lấp đầy**: Theo dõi doanh thu tiền sân, tiền POS theo ca và tỷ lệ lấp đầy giờ vàng (17h - 21h).
* **Quản lý Hợp đồng HLV Tự do (B2B)**: Khóa cố định Sân 4 cho HLV Hoàng thuê dạy dài hạn thứ 2-4-6; kiểm soát quy chế báo hủy trước 24 giờ.
* **Nghiệm thu sự cố sân**: Quản lý kiểm tra hiện trường sau sửa chữa, phê duyệt mở lại sân (`ACTIVE`) - Nhân viên quầy không có thẩm quyền tự ý mở lại.

### 4. CỔNG QUẢN TRỊ ADMIN (PORTAL SYSTEM) - Đường dẫn: `/admin`
* **Tuân thủ triệt để nhận xét của TS. Đặng Hùng Vĩ**: Admin áp dụng nguyên tắc **Least Privilege** - **Tuyệt đối không có chức năng đặt sân hay bán hàng POS**.
* **Quản trị Tài khoản & Phân quyền RBAC**: Quản lý 6 vai trò và tài khoản nhân viên.
* **Audit Logs Realtime**: Giám sát 100% nhật ký kiểm toán hành vi (ai đăng nhập, ai khóa sân, ai chốt ca, ai hoàn tiền) để chống gian lận nội bộ.

---

## 🛠️ CÁC SCRIPT TỰ ĐỘNG HÓA TÀI LIỆU
Thư mục gốc cung cấp các script Python tự động xuất bản tài liệu phục vụ đồ án:
* `build_mega_report.py`: Script tự động biên dịch và tạo siêu báo cáo Word 150+ trang `Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx`.
* `generate_pptx.py`: Script tạo tệp trình chiếu PowerPoint chuẩn `Quan_Ly_San_Pickleball_Updated.pptx`.
* `generate_workflow_lecture_style.py`: Script vẽ đồ họa sơ đồ luồng công việc 4 chu trình đạt chuẩn Thầy Vĩ.
* `generate_erd_image.py`: Script tạo sơ đồ CSDL quan hệ ERD độ phân giải cao.

---
*Bản quyền đồ án thuộc về Nhóm Xu Xì Po - Khoa Toán - Tin, Trường Đại học Sư phạm – Đại học Đà Nẵng (2026).*
