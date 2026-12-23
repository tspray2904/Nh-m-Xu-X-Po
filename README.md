# HỆ THỐNG QUẢN LÝ VÀ KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU

> **Đồ án môn học**: Phân tích & Thiết kế Hệ thống Thông tin  
> **Giảng viên hướng dẫn**: TS. Đặng Hùng Vĩ  
> **Nhóm thực hiện**: Nhóm Xu Xì Po  
> **GitHub Repository**: https://github.com/tspray2904/Nh-m-Xu-X-Po  
> **Cloud Web Link (Render - Live)**: **https://pickleball-50b-nguyen-du.onrender.com**  
> **Cloud Healthcheck**: https://pickleball-50b-nguyen-du.onrender.com/health

---

## 👥 PHÂN CÔNG THÀNH VIÊN & CẤU TRÚC THƯ MỤC CHUẨN MVC TRÊN GITHUB

Dự án được tổ chức theo **kiến trúc MVC (Model - View - Controller)** với Flask Blueprints, phân tách rõ ràng thư mục phụ trách cho **5 thành viên** trong nhóm Xu Xì Po:

| STT | Họ và Tên | Ngày sinh | Lớp | Vai trò | Tầng MVC / Mô đun | Thư mục phụ trách trên GitHub | Đóng góp |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| **1** | **Trương Gia Thịnh** | 29-04-2006 | 24CNTT2 | Nhóm trưởng / Backend & Kiến trúc | Controller: Đặt sân, Timeline & Check-in QR | [`web_demo/controllers/mod_booking_Thinh/`](web_demo/controllers/mod_booking_Thinh/) & [`web_demo/app.py`](web_demo/app.py) | **30%** |
| **2** | **Lê Xuân Quốc Tịnh** | 09-07-2006 | 24CNTT2 | Data Architect / CSDL 3NF | Model & CSDL 3NF (20 bảng) | [`web_demo/models/`](web_demo/models/) & [`database/`](database/) | **20%** |
| **3** | **Võ Thanh Hoàng Gia** | 24-09-2006 | 24CNTT2 | Frontend Lead / UI-UX Designer | View: Giao diện 5 Portals | [`web_demo/views/`](web_demo/views/) | **20%** |
| **4** | **Nguyễn Quốc Tín** | 08-08-2006 | 24CNTT1 | Senior BA / Nghiệp vụ POS & Sự cố | Controller: Bán hàng POS & Khóa sân Sự cố | [`web_demo/controllers/mod_pos_incident_Tin/`](web_demo/controllers/mod_pos_incident_Tin/) | **20%** |
| **5** | **Phạm Quốc Hưng** | 03-03-2006 | 24CNTT1 | QA-QC, Admin & Cloud DevOps | Controller: HLV Sân 4, Admin Audit & Cloud | [`web_demo/controllers/mod_coach_admin_Hung/`](web_demo/controllers/mod_coach_admin_Hung/) & cấu hình Cloud gốc | **10%** |

### Cây thư mục dự án chuẩn MVC:
```text
├── wsgi.py                                # [Phạm Quốc Hưng] Entry point WSGI (Gunicorn) cho Cloud Server
├── Procfile                               # [Phạm Quốc Hưng] Lệnh chạy Production cho Render / Railway / Koyeb
├── render.yaml                            # [Phạm Quốc Hưng] Blueprint tự động deploy lên Render.com
├── railway.json                           # [Phạm Quốc Hưng] Cấu hình deploy lên Railway.app
├── requirements.txt                       # [Phạm Quốc Hưng] Flask, Gunicorn
├── runtime.txt                            # [Phạm Quốc Hưng] Python 3.11.9
├── Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx
├── Quan_Ly_San_Pickleball_Updated.pptx
├── database/                              # [Lê Xuân Quốc Tịnh] schema.sql, seed.sql, pickleball_demo.db
└── web_demo/
    ├── app.py                             # [Trương Gia Thịnh] App Factory MVC (đăng ký View + 3 Module Controllers)
    ├── pickleball_demo.db                 # CSDL SQLite tích hợp sẵn dữ liệu chuẩn 3NF
    ├── models/                            # [TẦNG MODEL - Lê Xuân Quốc Tịnh]
    │   ├── db_connection.py
    │   ├── court_booking_model.py
    │   ├── pos_inventory_model.py
    │   ├── incident_voucher_model.py
    │   └── coach_audit_model.py
    ├── views/                             # [TẦNG VIEW - Võ Thanh Hoàng Gia]
    │   ├── page_view.py
    │   └── templates/index.html
    └── controllers/                       # [TẦNG CONTROLLER - Chia theo Thành viên]
        ├── mod_booking_Thinh/             # [Trương Gia Thịnh] Đặt sân, Timeline & Check-in QR
        ├── mod_pos_incident_Tin/          # [Nguyễn Quốc Tín] POS Quầy & Sự cố Khẩn cấp
        └── mod_coach_admin_Hung/          # [Phạm Quốc Hưng] HLV Sân 4, Admin Backup & Healthcheck
```

---

## ☁️ HƯỚNG DẪN DEPLOY LÊN CLOUD SERVER (RENDER.COM / RAILWAY) KẾT NỐI GITHUB

Dự án sử dụng **SQLite (`web_demo/pickleball_demo.db`)** kèm cơ chế tự động khởi tạo từ `database/schema.sql` và `database/seed.sql`, chạy qua **Gunicorn (`wsgi:app`)** nên tương thích ngay lập tức với **Render**, **Railway**, **Koyeb** hoặc **Fly.io**:

### Cách deploy nhanh nhất lên Render.com (Miễn phí - Tự động kết nối GitHub):
1. Truy cập [https://dashboard.render.com](https://dashboard.render.com) và đăng nhập bằng tài khoản **GitHub** của bạn.
2. Chọn **New +** $\rightarrow$ **Web Service** (hoặc **Blueprint** dùng file `render.yaml` có sẵn).
3. Chọn kết nối tới repository **`tspray2904/Nh-m-Xu-X-Po`**.
4. Các thông số cấu hình:
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 2 --threads 4`
   - **Health Check Path**: `/health`
   - **Plan**: `Free`
5. Bấm **Deploy Web Service**. Sau ~2 phút, Render sẽ cấp đường link online dạng `https://pickleball-50b-nguyen-du.onrender.com` để gửi cho Thầy Vĩ và dán vào Báo cáo cuối kỳ!

> **Lưu ý về CSDL SQLite trên Cloud:**
> - Trên **Render Free**, file `web_demo/pickleball_demo.db` có sẵn đầy đủ dữ liệu mẫu sẽ chạy ngay lập tức; khi server ngủ đông và khởi động lại, DB tự quay về dữ liệu chuẩn ban đầu (thuận tiện khi giảng viên test lại kịch bản nhiều lần).
> - Nếu muốn **lưu dữ liệu vĩnh viễn** qua mọi lần restart, có thể triển khai trên **Railway** (gắn Volume `/data` và đặt biến môi trường `SQLITE_DB_PATH=/data/pickleball_demo.db` — code trong `models/db_connection.py` đã hỗ trợ sẵn biến này).

---

## 🚀 CHẠY THỬ NGHIỆM TRÊN MÁY CÁ NHÂN (LOCAL)

* **Cách 1 (Windows):** Nhấp đúp tệp [`run.bat`](run.bat).
* **Cách 2 (Terminal):**
```bash
pip install -r requirements.txt
cd web_demo
python app.py
```
Truy cập trình duyệt tại: **http://127.0.0.1:5000**

---

## 📌 DANH MỤC HỒ SƠ & SƠ ĐỒ HỆ THỐNG

| STT | Tài Liệu / Sản Phẩm | Tên Tệp / Thư Mục | Nội Dung Trọng Tâm |
| :---: | :--- | :--- | :--- |
| **1** | **Báo cáo đồ án toàn diện** | [`Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx`](Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx) | **150+ trang A4**, chuẩn 7 mục của TS. Đặng Hùng Vĩ, gồm cả phần MVC & Cloud. |
| **2** | **Slide thuyết trình bảo vệ** | [`Quan_Ly_San_Pickleball_Updated.pptx`](Quan_Ly_San_Pickleball_Updated.pptx) | **14 slide**, tích hợp bảng phân rã chức năng, sơ đồ ERD, workflow và kịch bản demo. |
| **3** | **Sơ đồ Workflow chuẩn Thầy Vĩ** | [`diagram_workflow_lecture_style.png`](diagram_workflow_lecture_style.png) | 4 chu trình tuần tự khép kín + ánh xạ truy vấn SQL từng bảng. |
| **4** | **Sơ đồ ERD chuẩn 3NF** | [`erd_diagram.png`](erd_diagram.png) | 20 bảng thực thể, 30+ quan hệ 1–N, N–M và 1–1 toàn vẹn. |

---
*Bản quyền đồ án thuộc về Nhóm Xu Xì Po (Trương Gia Thịnh, Lê Xuân Quốc Tịnh, Võ Thanh Hoàng Gia, Nguyễn Quốc Tín, Phạm Quốc Hưng) - Khoa Toán - Tin, Trường Đại học Sư phạm – Đại học Đà Nẵng (2026).*
