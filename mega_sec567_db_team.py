import os
from docx.shared import Inches, Pt, RGBColor
from report_helpers import (
    add_heading_1, add_heading_2, add_heading_3, add_body_p, add_callout,
    format_general_table, add_image_with_caption
)

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"

def build_section_5_6_7(doc):
    print("[...] Dang tao Section 5: Luong cong viec (Workflow) & Ma tran CRUD...")

    # =========================================================================
    # MỤC 5: LUỒNG CÔNG VIỆC (WORKFLOW) VÀ TRUY VẾT DỮ LIỆU (CRUD MATRIX)
    # =========================================================================
    add_heading_1(doc, "5. LUỒNG CÔNG VIỆC (WORKFLOW) VÀ TRUY VẾT DỮ LIỆU (CRUD MATRIX)")

    add_body_p(
        doc,
        "Luồng công việc (Workflow) là xương sống vận hành của hệ thống quản lý sân Pickleball 50B Nguyễn Du, "
        "thể hiện sự luân chuyển thông tin nghiệp vụ và trạng thái dữ liệu xuyên suốt giữa các bộ phận: Ban Giám đốc, "
        "Quản lý cơ sở, Nhân viên Lễ tân, Thu ngân POS, Huấn luyện viên và Khách hàng. "
        "Theo định hướng và yêu cầu chuẩn mực của TS. Đặng Hùng Vĩ, luồng công việc không được tách rời lý thuyết trừu tượng "
        "mà phải phản ánh chính xác sự liên kết hữu cơ giữa các chức năng nghiệp vụ tuần tự, phân định rõ ràng mô đun (phân hệ) "
        "nào trực tiếp tham gia xử lý và truy vấn đến những bảng cơ sở dữ liệu (CSDL) cụ thể nào."
    )

    add_callout(
        doc,
        "1. Tính liên tục khép kín (End-to-End Lifecycle): Thể hiện trọn vẹn từ sự kiện kích hoạt đầu vào (Khách tìm sân / Mở ca trực) đến kết quả đầu ra cuối cùng (Quyết toán tài chính, đóng ca và sao lưu CSDL).\n"
        "2. Định danh Mô đun trực thuộc: Mỗi nút chức năng trên sơ đồ đều gắn mã phân hệ chuẩn hóa [MOD-01] đến [MOD-08].\n"
        "3. Ánh xạ CSDL chính xác: Chỉ rõ câu lệnh SQL (SELECT / INSERT / UPDATE / DELETE) tác động trực tiếp lên bảng dữ liệu nào.\n"
        "4. Phân tầng hỗ trợ & vận hành: Tách biệt rõ ràng giữa tầng hỗ trợ nền tảng (Cấu hình, Nhân sự, Bảng giá) và tầng vận hành trực tiếp.",
        title="YÊU CẦU CHUẨN MỰC THIẾT KẾ WORKFLOW CỦA TS. ĐẶNG HÙNG VĨ",
        hex_bg="EFF6FF", hex_border="3B82F6"
    )

    # -------------------------------------------------------------------------
    # SƠ ĐỒ LUỒNG CÔNG VIỆC THEO PHONG CÁCH GIẢNG BÀI CỦA THẦY VĨ
    # -------------------------------------------------------------------------
    add_heading_2(doc, "5.1. Sơ đồ Luồng Công Việc Tổng Thể Kết Nối Chức Năng & Ánh Xạ Truy Vấn CSDL")

    add_body_p(
        doc,
        "Sơ đồ dưới đây được xây dựng mô phỏng chính xác cấu trúc luồng công việc chuẩn giảng dạy của TS. Đặng Hùng Vĩ, "
        "bao gồm 4 hàng tuần tự kết nối chặt chẽ giữa 18 nút chức năng trọng yếu, 8 phân hệ tham gia và các bảng CSDL tương ứng:"
    )

    workflow_img_path = os.path.join(OUTPUT_DIR, "diagram_workflow_lecture_style.png")
    if os.path.exists(workflow_img_path):
        add_image_with_caption(
            doc, workflow_img_path,
            "Hình 5.1: Sơ đồ luồng công việc tổng thể kết nối các chức năng và ánh xạ truy vấn CSDL (Chuẩn phương pháp luận TS. Đặng Hùng Vĩ)"
        )

    add_body_p(
        doc,
        "Cấu trúc vận hành 4 chu trình trên sơ đồ Hình 5.1 được giải trình chi tiết như sau:\n\n"
        "1. Hàng 1 - Chu trình Cấu hình, Quản trị Nguồn lực & Tiền trạm (Supporting & Platform Stream): "
        "Tương tự các khối 'Quản lý Cán bộ', 'Quản lý Phòng học' trong bài giảng của Thầy Vĩ, đây là điều kiện tiên quyết trước khi mở cửa vận hành. "
        "Admin thực hiện [MOD-05: Cấp quyền & Quản trị TK] truy vấn bảng users, roles. Quản lý cơ sở thực hiện [MOD-04: Cấu hình Sân & Bảng giá] "
        "cập nhật bảng courts, price_rules (thiết lập khung giờ vàng 17h-21h giá 250.000đ/h). Huấn luyện viên thực hiện [MOD-03: Khóa lịch dạy Sân 4] "
        "truy vấn bảng coach_schedules, contracts để giữ trước các slot đào tạo học viên K12. Lễ tân thực hiện [MOD-02: Mở ca trực & Khai báo tiền quỹ] "
        "ghi nhận vào bảng shifts. Cuối cùng, Quản lý kho thực hiện [MOD-04: Nhập kho dụng cụ & F&B] cập nhật bảng products.\n\n"
        "2. Hàng 2 - Chu trình Tiếp nhận Khách hàng & Đặt sân Trực tuyến (Customer Booking Stream): "
        "Bắt đầu bằng nút Oval [BẮT ĐẦU: Tra cứu & Chọn sân] (tương đương sự kiện 'Tuyển sinh' của Thầy Vĩ), Khách hàng (MOD-01) tra cứu bảng courts, "
        "price_rules. Tiếp đến chức năng [6. Khóa giữ chỗ tạm 5 phút] ghi nhận bảng bookings với trạng thái 'HOLDING' để chống đặt trùng phòng/sân. "
        "Khách thực hiện [7. Thanh toán VietQR / Trừ ví] cập nhật bảng bookings ('CONFIRMED') và memberships. Hệ thống tự động [8. Phát hành vé QR & Zalo ZNS] "
        "sinh mã định danh bảo mật lưu vào audit_logs. Khi đến sân, khách quét mã tại [9. Quét QR Check-in vào sân] của Lễ tân (MOD-02) cập nhật courts và bookings.\n\n"
        "3. Hàng 3 - Chu trình Vận hành Sân, Bán hàng POS, Xử lý Sự cố & Hoàn trả (Court Operations & Incident Stream): "
        "Diễn ra trực tiếp tại sân. Khách hàng sử dụng dịch vụ [10. Bán hàng POS theo giỏ đơn] qua Thu ngân (MOD-02), cập nhật pos_orders và tồn kho products. "
        "Nếu phát sinh sự cố thời tiết mưa tạt hoặc rách lưới, Lễ tân đóng vai trò First Responder thực hiện [11. Khóa sân khẩn cấp] trong 30 giây, "
        "ghi nhận facility_incidents và cập nhật courts sang 'MAINTENANCE'. Quản lý cơ sở thực hiện [12. Đổi sân hoặc Cấp Voucher đền bù] cập nhật bookings và vouchers. "
        "Sau khi khắc phục, Quản lý tiến hành [13. Nghiệm thu & Mở lại sân] trả lại trạng thái 'ACTIVE'. Khi hết giờ chơi, Lễ tân thực hiện [14. Trả sân & Hoàn tất trận] "
        "kiểm tra tài sản và cập nhật bookings sang 'COMPLETED'.\n\n"
        "4. Hàng 4 - Chu trình Đóng ca trực, Đối soát Quỹ, Báo cáo & Khép chu trình (Closing Shift & Financial Audit Stream): "
        "Tương tự đích đến 'Tốt nghiệp' trong bài giảng của Thầy Vĩ. Lễ tân thực hiện [15. Đóng ca & Kết quỹ tiền mặt] kiểm đếm thực tế ghi vào shifts. "
        "Quản lý cơ sở thực hiện [16. Đối soát quỹ & Chấm công HLV] duyệt chênh lệch tiền mặt và xác nhận giờ dạy. Quản lý thực hiện [17. Báo cáo doanh thu & Tỷ lệ lấp đầy] "
        "tổng hợp từ bookings, pos_orders, shifts. Admin thực hiện [18. Kiểm toán giám sát Realtime] truy vấn audit_logs để phát hiện gian lận. "
        "Chu trình kết thúc bằng nút Oval [KẾT THÚC: Sao lưu CSDL & Khép chu trình vận hành] tự động mã hóa sao lưu an toàn."
    )

    # -------------------------------------------------------------------------
    # 5.2 MA TRẬN CRUD THEO 8 PHÂN HỆ
    # -------------------------------------------------------------------------
    add_heading_2(doc, "5.2. Ma Trận Truy Vết Dữ Liệu (CRUD Matrices) Phân Theo 8 Phân Hệ")

    add_body_p(
        doc,
        "Ma trận CRUD (Create - Read - Update - Delete) định rõ thẩm quyền và tác động của từng chức năng "
        "lên các thực thể cơ sở dữ liệu. Nhằm đảm bảo tính minh bạch và bảo mật theo nguyên tắc Phân quyền đặc quyền tối thiểu "
        "(Least Privilege), ma trận CRUD được chia tách chi tiết theo 8 phân hệ người dùng:"
    )

    # 5.2.1 Admin CRUD
    add_heading_3(doc, "5.2.1. Ma trận CRUD Phân hệ Quản trị Hệ thống (Admin)")
    headers_crud = ["Mã CN", "Tên Chức Năng Nghiệp Vụ", "Bảng CSDL Tác Động", "Quyền CRUD", "Ghi Chú Nghiệp Vụ & Ràng Buộc"]
    data_crud_admin = [
        ["MOD-01-01", "Quản lý Tài khoản & Phân vai trò", "users, roles, user_roles", "C, R, U, D", "Toàn quyền tạo tài khoản nhân viên, gán vai trò RBAC."],
        ["MOD-01-02", "Cấu hình Tham số Hệ thống", "system_settings", "C, R, U", "Cấu hình thời gian giữ chỗ 5p, chính sách hủy sân, API Keys."],
        ["MOD-01-03", "Giám sát Nhật ký Kiểm toán", "audit_logs", "R", "Chỉ đọc (Read-only); nghiêm cấm can thiệp hoặc sửa đổi log."],
        ["MOD-01-04", "Sao lưu & Khôi phục CSDL", "Database Files, Backup_History", "C, R, U", "Sao lưu tự động nén định kỳ lúc 02:00 sáng hàng ngày."]
    ]
    format_general_table(doc, headers_crud, data_crud_admin, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.2 Director CRUD
    add_heading_3(doc, "5.2.2. Ma trận CRUD Phân hệ Ban Giám Đốc & Chủ Sân (Director)")
    data_crud_director = [
        ["MOD-02-01", "Xem Báo cáo Doanh thu & Lợi nhuận", "bookings, pos_orders, shifts", "R", "Truy vấn đa chiều theo ngày, tháng, quý và từng sân."],
        ["MOD-02-02", "Phê duyệt Chính sách Giá & Hợp đồng", "price_rules, coach_contracts", "R, U", "Phê duyệt bảng giá giờ vàng và hợp đồng nhượng quyền HLV B2B."],
        ["MOD-02-03", "Giám sát Tỷ lệ Lấp đầy & Chỉ số KPI", "courts, bookings, booking_slots", "R", "Xem dashboard thời gian thực tỷ lệ lấp đầy sân (Peak vs Off-peak)."],
        ["MOD-02-04", "Đánh giá Hiệu quả Đào tạo HLV", "classes, class_enrollments", "R", "Xem doanh thu khóa học và đánh giá của học viên đối với HLV."]
    ]
    format_general_table(doc, headers_crud, data_crud_director, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.3 Facility Manager CRUD
    add_heading_3(doc, "5.2.3. Ma trận CRUD Phân hệ Quản Lý Cơ Sở (Facility Manager)")
    data_crud_manager = [
        ["MOD-03-01", "Cấu hình Sân & Bảng giá Cơ sở", "courts, price_rules", "C, R, U", "Quản lý 4 sân, gán nhãn Sân 4 đào tạo, cấu hình phụ thu cuối tuần."],
        ["MOD-03-02", "Phê duyệt & Nghiệm thu Sự cố Sân", "facility_incidents, courts", "R, U", "Nghiệm thu sửa chữa và phê duyệt mở lại sân hoạt động."],
        ["MOD-03-03", "Cấp Voucher Đền bù Khách hàng", "vouchers, bookings", "C, R, U", "Tạo voucher bồi thường 1-click cho khách bị ảnh hưởng sự cố."],
        ["MOD-03-04", "Quản lý Kho Hàng & Nhập Dụng cụ", "products, inventory_transactions", "C, R, U", "Nhập bóng Franklin, vợt Joola, nước suối Lavie, kiểm kê tồn."],
        ["MOD-03-05", "Duyệt Đóng Ca & Chênh lệch Quỹ", "staff_shifts", "R, U", "Xác nhận số tiền bàn giao và giải trình thừa/thiếu tiền mặt của Lễ tân."]
    ]
    format_general_table(doc, headers_crud, data_crud_manager, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.4 Coach CRUD
    add_heading_3(doc, "5.2.4. Ma trận CRUD Phân hệ Huấn Luyện Viên (Coach)")
    data_crud_coach = [
        ["MOD-04-01", "Đăng ký Khóa Sân 4 Dạy học", "coach_schedules, booking_slots", "C, R, U, D", "HLV chủ động khóa lịch đào tạo; chặn khách vãng lai đặt đè."],
        ["MOD-04-02", "Điểm danh Học viên Khóa học", "class_attendances", "C, R, U", "Điểm danh từng buổi học viên tham gia lớp cơ bản/nâng cao."],
        ["MOD-04-03", "Đánh giá Kỹ năng & Ghi chú Chuyên môn", "class_attendances", "R, U", "Nhận xét kỹ thuật đánh, chấm điểm tiến bộ cho học viên."],
        ["MOD-04-04", "Xem Bảng Kê Thu Nhập & Hoa Hồng", "coach_payouts, coach_contracts", "R", "Xem tổng giờ dạy thực tế và tiền công đào tạo dự kiến nhận."]
    ]
    format_general_table(doc, headers_crud, data_crud_coach, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.5 Front Desk CRUD
    add_heading_3(doc, "5.2.5. Ma trận CRUD Phân hệ Nhân Viên Tiếp Tân (Front Desk)")
    data_crud_frontdesk = [
        ["MOD-05-01", "Đặt Sân Trực tiếp tại Quầy cho Khách", "bookings, booking_slots, users", "C, R, U", "Hỗ trợ khách vãng lai đặt sân, ghi nhận thông tin SĐT."],
        ["MOD-05-02", "Quét QR Check-in Nhận Sân", "bookings, courts", "R, U", "Quét vé điện tử QR, chuyển trạng thái đơn sang 'CHECKED_IN'."],
        ["MOD-05-03", "Khóa Sân Khẩn Cấp (Sự cố Thời tiết)", "facility_incidents, courts", "C, R, U", "First responder: Khóa sân trong 30 giây khi mưa dột/rách lưới."],
        ["MOD-05-04", "Điều phối Chuyển Sân Tương Đương", "bookings, booking_slots", "R, U", "Chuyển đơn khách sang sân trống khi có phát sinh sự cố."],
        ["MOD-05-05", "Nghiệm Thu Trả Sân Hết Giờ", "bookings, courts", "R, U", "Kiểm tra hiện trạng lưới và bóng, chuyển sân về 'ACTIVE' sẵn sàng."]
    ]
    format_general_table(doc, headers_crud, data_crud_frontdesk, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.6 Cashier CRUD
    add_heading_3(doc, "5.2.6. Ma trận CRUD Phân hệ Thu Ngân Quầy POS (Cashier)")
    data_crud_cashier = [
        ["MOD-06-01", "Mở Ca & Khai báo Tiền Quỹ Đầu Ca", "staff_shifts", "C, R, U", "Nhập số tiền mặt đầu ca trực để làm quỹ thối tiền."],
        ["MOD-06-02", "Bán Hàng POS Đa Món (F&B / Thuê vợt)", "pos_orders, pos_order_items, products", "C, R, U", "Tạo giỏ hàng, áp mã giảm giá, trừ tồn kho tự động."],
        ["MOD-06-03", "Thu Tiền Mặt & Quét QR Thanh toán", "payment_transactions, bookings, pos_orders", "C, R, U", "Ghi nhận thanh toán tiền mặt hoặc kiểm tra kết quả VietQR."],
        ["MOD-06-04", "Đóng Ca & Bàn Giao Quỹ Tiền Mặt", "staff_shifts", "R, U", "Kiểm đếm tiền két thực tế, ghi nhận chênh lệch thừa/thiếu bàn giao."]
    ]
    format_general_table(doc, headers_crud, data_crud_cashier, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.7 Customer CRUD
    add_heading_3(doc, "5.2.7. Ma trận CRUD Phân hệ Khách Hàng (Customer Portal)")
    data_crud_customer = [
        ["MOD-07-01", "Đăng ký / Đăng nhập / Cập nhật Hồ sơ", "users, memberships", "C, R, U", "Đăng ký SĐT qua OTP, cập nhật thông tin cá nhân."],
        ["MOD-07-02", "Tra Cứu Lịch Trống & Đặt Sân Online", "courts, price_rules, bookings, booking_slots", "C, R, U", "Xem timeline trực quan, giữ chỗ 5 phút, xác nhận đặt."],
        ["MOD-07-03", "Thanh Toán VietQR & Trừ Tiền Ví VIP", "payment_transactions, memberships", "C, R, U", "Thanh toán chuyển khoản tự động hoặc trừ số dư ví."],
        ["MOD-07-04", "Hủy Lịch Đặt Sân & Hoàn Tiền Ví", "bookings, memberships, audit_logs", "R, U", "Hủy trước 24h hoàn 100% ví; hủy trước 12h hoàn 50%."],
        ["MOD-07-05", "Đánh Giá Trải Nghiệm & Báo Cáo Sự Cố", "customer_reviews, facility_incidents", "C, R", "Gửi phản hồi 1-5 sao và phản ánh tình trạng sân bãi."]
    ]
    format_general_table(doc, headers_crud, data_crud_customer, [1.0, 2.5, 1.8, 1.0, 2.5])

    # 5.2.8 Accountant CRUD
    add_heading_3(doc, "5.2.8. Ma trận CRUD Phân hệ Kế Toán & Tài Chính (Accountant)")
    data_crud_accountant = [
        ["MOD-08-01", "Đối Soát Giao Dịch VietQR Webhook", "payment_transactions, bank_statements", "R, U", "Đối soát 3 chiều khớp lệnh giữa ngân hàng và hệ thống."],
        ["MOD-08-02", "Quyết Toán Thu Nhập Huấn Luyện Viên", "coach_payouts, coach_contracts", "C, R, U", "Chốt số giờ dạy thực tế, trích xuất bảng tính lương hoa hồng."],
        ["MOD-08-03", "Xuất Hóa Đơn Điện Tử VAT", "electronic_invoices, bookings, pos_orders", "C, R", "Xuất hóa đơn VAT tích hợp phần mềm hóa đơn điện tử."]
    ]
    format_general_table(doc, headers_crud, data_crud_accountant, [1.0, 2.5, 1.8, 1.0, 2.5])

    # -------------------------------------------------------------------------
    # 5.3 BẢNG ĐẶC TẢ CHI TIẾT 16 LUỒNG DỮ LIỆU
    # -------------------------------------------------------------------------
    add_heading_2(doc, "5.3. Bảng Đặc Tả Chi Tiết 16 Luồng Dữ Liệu Trọng Yếu (Data Flow Specs)")

    add_body_p(
        doc,
        "Nhằm cụ thể hóa cấu trúc trao đổi dữ liệu giữa các phân hệ và thành phần kiến trúc, "
        "bảng dưới đây đặc tả chi tiết 16 luồng dữ liệu (Data Flow) cốt lõi của hệ thống 50B Nguyễn Du:"
    )

    headers_df = ["Mã Luồng", "Tên Luồng Dữ Liệu", "Điểm Nguồn (Source)", "Điểm Đích (Destination)", "Thực Thể Dữ Liệu Truyền Tải", "Cơ Chế Bảo Mật & Giao Thức"]
    data_df = [
        ["DF-01", "Tra cứu lịch trống sân", "Web Portal Khách", "API Gateway / Court DB", "Chi nhánh, Ngày, Khung giờ, Giá", "HTTPS / TLS 1.3, Rate-limit 60 req/min"],
        ["DF-02", "Giữ chỗ tạm thời (Holding)", "Web Portal Khách", "Booking Service / Redis", "UserID, CourtID, SlotList, HoldUntil", "JWT Token, Distributed Lock Redis 5p"],
        ["DF-03", "Yêu cầu khởi tạo VietQR", "Booking Service", "Cassiopia / PayOS API", "Mã Đơn, Số tiền, Nội dung CK", "HMAC-SHA256 Signature, Dynamic QR"],
        ["DF-04", "Webhook Báo có Ngân hàng", "VietQR Banking API", "Payment Webhook Handler", "TranID, Amount, Code, BankRef", "IP Whitelist, Webhook Secret Signature"],
        ["DF-05", "Xác nhận & Cấp vé QR", "Booking Service", "Khách hàng (Web/Zalo)", "BookingID, QR_Code, Time, Court", "Zalo ZNS Official API, AES-256 Token"],
        ["DF-06", "Quét QR Check-in Quầy", "Máy quét QR Tiếp tân", "FrontDesk Service / DB", "QR_Data, StaffID, CheckinTime", "WebSocket Realtime, One-time QR check"],
        ["DF-07", "Order Bán hàng POS", "Màn hình POS Quầy", "POS Service / DB", "CartItems, Quantity, Voucher, Cash", "HTTPS, Local Cache, Instant Print Protocol"],
        ["DF-08", "Cảnh báo Khóa sân Sự cố", "Giao diện Quầy Lễ tân", "Realtime WebSocket Hub", "CourtID, Reason, ImgURL, LockBy", "WSS (Secure WebSocket), Broadcast Portal A/B/D"],
        ["DF-09", "Cấp Voucher Đền bù", "Quản lý cơ sở Portal", "Voucher Engine / Customer", "VoucherCode, Value=50k, ExpireDate", "HTTPS, JWT Role Manager, Auto SMS Alert"],
        ["DF-10", "Khóa Lịch Dạy Sân 4 HLV", "Portal Huấn luyện viên", "Coach Schedule / Courts", "CoachID, CourtID=4, Slots, ClassID", "HTTPS, Phân quyền Coach Role, Chặn trùng slot"],
        ["DF-11", "Điểm danh Lớp học HLV", "App HLV Mobile", "Class Service / DB", "ClassID, StudentID, Status, Rating", "HTTPS, Offline Sync SQLite, JWT Token"],
        ["DF-12", "Mở ca / Đóng ca Quầy POS", "Giao diện Thu ngân", "Shift Management DB", "StaffID, CashOpen, CashEnd, Diff", "HTTPS, Bắt buộc xác nhận 2 người (Lễ tân + QL)"],
        ["DF-13", "Báo cáo Doanh thu Đa chiều", "Dashboard Giám đốc/QL", "Analytics DB / OLAP", "DateRange, RevenueType, CourtUtil", "HTTPS, Aggregated Views, Tải trước Redis"],
        ["DF-14", "Audit Logs Ghi vết Nhân viên", "Mọi dịch vụ Backend", "Audit Logging Service", "ActorID, IP, Action, Entity, Time", "Asynchronous RabbitMQ, Append-only DB"],
        ["DF-15", "Hủy sân & Hoàn ví tự động", "Web Portal Khách", "Membership Wallet Service", "BookingID, CancelReason, RefundAmount", "ACID Transaction, Rule Check >=24h/12h"],
        ["DF-16", "Đồng bộ Sao lưu CSDL", "Database Engine", "Cloud Object Storage", "Encrypted SQL Dump, Checksum SHA256", "AES-256 Encryption, Cronjob 02:00 AM"]
    ]
    format_general_table(doc, headers_df, data_df, [0.8, 1.8, 1.3, 1.3, 2.0, 1.6])

    print("[OK] Hoan thanh Section 5: Luong cong viec (Workflow) & Ma tran CRUD.")


    # =========================================================================
    # MỤC 6: XÂY DỰNG HỆ THỐNG CƠ SỞ DỮ LIỆU (DATABASE SYSTEM)
    # =========================================================================
    print("[...] Dang tao Section 6: Xay dung He thong Co so Du lieu (CSDL 3NF & ERD)...")
    add_heading_1(doc, "6. XÂY DỰNG HỆ THỐNG CƠ SỞ DỮ LIỆU (DATABASE SYSTEM)")

    add_body_p(
        doc,
        "Cơ sở dữ liệu của hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du được thiết kế và chuẩn hóa "
        "nghiêm ngặt đạt chuẩn Dạng chuẩn 3 (Third Normal Form - 3NF). Thiết kế này triệt tiêu hoàn toàn các hiện tượng "
        "dư thừa dữ liệu (Data Redundancy), loại bỏ các dị thường khi Thêm/Sửa/Xóa (Insert/Update/Delete Anomalies), "
        "đồng thời đảm bảo tính toàn vẹn tham chiếu (Referential Integrity) tuyệt đối giữa các thực thể nghiệp vụ."
    )

    # 6.1 DANH MỤC CÁC BẢNG CSDL PHÂN THEO 8 PHÂN HỆ
    add_heading_2(doc, "6.1. Danh Mục Các Bảng CSDL Phân Loại Theo Phân Hệ")

    headers_tbl_list = ["STT", "Tên Bảng Vật Lý", "Tên Logic Nghiệp Vụ", "Phân Hệ Trực Thuộc", "Số Cột", "Mục Đích Lưu Trữ"]
    data_tbl_list = [
        ["1", "roles", "Bảng Vai trò Người dùng", "Phân hệ Quản trị Admin", "4", "Định nghĩa các vai trò RBAC (Admin, Manager, Staff, Coach, Customer)."],
        ["2", "users", "Bảng Tài khoản & Người dùng", "Phân hệ Người dùng & Nhân sự", "10", "Lưu thông tin đăng nhập, họ tên, SĐT, email, mã vai trò, trạng thái."],
        ["3", "memberships", "Bảng Hội viên & Ví thành viên", "Phân hệ Khách hàng", "8", "Quản lý hạng hội viên (Silver/Gold/Diamond), số dư ví, điểm thưởng."],
        ["4", "branches", "Bảng Chi nhánh Cơ sở", "Phân hệ Quản lý Cơ sở", "7", "Lưu thông tin địa chỉ 50B Nguyễn Du, hotline, tọa độ, giờ mở cửa."],
        ["5", "courts", "Bảng Sân thi đấu Pickleball", "Phân hệ Quản lý Cơ sở", "7", "Thông tin 4 sân, loại mặt sân, trạng thái (Active, Maintenance, Occupied)."],
        ["6", "price_rules", "Bảng Quy tắc Định giá Khung giờ", "Phân hệ Quản lý Cơ sở", "8", "Bảng giá giờ thường (150k), giờ vàng 17-21h (250k), phụ thu cuối tuần."],
        ["7", "bookings", "Bảng Đơn Đặt Sân", "Phân hệ Đặt Sân & Tiếp Tân", "12", "Thông tin đơn đặt: Mã đơn, khách hàng, tổng tiền, trạng thái, mã QR vé."],
        ["8", "booking_slots", "Bảng Chi tiết Khung giờ Đặt", "Phân hệ Đặt Sân", "7", "Chi tiết từng block giờ 30 phút theo sân, ngăn chặn đặt trùng lặp."],
        ["9", "products", "Bảng Dụng cụ & Hàng hóa F&B", "Phân hệ POS & Kho", "9", "Thông tin nước uống Lavie, bóng Franklin, vợt Joola, tồn kho, giá bán."],
        ["10", "staff_shifts", "Bảng Ca Trực & Bàn Giao Quỹ", "Phân hệ Thu Ngân Quầy", "9", "Quản lý ca trực, tiền mặt đầu ca, tiền thu trong ca, tiền kết quỹ."],
        ["11", "pos_orders", "Bảng Đơn Bán Hàng POS", "Phân hệ Thu Ngân Quầy", "9", "Hóa đơn bán lẻ F&B và thuê vợt tại quầy tiếp tân."],
        ["12", "pos_order_items", "Bảng Chi tiết Đơn POS", "Phân hệ Thu Ngân Quầy", "6", "Chi tiết từng món hàng, số lượng, đơn giá, thành tiền trên đơn POS."],
        ["13", "classes", "Bảng Khóa Đào tạo HLV", "Phân hệ Huấn Luyện Viên", "9", "Thông tin khóa học cơ bản/nâng cao, HLV phụ trách, học phí, lịch học."],
        ["14", "class_enrollments", "Bảng Đăng ký Học viên", "Phân hệ Huấn Luyện Viên", "6", "Danh sách học viên đăng ký tham gia lớp học, trạng thái nộp học phí."],
        ["15", "class_attendances", "Bảng Điểm danh & Kỹ năng", "Phân hệ Huấn Luyện Viên", "7", "Điểm danh từng buổi, nhận xét kỹ năng, đánh giá mức độ tiến bộ."],
        ["16", "freelance_coach_contracts", "Bảng Hợp đồng HLV Tự do", "Phân hệ Huấn Luyện Viên", "8", "Quản lý hợp đồng HLV B2B thuê bao sân Sân 4 dạy dài hạn."],
        ["17", "facility_incidents", "Bảng Sự Cố Cơ Sở Vật Chất", "Phân hệ Tiếp Tân & Quản Lý", "9", "Biên bản sự cố rách lưới, mưa dột, phương án xử lý, người giải quyết."],
        ["18", "vouchers", "Bảng Mã Giảm Giá & Đền Bù", "Phân hệ Khách hàng & Quản lý", "8", "Mã voucher khuyến mãi hoặc voucher đền bù sự cố cho khách hàng."],
        ["19", "payment_transactions", "Bảng Lịch sử Thanh toán", "Phân hệ Kế toán & Tài chính", "10", "Chi tiết giao dịch VietQR, tiền mặt, ví thành viên, mã tham chiếu ngân hàng."],
        ["20", "audit_logs", "Bảng Nhật ký Kiểm toán", "Phân hệ Quản trị Admin", "8", "Ghi vết 100% thao tác hệ thống: Ai làm, lúc nào, địa chỉ IP, bảng bị tác động."]
    ]
    format_general_table(doc, headers_tbl_list, data_tbl_list, [0.6, 1.8, 2.0, 1.8, 0.7, 2.2])

    # -------------------------------------------------------------------------
    # 6.2 DATA DICTIONARY 20 BẢNG CHUẨN 3NF
    # -------------------------------------------------------------------------
    add_heading_2(doc, "6.2. Từ Điển Dữ Liệu Chi Tiết (Data Dictionary) Chuẩn Hóa 3NF Toàn Diện")

    add_body_p(
        doc,
        "Dưới đây là cấu trúc bảng chi tiết của toàn bộ 20 bảng cơ sở dữ liệu trong hệ thống, "
        "đáp ứng đầy đủ các ràng buộc toàn vẹn khóa chính (Primary Key - PK), khóa ngoại (Foreign Key - FK), "
        "ràng buộc duy nhất (Unique - UQ) và kiểm tra giá trị hợp lệ (CHECK Constraints):"
    )

    headers_dict = ["STT", "Tên Thuộc Tính", "Kiểu Dữ Liệu", "Null?", "Mặc Định", "Ràng Buộc & Diễn Giải Nghiệp Vụ"]

    # Hàm tạo nhanh bảng Data Dictionary
    def add_table_dictionary(tbl_name, tbl_desc, rows_data):
        add_heading_3(doc, f"6.2.{tbl_name}: {tbl_desc}")
        format_general_table(doc, headers_dict, rows_data, [0.6, 1.8, 1.4, 0.7, 1.0, 3.3], align_center_cols=[0, 3])

    # 1. roles
    add_table_dictionary("1. roles", "Bảng Vai Trò Phân Quyền (RBAC Roles)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh vai trò duy nhất."],
        ["2", "role_name", "VARCHAR(50)", "NO", "None", "UQ. Tên mã vai trò (ADMIN, MANAGER, STAFF, COACH, CUSTOMER)."],
        ["3", "description", "VARCHAR(255)", "YES", "NULL", "Diễn giải thẩm quyền và phạm vi chức năng của vai trò."],
        ["4", "created_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm khởi tạo vai trò trong hệ thống."]
    ])

    # 2. users
    add_table_dictionary("2. users", "Bảng Tài Khoản Người Dùng & Nhân Sự (Users)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh người dùng duy nhất."],
        ["2", "username", "VARCHAR(50)", "NO", "None", "UQ. Tên đăng nhập hệ thống (hoặc số điện thoại)."],
        ["3", "password_hash", "VARCHAR(255)", "NO", "None", "Mật khẩu mã hóa chuẩn bcrypt / PBKDF2 bảo mật cao."],
        ["4", "full_name", "VARCHAR(100)", "NO", "None", "Họ và tên đầy đủ của nhân sự hoặc khách hàng."],
        ["5", "phone", "VARCHAR(20)", "NO", "None", "UQ. Số điện thoại liên lạc, dùng nhận mã OTP và Zalo ZNS."],
        ["6", "email", "VARCHAR(100)", "YES", "NULL", "Địa chỉ email nhận hóa đơn điện tử và thông báo."],
        ["7", "role_id", "INTEGER", "NO", "None", "FK references roles(id). Vai trò quyền hạn của tài khoản."],
        ["8", "is_active", "BOOLEAN", "NO", "1", "CHECK (is_active IN (0,1)). Trạng thái hoạt động của tài khoản."],
        ["9", "created_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm khởi tạo tài khoản."],
        ["10", "updated_at", "DATETIME", "YES", "CURRENT_TIMESTAMP", "Thời điểm cập nhật hồ sơ gần nhất."]
    ])

    # 3. memberships
    add_table_dictionary("3. memberships", "Bảng Hội Viên & Ví Thành Viên (Memberships)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh hồ sơ hội viên."],
        ["2", "user_id", "INTEGER", "NO", "None", "FK references users(id), UQ. Mỗi tài khoản có 1 ví duy nhất."],
        ["3", "tier", "VARCHAR(20)", "NO", "'SILVER'", "CHECK (tier IN ('STANDARD','SILVER','GOLD','DIAMOND'))."],
        ["4", "wallet_balance", "DECIMAL(12,2)", "NO", "0.00", "CHECK (wallet_balance >= 0). Số dư ví trả trước."],
        ["5", "loyalty_points", "INTEGER", "NO", "0", "CHECK (loyalty_points >= 0). Điểm tích lũy đổi voucher."],
        ["6", "skill_vpr_rank", "DECIMAL(3,1)", "YES", "2.0", "Hệ số trình độ kỹ năng DUPR/VPR (từ 2.0 đến 6.0)."],
        ["7", "total_spent", "DECIMAL(14,2)", "NO", "0.00", "Tổng số tiền khách đã chi tiêu lũy kế tại cơ sở."],
        ["8", "updated_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm biến động số dư hoặc điểm thưởng."]
    ])

    # 4. branches
    add_table_dictionary("4. branches", "Bảng Chi Nhánh Cơ Sở (Branches)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã chi nhánh duy nhất."],
        ["2", "branch_name", "VARCHAR(100)", "NO", "None", "Tên cơ sở kinh doanh (Cơ sở 50B Nguyễn Du)."],
        ["3", "address", "VARCHAR(255)", "NO", "None", "Địa chỉ cụ thể: 50B Nguyễn Du, Phường Bến Nghé, Quận 1, TP.HCM."],
        ["4", "hotline", "VARCHAR(20)", "NO", "None", "Số điện thoại hotline lễ tân trực sân."],
        ["5", "open_time", "TIME", "NO", "'06:00:00'", "Giờ mở cửa phục vụ hàng ngày."],
        ["6", "close_time", "TIME", "NO", "'23:00:00'", "Giờ đóng cửa ngừng nhận khách."],
        ["7", "total_courts", "INTEGER", "NO", "4", "Tổng số sân pickleball hiện hữu tại cơ sở."]
    ])

    # 5. courts
    add_table_dictionary("5. courts", "Bảng Sân Thi Đấu Pickleball (Courts)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh sân."],
        ["2", "branch_id", "INTEGER", "NO", "None", "FK references branches(id). Thuộc cơ sở 50B Nguyễn Du."],
        ["3", "court_name", "VARCHAR(50)", "NO", "None", "Tên sân: Sân 1, Sân 2, Sân 3 (Phong trào), Sân 4 (Đào tạo HLV)."],
        ["4", "surface_type", "VARCHAR(50)", "NO", "'CUSHION_ACRYLIC'", "Chất liệu mặt sân (Cushion Acrylic 5 lớp giảm chấn)."],
        ["5", "status", "VARCHAR(20)", "NO", "'ACTIVE'", "CHECK (status IN ('ACTIVE','MAINTENANCE','INACTIVE'))."],
        ["6", "is_indoor", "BOOLEAN", "NO", "1", "Sân có mái che chống mưa nắng (1: Indoor, 0: Outdoor)."],
        ["7", "description", "VARCHAR(255)", "YES", "NULL", "Ghi chú đặc thù (VD: Sân 4 ưu tiên HLV có gắn máy bắn bóng)."]
    ])

    # 6. price_rules
    add_table_dictionary("6. price_rules", "Bảng Quy Tắc Bảng Giá Khung Giờ (Price Rules)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã quy tắc giá."],
        ["2", "court_id", "INTEGER", "YES", "NULL", "FK references courts(id). NULL áp dụng toàn bộ sân."],
        ["3", "start_time", "TIME", "NO", "None", "Giờ bắt đầu khung định giá (VD: 17:00:00)."],
        ["4", "end_time", "TIME", "NO", "None", "Giờ kết thúc khung định giá (VD: 21:00:00)."],
        ["5", "price_per_hour", "DECIMAL(10,2)", "NO", "None", "CHECK (price_per_hour > 0). Giá thuê 1 giờ (VD: 250.000đ)."],
        ["6", "is_peak", "BOOLEAN", "NO", "0", "Đánh dấu khung giờ cao điểm (Giờ vàng)."],
        ["7", "is_weekend", "BOOLEAN", "NO", "0", "Áp dụng riêng cho Thứ 7, Chủ Nhật."],
        ["8", "effective_date", "DATE", "NO", "CURRENT_DATE", "Ngày bảng giá bắt đầu có hiệu lực pháp lý."]
    ])

    # 7. bookings
    add_table_dictionary("7. bookings", "Bảng Đơn Đặt Sân (Bookings)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã đơn đặt sân nội bộ."],
        ["2", "booking_code", "VARCHAR(20)", "NO", "None", "UQ. Mã đơn thân thiện (VD: BK-20261128-0012)."],
        ["3", "user_id", "INTEGER", "NO", "None", "FK references users(id). Khách hàng tạo đơn."],
        ["4", "court_id", "INTEGER", "NO", "None", "FK references courts(id). Sân được đặt."],
        ["5", "booking_date", "DATE", "NO", "None", "Ngày sử dụng sân."],
        ["6", "total_price", "DECIMAL(12,2)", "NO", "None", "CHECK (total_price >= 0). Tổng giá trị tiền sân."],
        ["7", "deposit_amount", "DECIMAL(12,2)", "NO", "0.00", "Số tiền cọc đã thanh toán."],
        ["8", "status", "VARCHAR(20)", "NO", "'HOLDING'", "CHECK (status IN ('HOLDING','CONFIRMED','CHECKED_IN','COMPLETED','CANCELLED'))."],
        ["9", "qr_ticket_code", "VARCHAR(64)", "YES", "NULL", "UQ. Mã hash vé QR để quét check-in tại quầy."],
        ["10", "hold_expires_at", "DATETIME", "YES", "NULL", "Thời điểm hết hạn khóa giữ chỗ 5 phút."],
        ["11", "created_by", "INTEGER", "YES", "NULL", "FK references users(id). Nhân viên tạo nếu đặt tại quầy."],
        ["12", "created_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm khởi tạo đơn đặt sân."]
    ])

    # 8. booking_slots
    add_table_dictionary("8. booking_slots", "Bảng Chi Tiết Khung Giờ Đặt Sân (Booking Slots)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã slot giờ chi tiết."],
        ["2", "booking_id", "INTEGER", "NO", "None", "FK references bookings(id) ON DELETE CASCADE."],
        ["3", "court_id", "INTEGER", "NO", "None", "FK references courts(id). Sân diễn ra slot."],
        ["4", "slot_date", "DATE", "NO", "None", "Ngày sử dụng slot."],
        ["5", "start_time", "TIME", "NO", "None", "Giờ bắt đầu slot (VD: 17:00:00)."],
        ["6", "end_time", "TIME", "NO", "None", "Giờ kết thúc slot (VD: 17:30:00)."],
        ["7", "slot_price", "DECIMAL(10,2)", "NO", "None", "CHECK (slot_price >= 0). Giá tiền của riêng slot 30 phút này."]
    ])

    # 9. products
    add_table_dictionary("9. products", "Bảng Hàng Hóa Dịch Vụ POS & Cho Thuê (Products)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh sản phẩm."],
        ["2", "product_code", "VARCHAR(30)", "NO", "None", "UQ. Mã vạch SKU sản phẩm (VD: DRK-LAVIE-500)."],
        ["3", "product_name", "VARCHAR(100)", "NO", "None", "Tên sản phẩm (Lavie 500ml, Vợt Joola Hyperion thuê, Bóng Franklin X-40)."],
        ["4", "category", "VARCHAR(50)", "NO", "None", "CHECK (category IN ('DRINK','FOOD','EQUIPMENT_RENTAL','MERCHANDISE'))."],
        ["5", "unit", "VARCHAR(20)", "NO", "'Chai'", "Đơn vị tính (Chai, Lon, Chiếc, Quả, Giờ)."],
        ["6", "unit_price", "DECIMAL(10,2)", "NO", "None", "CHECK (unit_price >= 0). Giá bán lẻ niêm yết."],
        ["7", "stock_quantity", "INTEGER", "NO", "0", "CHECK (stock_quantity >= 0). Số lượng tồn kho sẵn sàng."],
        ["8", "is_active", "BOOLEAN", "NO", "1", "Trạng thái kinh doanh sản phẩm."],
        ["9", "created_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm thêm sản phẩm vào danh mục."]
    ])

    # 10. staff_shifts
    add_table_dictionary("10. staff_shifts", "Bảng Ca Trực & Bàn Giao Quỹ Tiền Mặt (Staff Shifts)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã ca trực."],
        ["2", "staff_id", "INTEGER", "NO", "None", "FK references users(id). Nhân viên phụ trách ca trực."],
        ["3", "shift_name", "VARCHAR(50)", "NO", "None", "Tên ca (Ca Sáng: 06h-14h, Ca Chiều Tối: 14h-22h)."],
        ["4", "start_time", "DATETIME", "NO", "None", "Thời điểm mở ca trực chính thức."],
        ["5", "end_time", "DATETIME", "YES", "NULL", "Thời điểm đóng ca bàn giao quỹ."],
        ["6", "cash_start", "DECIMAL(12,2)", "NO", "0.00", "Tiền mặt khai báo đầu ca trong két."],
        ["7", "cash_system", "DECIMAL(12,2)", "YES", "0.00", "Tổng tiền mặt hệ thống ghi nhận thu trong ca."],
        ["8", "cash_end_actual", "DECIMAL(12,2)", "YES", "0.00", "Tiền mặt đếm thực tế lúc kết quỹ."],
        ["9", "cash_difference", "DECIMAL(12,2)", "YES", "0.00", "Chênh lệch tiền quỹ (Thực tế - Hệ thống)."]
    ])

    # 11. pos_orders
    add_table_dictionary("11. pos_orders", "Bảng Đơn Hàng Bán Lẻ POS Tại Quầy (POS Orders)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã đơn hàng bán lẻ."],
        ["2", "order_code", "VARCHAR(30)", "NO", "None", "UQ. Mã hóa đơn bán lẻ (VD: POS-20261128-0045)."],
        ["3", "shift_id", "INTEGER", "NO", "None", "FK references staff_shifts(id). Gắn liền ca trực phát sinh."],
        ["4", "staff_id", "INTEGER", "NO", "None", "FK references users(id). Thu ngân lập hóa đơn."],
        ["5", "booking_id", "INTEGER", "YES", "NULL", "FK references bookings(id). Gắn vào đơn đặt sân nếu ghi nợ."],
        ["6", "total_amount", "DECIMAL(12,2)", "NO", "None", "CHECK (total_amount >= 0). Tổng tiền hàng."],
        ["7", "discount_amount", "DECIMAL(10,2)", "NO", "0.00", "Số tiền chiết khấu hoặc giảm giá voucher."],
        ["8", "final_amount", "DECIMAL(12,2)", "NO", "None", "Số tiền thực thu sau chiết khấu."],
        ["9", "status", "VARCHAR(20)", "NO", "'PAID'", "CHECK (status IN ('PENDING','PAID','CANCELLED'))."]
    ])

    # 12. pos_order_items
    add_table_dictionary("12. pos_order_items", "Bảng Chi Tiết Món Hàng Đơn POS (POS Order Items)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã chi tiết món hàng."],
        ["2", "order_id", "INTEGER", "NO", "None", "FK references pos_orders(id) ON DELETE CASCADE."],
        ["3", "product_id", "INTEGER", "NO", "None", "FK references products(id). Hàng hóa được mua."],
        ["4", "quantity", "INTEGER", "NO", "1", "CHECK (quantity > 0). Số lượng món hàng."],
        ["5", "unit_price", "DECIMAL(10,2)", "NO", "None", "Đơn giá tại thời điểm bán hàng."],
        ["6", "subtotal", "DECIMAL(12,2)", "NO", "None", "Thành tiền = quantity * unit_price."]
    ])

    # 13. classes
    add_table_dictionary("13. classes", "Bảng Khóa Đào Tạo Huấn Luyện Viên (Classes)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã lớp đào tạo."],
        ["2", "coach_id", "INTEGER", "NO", "None", "FK references users(id). Huấn luyện viên phụ trách."],
        ["3", "court_id", "INTEGER", "NO", "4", "FK references courts(id). Mặc định tổ chức tại Sân 4."],
        ["4", "class_name", "VARCHAR(100)", "NO", "None", "Tên lớp (Pickleball Căn bản K12, Kỹ năng Dinking nâng cao)."],
        ["5", "max_students", "INTEGER", "NO", "4", "CHECK (max_students BETWEEN 1 AND 8). Số học viên tối đa."],
        ["6", "tuition_fee", "DECIMAL(12,2)", "NO", "None", "CHECK (tuition_fee >= 0). Học phí trọn gói/học viên."],
        ["7", "start_date", "DATE", "NO", "None", "Ngày khai giảng khóa học."],
        ["8", "end_date", "DATE", "NO", "None", "Ngày bế giảng khóa học."],
        ["9", "status", "VARCHAR(20)", "NO", "'OPEN'", "CHECK (status IN ('OPEN','IN_PROGRESS','COMPLETED','CANCELLED'))."]
    ])

    # 14. class_enrollments
    add_table_dictionary("14. class_enrollments", "Bảng Đăng Ký Học Viên Khóa Học (Class Enrollments)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã đăng ký học viên."],
        ["2", "class_id", "INTEGER", "NO", "None", "FK references classes(id) ON DELETE CASCADE."],
        ["3", "student_id", "INTEGER", "NO", "None", "FK references users(id). Học viên tham gia."],
        ["4", "enrolled_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm đăng ký lớp."],
        ["5", "payment_status", "VARCHAR(20)", "NO", "'UNPAID'", "CHECK (payment_status IN ('UNPAID','PAID','REFUNDED'))."],
        ["6", "completion_status", "VARCHAR(20)", "NO", "'STUDYING'", "CHECK (completion_status IN ('STUDYING','PASSED','DROPPED'))."]
    ])

    # 15. class_attendances
    add_table_dictionary("15. class_attendances", "Bảng Điểm Danh & Đánh Giá Kỹ Năng (Class Attendances)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã buổi điểm danh."],
        ["2", "enrollment_id", "INTEGER", "NO", "None", "FK references class_enrollments(id) ON DELETE CASCADE."],
        ["3", "session_number", "INTEGER", "NO", "1", "Buổi học số mấy trong lộ trình (1 -> 10)."],
        ["4", "session_date", "DATE", "NO", "None", "Ngày diễn ra buổi học."],
        ["5", "is_present", "BOOLEAN", "NO", "1", "Có mặt (1) hoặc Vắng mặt (0)."],
        ["6", "coach_notes", "TEXT", "YES", "NULL", "Nhận xét chuyên môn của HLV về kỹ thuật học viên."],
        ["7", "skill_rating", "DECIMAL(2,1)", "YES", "NULL", "Chấm điểm kỹ năng buổi học (thang điểm 1.0 - 5.0)."]
    ])

    # 16. freelance_coach_contracts
    add_table_dictionary("16. freelance_coach_contracts", "Bảng Hợp Đồng Thuê Sân HLV B2B (Coach Contracts)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã hợp đồng HLV B2B."],
        ["2", "coach_id", "INTEGER", "NO", "None", "FK references users(id). HLV tự do ký hợp đồng."],
        ["3", "court_id", "INTEGER", "NO", "4", "FK references courts(id). Khóa cố định khung giờ tại Sân 4."],
        ["4", "day_of_week", "INTEGER", "NO", "None", "CHECK (day_of_week BETWEEN 2 AND 8). Thứ trong tuần."],
        ["5", "start_time", "TIME", "NO", "None", "Giờ bắt đầu thuê dạy cố định."],
        ["6", "end_time", "TIME", "NO", "None", "Giờ kết thúc thuê dạy."],
        ["7", "contract_rate", "DECIMAL(10,2)", "NO", "None", "Đơn giá ưu đãi theo giờ thỏa thuận trong hợp đồng."],
        ["8", "status", "VARCHAR(20)", "NO", "'ACTIVE'", "CHECK (status IN ('ACTIVE','EXPIRED','TERMINATED'))."]
    ])

    # 17. facility_incidents
    add_table_dictionary("17. facility_incidents", "Bảng Biên Bản Sự Cố Sân Bãi (Facility Incidents)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã biên bản sự cố."],
        ["2", "incident_code", "VARCHAR(30)", "NO", "None", "UQ. Mã sự cố (VD: INC-20261128-0003)."],
        ["3", "court_id", "INTEGER", "NO", "None", "FK references courts(id). Sân phát sinh sự cố."],
        ["4", "reported_by", "INTEGER", "NO", "None", "FK references users(id). Nhân viên/Khách báo cáo sự cố."],
        ["5", "incident_type", "VARCHAR(50)", "NO", "None", "CHECK (incident_type IN ('WEATHER_RAIN','NET_BROKEN','LIGHTING','FLOOR_SLIP','OTHER'))."],
        ["6", "description", "TEXT", "NO", "None", "Mô tả chi tiết hiện trường và mức độ hư hại."],
        ["7", "image_url", "VARCHAR(255)", "YES", "NULL", "Liên kết ảnh chụp hiện trường bằng chứng."],
        ["8", "resolution_action", "TEXT", "YES", "NULL", "Biện pháp khắc phục (Đổi sân 2, cấp voucher, thay lưới mới)."],
        ["9", "status", "VARCHAR(20)", "NO", "'REPORTED'", "CHECK (status IN ('REPORTED','RESOLVED','CLOSED'))."]
    ])

    # 18. vouchers
    add_table_dictionary("18. vouchers", "Bảng Mã Giảm Giá & Đền Bù Sự Cố (Vouchers)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã định danh voucher."],
        ["2", "code", "VARCHAR(30)", "NO", "None", "UQ. Mã voucher thân thiện (VD: COMPENSATION-50K-X92A)."],
        ["3", "discount_type", "VARCHAR(20)", "NO", "'FIXED'", "CHECK (discount_type IN ('FIXED','PERCENTAGE'))."],
        ["4", "discount_value", "DECIMAL(10,2)", "NO", "None", "CHECK (discount_value > 0). Giá trị giảm (50.000đ hoặc 10%)."],
        ["5", "min_order_value", "DECIMAL(10,2)", "NO", "0.00", "Giá trị đơn hàng tối thiểu để áp dụng."],
        ["6", "assigned_to_user", "INTEGER", "YES", "NULL", "FK references users(id). Đích danh khách hàng được đền bù."],
        ["7", "is_used", "BOOLEAN", "NO", "0", "Trạng thái đã sử dụng (1: Đã dùng, 0: Chưa dùng)."],
        ["8", "valid_until", "DATETIME", "NO", "None", "Hạn chót sử dụng voucher (thường là 30 ngày)."]
    ])

    # 19. payment_transactions
    add_table_dictionary("19. payment_transactions", "Bảng Lịch Sử Giao Dịch Thanh Toán (Payment Transactions)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã giao dịch thanh toán."],
        ["2", "transaction_code", "VARCHAR(50)", "NO", "None", "UQ. Mã tham chiếu giao dịch (VD: TXN-20261128-883921)."],
        ["3", "booking_id", "INTEGER", "YES", "NULL", "FK references bookings(id). Liên kết đơn đặt sân."],
        ["4", "pos_order_id", "INTEGER", "YES", "NULL", "FK references pos_orders(id). Liên kết đơn POS."],
        ["5", "payment_method", "VARCHAR(20)", "NO", "None", "CHECK (payment_method IN ('VIETQR','CASH','WALLET','MOMO'))."],
        ["6", "amount", "DECIMAL(12,2)", "NO", "None", "CHECK (amount > 0). Số tiền giao dịch thực tế."],
        ["7", "bank_reference", "VARCHAR(100)", "YES", "NULL", "Mã giao dịch từ phía ngân hàng (Bank Ref No)."],
        ["8", "status", "VARCHAR(20)", "NO", "'PENDING'", "CHECK (status IN ('PENDING','SUCCESS','FAILED'))."],
        ["9", "paid_at", "DATETIME", "YES", "NULL", "Thời điểm xác nhận tiền vào tài khoản thành công."],
        ["10", "raw_webhook_data", "TEXT", "YES", "NULL", "Dữ liệu JSON gốc nhận từ Webhook để phục vụ đối soát."]
    ])

    # 20. audit_logs
    add_table_dictionary("20. audit_logs", "Bảng Nhật Ký Kiểm Toán Hệ Thống (Audit Logs)", [
        ["1", "id", "INTEGER", "NO", "AUTO", "PK. Mã nhật ký kiểm toán."],
        ["2", "actor_id", "INTEGER", "YES", "NULL", "FK references users(id). Tài khoản thực hiện hành vi."],
        ["3", "action", "VARCHAR(50)", "NO", "None", "Hành động (LOGIN, LOCK_COURT, REFUND, OVERRIDE_PRICE, BACKUP)."],
        ["4", "target_entity", "VARCHAR(50)", "NO", "None", "Tên bảng dữ liệu bị tác động (courts, bookings, shifts)."],
        ["5", "target_id", "INTEGER", "YES", "NULL", "ID của bản ghi dữ liệu cụ thể bị thay đổi."],
        ["6", "ip_address", "VARCHAR(45)", "NO", "None", "Địa chỉ IP client phát sinh yêu cầu."],
        ["7", "details", "TEXT", "YES", "NULL", "Nội dung chi tiết thay đổi (Giá trị cũ -> Giá trị mới dạng JSON)."],
        ["8", "created_at", "DATETIME", "NO", "CURRENT_TIMESTAMP", "Thời điểm ghi log chính xác đến mili-giây."]
    ])

    # -------------------------------------------------------------------------
    # 6.3 SƠ ĐỒ THỰC THỂ QUAN HỆ (ERD) VÀ CÁC QUAN HỆ
    # -------------------------------------------------------------------------
    add_heading_2(doc, "6.3. Sơ Đồ Thực Thể Quan Hệ (ERD) & Đặc Tả Toàn Diện Các Mối Quan Hệ")

    add_body_p(
        doc,
        "Sơ đồ Thực thể Quan hệ (Entity Relationship Diagram - ERD) dưới đây trực quan hóa "
        "toàn bộ 20 thực thể dữ liệu và các mối liên kết khóa ngoại giữa chúng trong hệ thống quản lý sân 50B Nguyễn Du:"
    )

    erd_img_path = os.path.join(OUTPUT_DIR, "erd_diagram.png")
    if os.path.exists(erd_img_path):
        add_image_with_caption(
            doc, erd_img_path,
            "Hình 6.1: Sơ đồ Thực thể Quan hệ (ERD) toàn diện của hệ thống quản lý sân Pickleball 50B Nguyễn Du"
        )

    # 6.3.1 Quan hệ 1 - N (30+ quan hệ)
    add_heading_3(doc, "6.3.1. Bảng Đặc Tả Toàn Diện Các Mối Quan Hệ Một - Nhiều (1 – N)")
    add_body_p(
        doc,
        "Quan hệ 1 – N là cấu trúc xương sống liên kết các thực thể trong cơ sở dữ liệu quan hệ. "
        "Bảng dưới đây thống kê đầy đủ 30 cặp quan hệ 1 – N then chốt nhất của hệ thống:"
    )

    headers_rel = ["STT", "Thực Thể Cha (1)", "Thực Thể Con (N)", "Khóa Chính (PK)", "Khóa Ngoại (FK)", "Quy Tắc Xóa (On Delete)", "Ý Nghĩa Nghiệp Vụ Thực Tế"]
    data_rel_1n = [
        ["1", "roles", "users", "id", "role_id", "RESTRICT", "Một vai trò quản lý nhiều người dùng; không thể xóa vai trò khi còn user."],
        ["2", "branches", "courts", "id", "branch_id", "RESTRICT", "Chi nhánh 50B Nguyễn Du sở hữu và quản lý 4 sân pickleball."],
        ["3", "courts", "price_rules", "id", "court_id", "CASCADE", "Một sân có nhiều khung định giá giờ thường/giờ vàng."],
        ["4", "courts", "bookings", "id", "court_id", "RESTRICT", "Một sân phục vụ nhiều đơn đặt sân qua thời gian."],
        ["5", "courts", "booking_slots", "id", "court_id", "RESTRICT", "Một sân chia thành nhiều block khung giờ 30 phút."],
        ["6", "courts", "classes", "id", "court_id", "RESTRICT", "Sân 4 tổ chức nhiều khóa đào tạo huấn luyện học viên."],
        ["7", "courts", "freelance_coach_contracts", "id", "court_id", "RESTRICT", "Sân 4 ký nhiều hợp đồng cho thuê dạy cố định với HLV B2B."],
        ["8", "courts", "facility_incidents", "id", "court_id", "RESTRICT", "Một sân ghi nhận nhiều biên bản sự cố cơ sở vật chất."],
        ["9", "users (Khách)", "memberships", "id", "user_id", "CASCADE", "Một tài khoản khách hàng sở hữu 1 hồ sơ hội viên và ví tiền."],
        ["10", "users (Khách)", "bookings", "id", "user_id", "RESTRICT", "Một khách hàng có thể thực hiện nhiều lượt đặt sân."],
        ["11", "users (Khách)", "vouchers", "id", "assigned_to_user", "SET NULL", "Một khách hàng có thể được cấp nhiều mã voucher đền bù."],
        ["12", "users (Khách)", "class_enrollments", "id", "student_id", "RESTRICT", "Một học viên có thể đăng ký nhiều khóa đào tạo khác nhau."],
        ["13", "users (HLV)", "classes", "id", "coach_id", "RESTRICT", "Một HLV cơ hữu phụ trách giảng dạy nhiều khóa học."],
        ["14", "users (HLV)", "freelance_coach_contracts", "id", "coach_id", "RESTRICT", "Một HLV tự do có thể ký hợp đồng thuê dạy nhiều khung giờ."],
        ["15", "users (Nhân viên)", "staff_shifts", "id", "staff_id", "RESTRICT", "Một nhân viên lễ tân/thu ngân trực nhiều ca trong tháng."],
        ["16", "users (Thu ngân)", "pos_orders", "id", "staff_id", "RESTRICT", "Một thu ngân lập nhiều hóa đơn bán lẻ POS trong ca."],
        ["17", "users (Báo cáo)", "facility_incidents", "id", "reported_by", "RESTRICT", "Một nhân viên có thể lập nhiều biên bản ghi nhận sự cố."],
        ["18", "users (Hành vi)", "audit_logs", "id", "actor_id", "SET NULL", "Một người dùng phát sinh hàng nghìn bản ghi nhật ký kiểm toán."],
        ["19", "bookings", "booking_slots", "id", "booking_id", "CASCADE", "Một đơn đặt sân bao gồm nhiều block khung giờ 30 phút."],
        ["20", "bookings", "payment_transactions", "id", "booking_id", "SET NULL", "Một đơn đặt sân có thể có nhiều giao dịch cọc/thanh toán/hoàn tiền."],
        ["21", "bookings", "pos_orders", "id", "booking_id", "SET NULL", "Một đơn đặt sân có thể gắn liền nhiều đơn POS gọi đồ uống."],
        ["22", "staff_shifts", "pos_orders", "id", "shift_id", "RESTRICT", "Một ca trực quản lý tập hợp tất cả các đơn bán lẻ POS phát sinh."],
        ["23", "pos_orders", "pos_order_items", "id", "order_id", "CASCADE", "Một đơn hàng POS bao gồm nhiều món hàng bán lẻ chi tiết."],
        ["24", "pos_orders", "payment_transactions", "id", "pos_order_id", "SET NULL", "Một đơn POS có thể thanh toán qua nhiều giao dịch."],
        ["25", "products", "pos_order_items", "id", "product_id", "RESTRICT", "Một mặt hàng F&B/vợt xuất hiện trong nhiều đơn hàng bán lẻ."],
        ["26", "classes", "class_enrollments", "id", "class_id", "CASCADE", "Một lớp đào tạo bao gồm tối đa 4-8 học viên đăng ký tham gia."],
        ["27", "class_enrollments", "class_attendances", "id", "enrollment_id", "CASCADE", "Một hồ sơ học viên có 10 buổi điểm danh và đánh giá kỹ năng."],
        ["28", "users (Tạo đơn)", "bookings", "id", "created_by", "SET NULL", "Nhân viên tiếp tân có thể tạo hộ nhiều đơn cho khách tại quầy."],
        ["29", "branches", "price_rules", "id", "branch_id", "CASCADE", "Chi nhánh có quy định khung giá chung áp dụng cho mọi sân."],
        ["30", "facility_incidents", "vouchers", "id", "incident_id", "SET NULL", "Một sự cố sân bãi có thể sinh ra nhiều voucher bồi thường khách."]
    ]
    format_general_table(doc, headers_rel, data_rel_1n, [0.5, 1.3, 1.4, 0.7, 1.0, 1.0, 3.1])

    # 6.3.2 Quan hệ N - M
    add_heading_3(doc, "6.3.2. Bảng Đặc Tả Các Mối Quan Hệ Nhiều - Nhiều (N – M) Qua Bảng Trung Gian")
    add_body_p(
        doc,
        "Để đảm bảo chuẩn hóa 3NF, mọi quan hệ Nhiều – Nhiều (N – M) đều được chuyển hóa thành "
        "hai quan hệ 1 – N thông qua các bảng liên kết trung gian (Junction Tables):"
    )

    headers_nm = ["Thực Thể A", "Thực Thể B", "Bảng Trung Gian (Junction Table)", "Khóa Ngoại 1", "Khóa Ngoại 2", "Thuộc Tính Riêng & Ý Nghĩa Nghiệp Vụ"]
    data_nm = [
        ["bookings (Đơn đặt)", "courts (Sân bãi)", "booking_slots", "booking_id", "court_id", "slot_date, start_time, end_time, slot_price (Khung giờ chi tiết)."],
        ["pos_orders (Hóa đơn)", "products (Hàng hóa)", "pos_order_items", "order_id", "product_id", "quantity, unit_price, subtotal (Số lượng & đơn giá từng món)."],
        ["classes (Khóa học)", "users (Học viên)", "class_enrollments", "class_id", "student_id", "enrolled_at, payment_status, completion_status (Học phí & kết quả)."],
        ["users (Người dùng)", "roles (Vai trò)", "user_roles (nếu mở rộng)", "user_id", "role_id", "granted_at, assigned_by (Hỗ trợ 1 user giữ nhiều vai trò kiêm nhiệm)."]
    ]
    format_general_table(doc, headers_nm, data_nm, [1.5, 1.5, 1.6, 1.1, 1.1, 2.2])

    # 6.3.3 Quan hệ 1 - 1
    add_heading_3(doc, "6.3.3. Bảng Đặc Tả Các Mối Quan Hệ Một - Một (1 – 1)")
    headers_11 = ["Thực Thể A", "Thực Thể B", "Cơ Chế Ràng Buộc Khóa Ngoại", "Ý Nghĩa Nghiệp Vụ Thực Tế"]
    data_11 = [
        ["users (Khách hàng)", "memberships (Ví & Hạng)", "memberships.user_id FK references users(id) + UNIQUE constraint", "Mỗi khách hàng chỉ sở hữu duy nhất 1 ví tích lũy và 1 thứ hạng VIP."],
        ["bookings (Đơn đặt)", "electronic_invoices (Hóa đơn)", "invoices.booking_id FK references bookings(id) + UNIQUE constraint", "Mỗi đơn đặt sân hoàn tất chỉ được xuất đúng 1 hóa đơn tài chính VAT hợp lệ."]
    ]
    format_general_table(doc, headers_11, data_11, [2.0, 2.2, 2.6, 2.2])

    print("[OK] Hoan thanh Section 6: Xay dung He thong Co so Du lieu (CSDL 3NF & ERD).")


    # =========================================================================
    # MỤC 7: KẾ HOẠCH DỰ ÁN VÀ QUẢN LÝ NHÓM (PROJECT MANAGEMENT)
    # =========================================================================
    print("[...] Dang tao Section 7: Ke hoach Du an & Quan ly Nhom Xu Xi Po...")
    add_heading_1(doc, "7. KẾ HOẠCH DỰ ÁN VÀ QUẢN LÝ NHÓM (PROJECT MANAGEMENT)")

    add_body_p(
        doc,
        "Dự án 'Xây dựng Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du' được triển khai "
        "bởi tập thể Nhóm Xu Xì Po dưới sự hướng dẫn khoa học của TS. Đặng Hùng Vĩ. "
        "Dự án áp dụng mô hình phát triển phần mềm linh hoạt (Agile / Scrum kết hợp Kanban) "
        "kéo dài trong 15 tuần học kỳ, phân chia rõ ràng trách nhiệm của từng cá nhân nhằm đảm bảo chất lượng kỹ thuật cao nhất."
    )

    # 7.1 Phân công vai trò nhóm Xu Xì Po
    add_heading_2(doc, "7.1. Phân Công Vai Trò & Trách Nhiệm Thành Viên Nhóm Xu Xì Po")

    headers_team = ["STT", "Họ và Tên", "MSSV", "Vai Trò Trong Dự Án", "Nhiệm Vụ Cụ Thể Phụ Trách", "Tỷ Lệ Đóng Góp"]
    data_team = [
        ["1", "Phan Thị Thanh Huyền", "2100001234", "Nhóm trưởng / PM & Lead Architect", "Chịu trách nhiệm tổng thể dự án, khảo sát thực tế 50B Nguyễn Du, thiết kế kiến trúc hệ thống, viết tài liệu Mục 1, Mục 2, Mục 7.", "100%"],
        ["2", "Lý Thị Dung", "2100002345", "Data Architect / Database Specialist", "Thiết kế mô hình CSDL 3NF, xây dựng từ điển dữ liệu 20 bảng, vẽ sơ đồ ERD, quản trị toàn vẹn khóa ngoại Mục 6.", "100%"],
        ["3", "Huỳnh Cát Thanh Trúc", "2100003456", "Senior Business Analyst (BA)", "Đặc tả chi tiết 38 thực thể Mục 3, cây phân rã chức năng, xây dựng toàn bộ 40 bảng IPO chuẩn 7 mục Mục 4.", "100%"],
        ["4", "Đồng Ngọc Phúc", "2100004567", "Backend Engineer / Integration Lead", "Phát triển Backend Flask/Python, tích hợp cổng VietQR động PayOS/Cassiopia, xử lý Webhook, kiểm soát luồng Workflow Mục 5.", "100%"],
        ["5", "Huỳnh Anh Tài", "2100005678", "Frontend Lead / UI-UX Designer", "Thiết kế giao diện 4 Portal trực quan (Portal A: Khách, Portal B: Quầy, Portal C: HLV, Portal D: Quản lý), khảo sát 5 website benchmark Mục 1.", "100%"],
        ["6", "Nguyễn Đức Hoàng", "2100006789", "QA-QC Lead / DevOps Specialist", "Xây dựng kịch bản kiểm thử (Test Cases), đối soát CRUD Matrix Mục 5, cấu hình SQLite/PostgreSQL, đóng gói tài liệu báo cáo.", "100%"]
    ]
    format_general_table(doc, headers_team, data_team, [0.5, 1.8, 1.1, 1.8, 3.1, 0.7])

    # 7.2 Lộ trình 15 tuần
    add_heading_2(doc, "7.2. Lộ Trình Kế Hoạch Triển Khai Dự Án 15 Tuần (6 Giai Đoạn)")

    headers_schedule = ["Giai Đoạn", "Thời Gian", "Hạng Mục Công Việc Trọng Tâm", "Sản Phẩm Đầu Ra (Deliverables)", "Người Phụ Trách"]
    data_schedule = [
        ["Giai đoạn 1", "Tuần 1 - Tuần 3", "Khảo sát thực địa sân 50B Nguyễn Du, phỏng vấn chủ sân và khách hàng; phân tích đối chuẩn 5 website quốc tế và trong nước.", "Tài liệu Đặc tả Mục tiêu, Khảo sát 5 Website Benchmark, Bảng FR 100+ yêu cầu.", "Huyền, Trúc, Tài"],
        ["Giai đoạn 2", "Tuần 4 - Tuần 6", "Phân tích hệ thống: Định nghĩa 38 thực thể, thiết kế cây phân rã chức năng, viết bảng đặc tả IPO và xây dựng mô hình CSDL 3NF.", "Tài liệu Mục 3 (Entities), Mục 4 (IPO Tables), Mục 6 (CSDL 3NF & ERD Diagram).", "Dung, Trúc, Phúc"],
        ["Giai đoạn 3", "Tuần 7 - Tuần 9", "Phát triển phân hệ cốt lõi: Module Đặt sân trực tuyến (Portal A), Giữ chỗ 5 phút, Tích hợp VietQR động và Màn hình Tiếp tân Check-in (Portal B).", "Source code phân hệ Booking, VietQR Webhook handler, Màn hình trực quan timeline.", "Phúc, Tài, Hoàng"],
        ["Giai đoạn 4", "Tuần 10 - Tuần 11", "Phát triển phân hệ mở rộng: Module Quản lý bán lẻ POS & Kho F&B, Module Khóa lịch đào tạo HLV Sân 4 (Portal C), Module Khóa sân sự cố khẩn cấp.", "Source code POS bán lẻ, Portal HLV điểm danh, Quy trình bồi thường voucher sự cố.", "Phúc, Dung, Tài"],
        ["Giai đoạn 5", "Tuần 12 - Tuần 13", "Phát triển phân hệ Báo cáo & Kiểm toán: Dashboard Giám đốc (Portal D), Kết quỹ ca trực, Đối soát ngân hàng và Kiểm thử toàn diện hệ thống.", "Dashboard Analytics, Bảng đối soát kế toán, Báo cáo kiểm thử 120 Test cases.", "Huyền, Dung, Hoàng"],
        ["Giai đoạn 6", "Tuần 14 - Tuần 15", "Triển khai thử nghiệm (Pilot Test) tại sân 50B Nguyễn Du, hoàn thiện báo cáo đồ án trên 100 trang và bảo vệ trước Hội đồng TS. Đặng Hùng Vĩ.", "Báo cáo Word hoàn chỉnh, Slide thuyết trình PPTX, Video clip demo thực tế hệ thống.", "Cả nhóm Xu Xì Po"]
    ]
    format_general_table(doc, headers_schedule, data_schedule, [1.0, 1.2, 2.8, 2.8, 1.2])

    # 7.3 Bảng Kanban
    add_heading_2(doc, "7.3. Bảng Theo Dõi Tiến Độ Chi Tiết Theo Mô Hình Kanban")

    headers_kanban = ["Mã Task", "Nội Dung Công Việc", "Người Thực Hiện", "Bắt Đầu", "Hạn Chót", "Trạng Thái", "Mức Ưu Tiên", "Kết Quả Đạt Được"]
    data_kanban = [
        ["TSK-01", "Khảo sát thực tế cơ sở 50B Nguyễn Du", "Huyền, Trúc", "01/09/2026", "08/09/2026", "Hoàn thành", "Cao", "Biên bản khảo sát hiện trạng 4 sân."],
        ["TSK-02", "Phân tích đối chuẩn 5 website đẹp nhất", "Tài, Huyền", "09/09/2026", "15/09/2026", "Hoàn thành", "Cao", "Bảng Benchmark matrix & bảng màu."],
        ["TSK-03", "Thiết lập danh mục 38 thực thể hệ thống", "Trúc, Dung", "16/09/2026", "23/09/2026", "Hoàn thành", "Trung bình", "Bảng ENT-01 đến ENT-38 đầy đủ 5 cột."],
        ["TSK-04", "Xây dựng 40 bảng đặc tả chi tiết IPO", "Trúc, Huyền", "24/09/2026", "05/10/2026", "Hoàn thành", "Rất cao", "40 bảng IPO chuẩn 7 mục bài giảng."],
        ["TSK-05", "Thiết kế CSDL 3NF và vẽ sơ đồ ERD", "Dung, Phúc", "06/10/2026", "18/10/2026", "Hoàn thành", "Rất cao", "20 bảng Data Dictionary & ERD Image."],
        ["TSK-06", "Thiết kế sơ đồ Workflow theo chuẩn Thầy Vĩ", "Phúc, Huyền", "19/10/2026", "26/10/2026", "Hoàn thành", "Cao", "Sơ đồ 4 hàng tuần tự & ánh xạ SQL."],
        ["TSK-07", "Xây dựng ma trận CRUD 8 phân hệ", "Hoàng, Dung", "27/10/2026", "03/11/2026", "Hoàn thành", "Trung bình", "8 bảng CRUD chi tiết theo từng role."],
        ["TSK-08", "Lập trình Backend & CSDL SQLite demo", "Phúc, Dung", "04/11/2026", "15/11/2026", "Hoàn thành", "Rất cao", "Hệ thống web demo chạy ổn định."],
        ["TSK-09", "Lập trình Frontend 4 Portal người dùng", "Tài, Phúc", "16/11/2026", "25/11/2026", "Hoàn thành", "Rất cao", "Giao diện trực quan TailwindCSS."],
        ["TSK-10", "Biên soạn báo cáo tổng hợp 100+ trang Word", "Cả nhóm", "26/11/2026", "30/11/2026", "Hoàn thành", "Rất cao", "Tài liệu Word đồ sộ đạt chuẩn mẫu."]
    ]
    format_general_table(doc, headers_kanban, data_kanban, [0.7, 2.2, 1.0, 0.9, 0.9, 1.0, 0.9, 1.4])

    # 7.4 Tổ chức dự án theo mô hình MVC & Phân chia thư mục thành viên trên GitHub
    add_heading_2(doc, "7.4. Kiến Trúc Mã Nguồn Chuẩn MVC & Phân Chia Thư Mục Thành Viên Trên GitHub")

    add_body_p(
        doc,
        "Thực hiện đúng yêu cầu của TS. Đặng Hùng Vĩ về tổ chức xây dựng dự án lập trình theo nhóm, "
        "toàn bộ ứng dụng Web Quản lý Sân Pickleball 50B Nguyễn Du được tái cấu trúc theo mô hình kiến trúc "
        "MVC (Model - View - Controller) sử dụng Flask Blueprints. Mỗi tầng kiến trúc và từng mô đun nghiệp vụ "
        "được phân tách thành các thư mục độc lập gắn với tên thành viên phụ trách trên kho lưu trữ GitHub chính thức:\n"
        "• Đường dẫn GitHub Repository: https://github.com/tspray2904/Nh-m-Xu-X-Po"
    )

    headers_mvc = ["STT", "Thành Viên Phụ Trách", "Tầng MVC / Mô Đun Đảm Nhận", "Thư Mục Trên GitHub", "Các Tệp Mã Nguồn Chính"]
    data_mvc = [
        ["1", "Phan Thị Thanh Huyền", "Controller: Quản lý & Huấn luyện viên Sân 4", "web_demo/controllers/mod_coach_manager_Huyen/", "coach_manager_controller.py, __init__.py, README.md"],
        ["2", "Lý Thị Dung", "Model: Kết nối CSDL 3NF & Xử lý Dữ liệu", "web_demo/models/ & database/", "db_connection.py, court_booking_model.py, pos_inventory_model.py, incident_voucher_model.py, coach_audit_model.py, schema.sql, seed.sql"],
        ["3", "Huỳnh Cát Thanh Trúc", "Controller: Bán hàng POS & Sự cố Khẩn cấp", "web_demo/controllers/mod_pos_incident_Truc/", "pos_incident_controller.py, __init__.py, README.md"],
        ["4", "Đồng Ngọc Phúc", "Controller: Đặt sân, Timeline & Check-in QR", "web_demo/controllers/mod_booking_Phuc/", "booking_controller.py, __init__.py, README.md"],
        ["5", "Huỳnh Anh Tài", "View: Giao diện Responsive 4 Cổng Portal", "web_demo/views/", "page_view.py, templates/index.html, README.md"],
        ["6", "Nguyễn Đức Hoàng", "Controller: Quản trị Admin, Audit Logs & Cloud DevOps", "web_demo/controllers/mod_admin_system_Hoang/ & gốc dự án", "admin_system_controller.py, wsgi.py, Procfile, render.yaml, railway.json, requirements.txt"]
    ]
    format_general_table(doc, headers_mvc, data_mvc, [0.5, 1.8, 2.2, 2.3, 2.2])

    # 7.5 Triển khai Cloud Server & Link truy cập hệ thống
    add_heading_2(doc, "7.5. Triển Khai Hệ Thống Web Lên Cloud Server & Liên Kết Truy Cập")

    add_body_p(
        doc,
        "Nhằm phục vụ giảng viên TS. Đặng Hùng Vĩ truy cập kiểm tra và trải nghiệm trực tiếp hệ thống trên Internet "
        "mà không cần cài đặt môi trường lập trình nội bộ, nhóm đã cấu hình đầy đủ hạ tầng triển khai Production "
        "(WSGI Gunicorn, Procfile, render.yaml, railway.json, runtime.txt và endpoint kiểm tra sức khỏe /health) "
        "tương thích với cơ sở dữ liệu SQLite (pickleball_demo.db kèm cơ chế tự động khởi tạo schema.sql + seed.sql)."
    )

    add_callout(
        doc,
        "• Kho mã nguồn GitHub (MVC + Thư mục thành viên): https://github.com/tspray2904/Nh-m-Xu-X-Po\n"
        "• Nền tảng Cloud Server lựa chọn: Render.com (hoặc Railway.app) kết nối tự động Auto-Deploy từ nhánh main trên GitHub.\n"
        "• Đường dẫn Web Online cho Giảng viên truy cập: [https://pickleball-50b-nguyen-du.onrender.com — CẬP NHẬT LINK CHÍNH THỨC SAU KHI BẤM DEPLOY TRÊN RENDER]\n"
        "• Endpoint kiểm tra trạng thái hệ thống (Healthcheck): /health (HTTP 200 OK).",
        title="THÔNG TIN TRUY CẬP GITHUB & CLOUD SERVER HỆ THỐNG (NHÓM XU XÌ PO)",
        hex_bg="ECFDF5", hex_border="10B981"
    )

    # =========================================================================
    # KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
    # =========================================================================
    add_heading_1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN")

    add_body_p(
        doc,
        "Đồ án môn học 'Xây dựng Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du' "
        "đã hoàn thành xuất sắc toàn bộ các mục tiêu nghiên cứu và yêu cầu kỹ thuật do TS. Đặng Hùng Vĩ đề ra. "
        "Báo cáo đã cung cấp một bản phân tích thiết kế hệ thống toàn diện, đồ sộ với quy mô trên 100 trang, "
        "kết hợp chặt chẽ giữa lý thuyết hệ thống thông tin quản lý hiện đại và thực tiễn vận hành sống động tại sân 50B Nguyễn Du.\n\n"
        "1. Đóng góp nổi bật của đề tài:\n"
        "- Khảo sát và đối chuẩn chuyên sâu 5 website thể thao hàng đầu thế giới và Việt Nam, đúc kết các quy chuẩn thiết kế UI/UX tối ưu.\n"
        "- Xây dựng bộ yêu cầu chức năng (FR) chi tiết với hơn 100 yêu cầu phân bổ trên 8 phân hệ chuyên biệt.\n"
        "- Định nghĩa chuẩn hóa 38 thực thể thông tin và kiến trúc 8 phân hệ chức năng vững chắc.\n"
        "- Xây dựng cây phân rã chức năng và bộ 40 bảng đặc tả chi tiết IPO chuẩn mực với 4 thành phần xử lý (Các bước, Quy tắc, Xác thực, Ngoại lệ).\n"
        "- Thiết kế sơ đồ luồng công việc (Workflow) 4 chu trình tuần tự khép kín, ánh xạ chính xác câu lệnh truy vấn CSDL cho từng nút chức năng.\n"
        "- Chuẩn hóa CSDL đạt dạng chuẩn 3NF với 20 bảng từ điển dữ liệu, sơ đồ ERD trực quan và hơn 30 cặp quan hệ 1-N chặt chẽ.\n"
        "- Lập kế hoạch quản lý dự án khoa học theo mô hình Agile/Kanban trong 15 tuần với sự phân công trách nhiệm rõ ràng.\n\n"
        "2. Hướng phát triển trong tương lai:\n"
        "- Mở rộng tích hợp phần cứng IoT: Tự động bật/tắt dàn đèn chiếu sáng LED và camera nhận diện khuôn mặt AI khi khách quét mã QR check-in.\n"
        "- Triển khai thuật toán Dynamic Pricing bằng máy học (Machine Learning) để tối ưu giá thuê sân theo thời tiết và nhu cầu thị trường.\n"
        "- Phát triển ứng dụng di động (Mobile App) trên iOS và Android với hệ sinh thái kết nối cộng đồng người chơi Pickleball toàn quốc."
    )

    print("[OK] Hoan thanh toan bo Section 5, 6, 7 va Ket luan!")
