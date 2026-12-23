"""
Tạo TÀI LIỆU TỰ HỌC, PHÂN CÔNG & KỊCH BẢN BÁO CÁO CUỐI KỲ CHO 5 THÀNH VIÊN NHÓM XU XÌ PO
Giúp từng thành viên (Thịnh, Gia, Tịnh, Tín, Hưng) tự hiểu code MVC, tự nắm luồng web,
tự luyện nói và trả lời câu hỏi phản biện trước TS. Đặng Hùng Vĩ.
"""
import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

sys.stdout.reconfigure(encoding="utf-8")

from report_helpers import (
    add_heading_1, add_heading_2, add_heading_3, add_body_p,
    add_callout, format_general_table
)

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_DOCX = os.path.join(OUTPUT_DIR, "Huong_Dan_Phan_Cong_Bao_Cao_Nhom_XuXiPo.docx")


def build_guide():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(15, 23, 42)
    normal.paragraph_format.line_spacing = 1.18
    normal.paragraph_format.space_after = Pt(4)

    # =========================================================================
    # TRANG BÌA TÀI LIỆU NHÓM
    # =========================================================================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_top = p_top.add_run("TRƯỜNG ĐẠI HỌC SƯ PHẠM – ĐẠI HỌC ĐÀ NẴNG\nKHOA TOÁN – TIN • NHÓM XU XÌ PO\n-----***-----\n\n")
    r_top.bold = True
    r_top.font.name = "Arial"
    r_top.font.size = Pt(12)
    r_top.font.color.rgb = RGBColor(15, 23, 42)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run(
        "CẨM NANG PHÂN CÔNG, TỰ HỌC CODE MVC\n& KỊCH BẢN BÁO CÁO CUỐI KỲ TRỰC TIẾP TRÊN WEB\n\n"
    )
    r_title.bold = True
    r_title.font.name = "Arial"
    r_title.font.size = Pt(17)
    r_title.font.color.rgb = RGBColor(2, 132, 199)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run(
        "Đề tài: Xây dựng Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du\n"
        "Giảng viên hướng dẫn: TS. Đặng Hùng Vĩ\n\n"
    )
    r_sub.bold = True
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(12)

    add_callout(
        doc,
        "• Đường dẫn Web Cloud (chạy live khi bảo vệ): https://pickleball-50b-nguyen-du.onrender.com\n"
        "• Kho mã nguồn GitHub (cấu trúc MVC 5 thành viên): https://github.com/tspray2904/Nh-m-Xu-X-Po\n"
        "• Slide trình chiếu 4 phần chuẩn bảo vệ: Slide_Bao_Cao_Cuoi_Ky_Pickleball_50B_Nguyen_Du.pptx\n"
        "• Nguyên tắc báo cáo Thầy yêu cầu: Trình bày trực tiếp trên Web theo đúng thứ tự:\n"
        "  (1) CÁC PHÂN HỆ  →  (2) CÁC CHỨC NĂNG  →  (3) CÁC MÔ ĐUN (MVC/CSDL)  →  (4) THAO TÁC LUỒNG CHÍNH.",
        title="THÔNG TIN TRỌNG TÂM CẢ NHÓM PHẢI NẮM VỮNG TRƯỚC KHI LÊN BẢNG",
        hex_bg="EFF6FF", hex_border="0284C7"
    )

    # =========================================================================
    # PHẦN I: HIỂU HỆ THỐNG TRONG 3 PHÚT & BẢNG PHÂN CÔNG NÓI
    # =========================================================================
    add_heading_1(doc, "PHẦN I. TỔNG QUAN NGUYÊN LÝ WEB & PHÂN CÔNG THUYẾT TRÌNH (5 NGƯỜI)")

    add_heading_2(doc, "1.1. Giải thích đơn giản nhất: Ứng dụng Web của nhóm chạy như thế nào?")
    add_body_p(
        doc,
        "Toàn bộ ứng dụng Web của nhóm viết bằng ngôn ngữ Python (Flask Framework) kết hợp Giao diện Vue 3 + TailwindCSS "
        "và Cơ sở dữ liệu SQLite (20 bảng chuẩn 3NF), tổ chức theo mô hình MVC (Model – View – Controller). "
        "Bất kỳ thành viên nào khi đọc phần này cũng chỉ cần hiểu một vòng đi đơn giản khi người dùng bấm nút trên web:\n"
        "1. Người dùng bấm nút trên màn hình (Tầng VIEW — web_demo/views/templates/index.html).\n"
        "2. Trình duyệt gửi yêu cầu HTTP (fetch('/api/...')) vào đúng Bộ điều phối (Tầng CONTROLLER — web_demo/controllers/mod_*/).\n"
        "3. Controller gọi sang Tầng Dữ liệu (Tầng MODEL — web_demo/models/*.py) để kiểm tra quy tắc nghiệp vụ, đọc/ghi vào SQLite (web_demo/pickleball_demo.db) và ghi lại nhật ký audit_logs.\n"
        "4. Kết quả JSON trả về cho VIEW để màn hình cập nhật trạng thái sân, ví tiền, tồn kho hay nhật ký ngay lập tức."
    )

    add_heading_2(doc, "1.2. Bảng Phân Công Thuyết Trình Theo Đúng Thứ Tự 4 Bước (~12 Phút)")

    headers_plan = ["Thứ Tự", "Thành Viên", "Lớp / Đóng Góp", "Thư Mục Code Sở Hữu", "Nhiệm Vụ Khi Báo Cáo (Đúng Trình Tự 4 Phần)", "Thời Lượng"]
    data_plan = [
        ["Người 1", "Trương Gia Thịnh\n(Nhóm trưởng)", "24CNTT2\n29-04-2006\n(30%)", "controllers/mod_booking_Thinh/\n& web_demo/app.py",
         "• Mở đầu, giới thiệu đề tài & link Web Cloud.\n• PHẦN 1: Điểm qua 5 Phân hệ (Portals [A]→[E]).\n• PHẦN 3 (MVC): Giải thích App Factory & mod_booking_Thinh.\n• PHẦN 4 (Demo Bước 1): Đặt sân ở Cổng [A] + thử chặn Sân 4.", "~2.5 phút"],
        ["Người 2", "Võ Thanh Hoàng Gia", "24CNTT2\n24-09-2006\n(20%)", "web_demo/views/",
         "• PHẦN 2 (Chức năng): Trình bày chi tiết 6 tab của Cổng [A] Khách Hàng & lưới lịch 30 phút (Trống/Đặt/HLV/Khóa).\n• PHẦN 3 (Mô đun): Giải thích Tầng View (page_view.py, index.html, Vue3/Tailwind & 5 website benchmark).", "~2.0 phút"],
        ["Người 3", "Lê Xuân Quốc Tịnh", "24CNTT2\n09-07-2006\n(20%)", "web_demo/models/\n& database/",
         "• PHẦN 3 (Mô đun CSDL): Giải thích 5 file tầng Model & 20 bảng SQLite 3NF (nhấn mạnh bookings, booking_slots, products, facility_incidents, audit_logs), công thức tính tiền 30p & chống trùng giờ.", "~2.5 phút"],
        ["Người 4", "Nguyễn Quốc Tín", "24CNTT1\n08-08-2006\n(20%)", "controllers/mod_pos_incident_Tin/",
         "• PHẦN 2 (Chức năng): Giải thích các chức năng Cổng [B] Vận Hành & Cổng [D] Quản Lý.\n• PHẦN 3 (Mô đun): Giải thích mod_pos_incident_Tin.\n• PHẦN 4 (Demo Bước 2 & 3): Check-in QR, bán POS trừ kho, Khóa sự cố 30s ở [B] → Mở lại ở [D].", "~2.5 phút"],
        ["Người 5", "Phạm Quốc Hưng", "24CNTT1\n03-03-2006\n(10%)", "controllers/mod_coach_admin_Hung/\n& cấu hình Cloud",
         "• PHẦN 2 (Chức năng): Trình bày Cổng [C] HLV Sân 4 & Cổng [E] Admin (Least Privilege).\n• PHẦN 3 (Mô đun & Cloud): Giải thích mod_coach_admin_Hung + Render Auto-Deploy.\n• PHẦN 4 (Demo Bước 4 & 5): Xác nhận/Hủy lịch HLV ở [C] → Kiểm tra Audit Logs & Backup DB ở [E].", "~2.5 phút"],
    ]
    format_general_table(doc, headers_plan, data_plan, [0.7, 1.35, 0.95, 1.5, 2.55, 0.75], align_center_cols=[0, 2, 5])

    add_callout(
        doc,
        "1. Trước khi tới lượt nhóm 5 phút: Mở sẵn https://pickleball-50b-nguyen-du.onrender.com trên trình duyệt để server gói Free của Render 'thức dậy' (nếu ngủ sau 15 phút không truy cập, lần đầu mở sẽ chờ 30–50 giây).\n"
        "2. Mở sẵn 3 tab trên trình duyệt: Tab 1 = Web Cloud Live; Tab 2 = GitHub repo (tspray2904/Nh-m-Xu-X-Po); Tab 3 = Slide_Bao_Cao_Cuoi_Ky_Pickleball_50B_Nguyen_Du.pptx.\n"
        "3. Nếu muốn đưa web về dữ liệu sạch ban đầu khi chạy thử xong trước giờ chấm: vào Dashboard Render bấm 'Manual Deploy → Deploy latest commit' để reset DB SQLite về trạng thái gốc.",
        title="CHECKLIST KỸ THUẬT TRƯỚC GIỜ BÁO CÁO",
        hex_bg="FFFBEB", hex_border="D97706"
    )

    doc.add_page_break()

    # =========================================================================
    # PHẦN II: TÀI LIỆU TỰ HỌC & KỊCH BẢN RIÊNG CHO TỪNG THÀNH VIÊN
    # =========================================================================
    add_heading_1(doc, "PHẦN II. HỒ SƠ TỰ HỌC & KỊCH BẢN NÓI CHI TIẾT CHO TỪNG THÀNH VIÊN")

    def add_member_dossier(idx_str, full_name, meta, folder_path, role_desc, tech_study_points, script_lines, qa_list):
        add_heading_2(doc, f"2.{idx_str}. THÀNH VIÊN {idx_str}: {full_name.upper()} ({meta})")
        add_body_p(doc, f"• Vai trò & Thư mục trên GitHub: {role_desc} — Thư mục: {folder_path}")

        add_heading_3(doc, f"A. Kiến thức cốt lõi {full_name} cần tự đọc hiểu trước khi lên bảng:")
        for pt in tech_study_points:
            add_body_p(doc, pt)

        add_heading_3(doc, f"B. Kịch bản lời thoại mẫu khi Thầy chấm (Nói đúng phần mình đảm nhận):")
        add_callout(doc, "\n".join(script_lines), title=f"LỜI THOẠI GỢI Ý CHO {full_name.upper()}", hex_bg="F0F9FF", hex_border="0284C7")

        add_heading_3(doc, f"C. Bộ câu hỏi phản biện Thầy có thể hỏi riêng {full_name} & Cách trả lời:")
        headers_qa = ["STT", "Câu hỏi dự kiến của Thầy Đặng Hùng Vĩ", "Cách trả lời chuẩn xác theo code thực tế"]
        format_general_table(doc, headers_qa, qa_list, [0.55, 2.75, 4.4], align_center_cols=[0])
        doc.add_page_break()

    # -------------------------------------------------------------------------
    # MEMBER 1: TRƯƠNG GIA THỊNH
    # -------------------------------------------------------------------------
    add_member_dossier(
        "1",
        "Trương Gia Thịnh",
        "24CNTT2 • Ngày sinh: 29-04-2006",
        "web_demo/controllers/mod_booking_Thinh/ & web_demo/app.py",
        "Nhóm trưởng / Kiến trúc App Factory MVC & Mô đun Đặt sân, Timeline, Check-in QR",
        [
            "1. File web_demo/app.py (App Factory): Chứa hàm create_app() làm nhiệm vụ khởi tạo ứng dụng Flask, gọi init_db_if_needed() để đảm bảo file CSDL pickleball_demo.db luôn sẵn sàng, đăng ký tầng View (page_bp) và đăng ký 3 Blueprint Controller trong ALL_CONTROLLERS (mod_booking_Thinh, mod_pos_incident_Tin, mod_coach_admin_Hung). Khi chạy local hoặc cloud đều bind host='0.0.0.0' và đọc biến môi trường PORT.",
            "2. File web_demo/controllers/mod_booking_Thinh/booking_controller.py: Khai báo Blueprint booking_bp quản lý 6 API cốt lõi:\n"
            "   - GET /api/state: Gọi CoachAuditModel.get_full_system_state() lấy toàn bộ trạng thái 4 sân, đơn đặt, sản phẩm POS, đơn POS, sự cố, audit_logs, thông tin Đặng Thành Viên (Gold), lịch Sân 4 HLV, hợp đồng B2B, voucher và price_rules.\n"
            "   - GET /api/schedule: Nhận tham số ?date=YYYY-MM-DD, gọi CourtBookingModel.get_schedule_grid() trả về lưới 34 khung 30 phút (từ 06:00 đến 22:30) cho 4 sân.\n"
            "   - POST /api/bookings/guest: Đặt sân cho Khách vãng lai (chỉ cần Tên + SĐT, tự sinh mã PKB-YYYYMMDD-Gxxxx và QR_GUEST_..., thanh toán VietQR).\n"
            "   - POST /api/bookings/member: Đặt sân cho Thành viên VIP (user_id=6 - Đặng Thành Viên hạng Gold), tự động giảm 10%, cộng trừ Voucher đền bù 100.000đ nếu chọn, kiểm tra số dư ví trước khi trừ và cộng điểm thưởng.\n"
            "   - POST /api/bookings/walkin: Nhân viên đặt hộ khách đến trực tiếp tại quầy (CHECKED_IN / COMPLETED ngay).\n"
            "   - POST /api/bookings/checkin: Quét mã QR hoặc bấm Check-in theo booking_id để cập nhật check_in_at và trạng thái COMPLETED.",
            "3. Quy tắc chặn Sân 4: Ngay trong create_guest_booking() và create_member_booking(), nếu court_id == 4 hệ thống trả về HTTP 400 với thông báo Sân 4 là sân đào tạo dành riêng cho Huấn Luyện Viên, khách ngoài không thể đặt!"
        ],
        [
            "• [Mở đầu]: 'Em tên Trương Gia Thịnh, đại diện nhóm Xu Xì Po trình bày hệ thống Quản lý & Kinh doanh Sân Pickleball 50B Nguyễn Du chạy trực tiếp trên Cloud tại địa chỉ pickleball-50b-nguyen-du.onrender.com.'",
            "• [PHẦN 1 - CÁC PHÂN HỆ]: 'Hệ thống gồm 5 phân hệ hiển thị ngay trên thanh chuyển cổng phía trên: [A] Khách Hàng (/), [B] Vận Hành (/staff), [C] Huấn Luyện Viên (/coach), [D] Quản Lý (/manager) và [E] Quản Trị (/admin) tách quyền nghiêm ngặt.'",
            "• [PHẦN 3 - MÔ ĐUN CỦA EM]: 'Trên GitHub, toàn bộ code tuân theo kiến trúc MVC. Em phụ trách file khởi tạo App Factory web_demo/app.py và thư mục Controller mod_booking_Thinh điều phối 6 API đặt sân, lịch trống và check-in.'",
            "• [PHẦN 4 - DEMO BƯỚC 1]: (Mở Cổng [A]) 'Bây giờ em thao tác luồng chính Bước 1: Chọn Thành Viên VIP Đặng Thành Viên (hạng Gold -10%), vào tab 2. Đặt Sân Tùy Chỉnh, đặt Sân 1 khung 18:00 thời lượng 60 phút → Bấm đặt sân → Hệ thống trừ ví, sinh mã đơn PKB và cập nhật ngay lên Lịch Biểu Tổng Quan. Nếu khách cố tình chọn Sân 4, hệ thống lập tức chặn vì Sân 4 dành riêng cho HLV.'"
        ],
        [
            ["1", "Làm sao em chống 2 người đặt trùng 1 sân cùng khung giờ?", "Trong booking_controller.py gọi CourtBookingModel, trước khi INSERT vào bookings và booking_slots, hệ thống truy vấn bảng booking_slots kiểm tra giao thoa thời gian NOT (bs.end_time <= start OR bs.start_time >= end) với các đơn CONFIRMED/HOLDING. Nếu đếm > 0 thì trả HTTP 400 báo đã có người đặt."],
            ["2", "Khách vãng lai không có tài khoản thì phân biệt đơn bằng gì?", "Ở POST /api/bookings/guest, bảng bookings lưu booking_type='ONLINE_GUEST', lưu trực tiếp guest_name, guest_phone và sinh mã đơn duy nhất PKB-YYYYMMDD-Gxxxx cùng qr_checkin_code để khách tra cứu và check-in."],
            ["3", "Tại sao không viết hết mọi route vào app.py như trước?", "Nhóm tách bằng Flask Blueprints theo mô hình MVC để mỗi thành viên sở hữu một thư mục Controller độc lập trên GitHub, dễ phân công bảo trì và không bị xung đột code khi làm việc nhóm."],
            ["4", "Vì sao Sân 4 không cho khách vãng lai đặt trong booking_controller?", "Theo thiết kế nghiệp vụ 50B Nguyễn Du, Sân 4 là sân chuyên biệt đào tạo HLV (COACH_DEDICATED) để đảm bảo giờ dạy lớp K12 và hợp đồng B2B không bị khách lẻ đặt chen ngang."]
        ]
    )

    # -------------------------------------------------------------------------
    # MEMBER 2: VÕ THANH HOÀNG GIA
    # -------------------------------------------------------------------------
    add_member_dossier(
        "2",
        "Võ Thanh Hoàng Gia",
        "24CNTT2 • Ngày sinh: 24-09-2006",
        "web_demo/views/ (page_view.py & views/templates/index.html)",
        "Frontend Lead / Tầng View MVC & Thiết kế Giao diện 5 Portals chuẩn Benchmark",
        [
            "1. File web_demo/views/page_view.py: Khai báo Blueprint page_bp, phục vụ route gốc '/' đọc và trả về file giao diện views/templates/index.html.",
            "2. File web_demo/views/templates/index.html (~1.599 dòng): Xây dựng bằng TailwindCSS (tông màu Slate tối hiện đại + Sky Blue/Emerald/Purple/Amber/Rose phân biệt 5 Portals) kết hợp Vue 3 (reactive state, không cần reload trang khi bấm chuyển cổng hay cập nhật dữ liệu).",
            "3. Cấu trúc 6 tab chức năng trong Cổng [A] Khách Hàng:\n"
            "   - Tab 1: '1. Lịch Biểu Tổng Quan' (hiển thị ma trận 4 sân × 34 ô giờ 30 phút lấy từ /api/schedule).\n"
            "   - Tab 2: '2. Đặt Sân Tùy Chỉnh (30p/1h/1h30p)' (có computed property estimatedAmount và estimatedFinalAmount tính nhẩm giá theo giờ vàng 17h–21h, giảm 10% Gold và trừ Voucher 100k ngay trên giao diện trước khi bấm gửi API).\n"
            "   - Tab 3: '3. Bảng Giá & Giờ Vàng', Tab 4: '4. Sân Riêng HLV (Sân 4)', Tab 5: '5. Nước Uống & Thuê Vợt', Tab 6: '6. Tra Cứu Vé Check-in'.",
            "4. Cơ chế giao tiếp MVC phía Client: Khi thao tác xong một hành động (đặt sân, POS, khóa sân...), hàm Vue gọi lại loadState() và fetchSchedule() để đồng bộ ngay dữ liệu mới từ Controller xuống giao diện ở tất cả 5 Portals."
        ],
        [
            "• [PHẦN 2 - CHỨC NĂNG CỔNG A]: 'Em là Võ Thanh Hoàng Gia, phụ trách Tầng View và giao diện người dùng. Tại Cổng [A] Khách Hàng, giao diện có 6 tab chức năng rõ ràng: Lịch Biểu Tổng Quan dạng lưới 30 phút giống Playtomic/CourtReserve, Đặt Sân Tùy Chỉnh, Bảng Giá Giờ Vàng, Sân Riêng HLV, Nước Uống & Thuê Vợt, và Tra Cứu Vé Check-in.'",
            "• [NHẤN MẠNH TRẢI NGHIỆM]: 'Phía góc phải có nút chuyển nhanh giữa Khách Vãng Lai và Thành Viên VIP (Đặng Thành Viên - Gold) để minh họa sự khác biệt: VIP thấy ngay số dư ví, điểm tích lũy, tự động giảm 10% và chọn áp dụng Voucher đền bù.'",
            "• [PHẦN 3 - MÔ ĐUN VIEW]: 'Trong kiến trúc MVC trên GitHub, toàn bộ giao diện nằm gọn trong thư mục web_demo/views/ gồm page_view.py và templates/index.html. Tầng View hoàn toàn không chứa câu lệnh SQL mà chỉ nhận JSON từ 3 Controller để hiển thị.'"
        ],
        [
            ["1", "Tại sao em dùng 5 màu khác nhau cho 5 tab trên thanh Header?", "Để chống nhầm lẫn vai trò khi vận hành thực tế tại sân: Xanh dương cho Khách, Xanh lá cho Nhân viên Quầy, Tím cho HLV Sân 4, Vàng cam cho Quản lý và Đỏ hồng cảnh báo quyền kiểm toán của Admin."],
            ["2", "Ở giao diện Cổng A, khi bấm vào một ô giờ trống trên Lịch Biểu thì điều gì xảy ra?", "Hàm selectSlotFromGrid(court, timeStr) kiểm tra nếu là Sân 4 thì cảnh báo chặn ngay; nếu là Sân 1–3 thì tự động điền sẵn court_id và start_time rồi chuyển người dùng sang tab '2. Đặt Sân Tùy Chỉnh'."],
            ["3", "Giá tiền hiển thị trước khi bấm Đặt sân được tính như thế nào?", "Hàm computed estimatedAmount trong Vue 3 chia thời lượng theo từng block 30 phút (17h–21h tính 100k/block, 21h–23h tính 50k/block, giờ thường theo đơn giá sân) — khớp 100% với hàm calculate_slot_price() ở Backend để tránh sai lệch tiền."],
            ["4", "Em đã học hỏi gì từ 5 website benchmark để đưa vào giao diện này?", "Học bố cục Timeline Grid theo block giờ của CourtReserve/Playtomic, trải nghiệm đặt nhanh không cần đăng ký của Sân Đôi VN/Reclub, và tách danh mục phụ kiện/nước uống trực quan."]
        ]
    )

    # -------------------------------------------------------------------------
    # MEMBER 3: LÊ XUÂN QUỐC TỊNH
    # -------------------------------------------------------------------------
    add_member_dossier(
        "3",
        "Lê Xuân Quốc Tịnh",
        "24CNTT2 • Ngày sinh: 09-07-2006",
        "web_demo/models/ & database/",
        "Data Architect / Thiết kế CSDL 3NF (20 bảng) & Toàn bộ Tầng Model MVC",
        [
            "1. File database/schema.sql, database/seed.sql và web_demo/pickleball_demo.db: Chứa 20 bảng đạt chuẩn 3NF (roles, users, memberships, branches, courts, price_rules, bookings, booking_slots, products, staff_shifts, pos_orders, pos_order_items, classes, class_enrollments, class_attendances, freelance_coach_contracts, facility_incidents, vouchers, payment_transactions, audit_logs).",
            "2. Cấu trúc 5 file trong web_demo/models/:\n"
            "   - db_connection.py: Hàm get_db() mở kết nối SQLite (hỗ trợ biến môi trường SQLITE_DB_PATH); hàm init_db_if_needed() tự khởi tạo CSDL từ schema.sql + seed.sql nếu thiếu; hàm log_audit() ghi vết mọi thao tác quan trọng vào audit_logs.\n"
            "   - court_booking_model.py: Chứa CourtBookingModel với hàm calculate_slot_price() (tính tiền chính xác từng block 30 phút theo giờ thường, giờ vàng 17h–21h: 200k/h, giờ khuya 21h–23h: 100k/h), get_schedule_grid(), create_guest_booking(), create_member_booking(), create_walkin_booking(), checkin_booking().\n"
            "   - pos_inventory_model.py: Chứa PosInventoryModel.create_pos_order() kiểm tra tồn kho stock_quantity của từng món, tạo bản ghi pos_orders, nhiều dòng chi tiết pos_order_items và trừ tồn kho (stock_quantity - quantity).\n"
            "   - incident_voucher_model.py: Chứa IncidentVoucherModel với emergency_lock_court() (cập nhật courts.status='EMERGENCY_LOCKED', thêm biên bản vào facility_incidents và cấp voucher giảm 50% hạn 30 ngày vào bảng vouchers) và resolve_court_incident() (mở lại sân về 'ACTIVE').\n"
            "   - coach_audit_model.py: Chứa CoachAuditModel tổng hợp get_full_system_state(), complete_coach_session(), cancel_coach_slot(), trigger_database_backup()."
        ],
        [
            "• [PHẦN 3 - MÔ ĐUN MODEL & CSDL]: 'Em là Lê Xuân Quốc Tịnh, phụ trách thiết kế CSDL và toàn bộ Tầng Model trong thư mục web_demo/models/ cùng thư mục database/.'",
            "• [GIẢI THÍCH CSDL 3NF]: 'Hệ thống sử dụng SQLite với 20 bảng chuẩn hóa 3NF. Điểm quan trọng nhất là tách đơn đặt sân bookings và chi tiết từng khung giờ booking_slots (quan hệ 1-N) để kiểm tra trùng giờ chính xác từng block 30 phút, và tách pos_orders với pos_order_items để một đơn POS bán được nhiều món hàng cùng lúc.'",
            "• [GIẢI THÍCH 5 FILE MODEL]: 'Trong web_demo/models/, em chia thành 5 file rõ ràng: db_connection.py lo kết nối và ghi nhật ký audit_logs; court_booking_model.py tính tiền giờ vàng và tạo đơn; pos_inventory_model.py kiểm tra và trừ tồn kho; incident_voucher_model.py xử lý sự cố và sinh voucher; coach_audit_model.py tổng hợp dữ liệu và sao lưu.'"
        ],
        [
            ["1", "Tại sao em không gộp giờ bắt đầu và giờ kết thúc vào thẳng bảng bookings mà phải tách ra bảng booking_slots?", "Để chuẩn hóa 3NF và hỗ trợ đặt nhiều khung giờ hoặc chuyển đổi sân linh hoạt. Nhờ bảng booking_slots có court_id, booking_date, start_time, end_time riêng, câu SQL kiểm tra trùng lịch chạy nhanh và rõ ràng."],
            ["2", "Công thức tính tiền khi khách đặt vắt ngang từ 16:30 đến 17:30 xử lý thế nào?", "Hàm calculate_slot_price() chia 60 phút thành 2 block 30 phút: block 16:30–17:00 tính theo giá giờ thường (rate/2), block 17:00–17:30 rơi vào khung 17.0 <= hour < 21.0 nên tính theo giá giờ vàng (100.000đ/30p), cộng tổng rất chính xác."],
            ["3", "Khi deploy lên Cloud như Render, CSDL SQLite khởi động như thế nào?", "File pickleball_demo.db đã được đóng gói sẵn cùng mã nguồn trong web_demo/, ngoài ra db_connection.py có hàm init_db_if_needed() tự động nạp schema.sql và seed.sql nếu triển khai trên thư mục/volume trống mới hoàn toàn."],
            ["4", "Hàm log_audit() trong db_connection.py lưu những thông tin gì?", "Lưu 5 trường chính: user_id (ai làm, NULL nếu là khách vãng lai), action (tên hành động như GUEST_BOOKING, POS_ORDER, EMERGENCY_LOCK), target_table (bảng bị tác động), record_id và details mô tả chi tiết."]
        ]
    )

    # -------------------------------------------------------------------------
    # MEMBER 4: NGUYỄN QUỐC TÍN
    # -------------------------------------------------------------------------
    add_member_dossier(
        "4",
        "Nguyễn Quốc Tín",
        "24CNTT1 • Ngày sinh: 08-08-2006",
        "web_demo/controllers/mod_pos_incident_Tin/pos_incident_controller.py",
        "Business Analyst (BA) & Mô đun Bán hàng POS Quầy + Xử lý Sự cố Khẩn cấp",
        [
            "1. File web_demo/controllers/mod_pos_incident_Tin/pos_incident_controller.py: Quản lý Blueprint pos_incident_bp gồm 3 API nghiệp vụ trọng yếu tại quầy và quản lý:",
            "   - POST /api/pos/order: Nhận danh sách giỏ hàng items=[{product_id, quantity}], payment_method, gọi PosInventoryModel.create_pos_order(). Nếu bất kỳ món nào không đủ tồn kho (stock_quantity < qty), hệ thống báo lỗi HTTP 400 ngay và không trừ kho sai; nếu hợp lệ thì tạo pos_orders, pos_order_items và giảm tồn kho.",
            "   - POST /api/incidents/emergency-lock: Dành cho Nhân viên trực ca (First Responder) tại Cổng [B] khi có sự cố rách lưới, mất điện, đọng nước, rách thảm. Gọi IncidentVoucherModel.emergency_lock_court() khóa ngay trạng thái sân thành EMERGENCY_LOCKED trong 30 giây, lưu ảnh hiện trường vào facility_incidents và tự động tặng Voucher đền bù 50% (COMPENSATION-SANx-...) cho khách.",
            "   - POST /api/incidents/resolve: Chỉ xuất hiện ở Cổng [D] Quản Lý! Nhân viên quầy chỉ được khóa sân bảo vệ an toàn và chống thất thoát, tuyệt đối không tự mở lại sân để tránh gian lận cho khách chơi chui. Quản lý kiểm tra biên bản và bấm 'Nghiệm Thu & Mở Lại' để đưa sân về ACTIVE."
        ],
        [
            "• [PHẦN 2 & 3 - CHỨC NĂNG & MÔ ĐUN POS/SỰ CỐ]: 'Em là Nguyễn Quốc Tín, phụ trách phân tích nghiệp vụ và phát triển Controller mod_pos_incident_Tin xử lý 2 mảng cốt lõi ở Cổng [B] Vận Hành và Cổng [D] Quản Lý là Bán hàng POS theo giỏ đơn và Quy trình Khóa sân Sự cố.'",
            "• [PHẦN 4 - DEMO BƯỚC 2]: (Đứng tại Cổng [B] Vận Hành) 'Tiếp nối đơn vừa đặt ở Bước 1, tại danh sách đơn đặt sân em bấm Check-in để đón khách vào sân. Bên cột phải là Máy POS lên đơn bán hàng: em bấm chọn Nước suối Lavie và Thuê vợt Joola vào giỏ, bấm Xuất Hóa Đơn & Thu Tiền → Hệ thống sinh hóa đơn POS và trừ ngay số lượng tồn kho tương ứng.'",
            "• [PHẦN 4 - DEMO BƯỚC 3]: 'Giả sử lúc này Sân 3 gặp sự cố rách lưới: nhân viên bấm Báo Sự Cố & Khóa Sân → Sân 3 chuyển ngay sang màu đỏ KHÓA SỰ CỐ và hệ thống tự động cấp Voucher đền bù 50%. Em lưu ý với Thầy: tại Cổng [B] nhân viên không có nút mở lại sân; chỉ khi sang Cổng [D] Quản Lý, Quản lý mới có nút Nghiệm Thu & Mở Lại để đưa Sân 3 hoạt động bình thường.'"
        ],
        [
            ["1", "Tại sao nhân viên được quyền khóa sân nhưng không được quyền tự mở lại sân?", "Đây là cơ chế kiểm soát nội bộ (Internal Control): Khi sự cố thật xảy ra, nhân viên cần khóa trong 30 giây để khách không đặt nhầm; nhưng nếu cho tự mở lại, nhân viên xấu có thể báo sự cố giả để khóa sân rồi tự mở cho bạn bè chơi miễn phí. Vì vậy chỉ Quản lý ở Cổng [D] mới có API /api/incidents/resolve."],
            ["2", "Bán hàng POS trên web khác gì cách bán lẻ truyền thống?", "Áp dụng mô hình giỏ đơn (Cart-based POS): Một hóa đơn (pos_orders) chứa nhiều dòng hàng hóa khác nhau (pos_order_items), tự động kiểm tra stock_quantity trước khi thanh toán để tránh âm kho."],
            ["3", "Voucher đền bù sự cố sinh ra có sử dụng được ngay ở Cổng [A] không?", "Có. Voucher được ghi vào bảng vouchers gắn với user_id=6 (hạn 30 ngày, giảm 50% tối đa 200k). Ở Bước đặt sân của Thành viên VIP, khách tích chọn áp dụng Voucher sẽ được giảm thẳng vào số tiền thanh toán."],
            ["4", "Nếu khách mua số lượng vượt quá tồn kho trong bảng products thì API xử lý sao?", "PosInventoryModel.create_pos_order() duyệt từng sản phẩm trong giỏ trước khi INSERT đơn; nếu phát hiện p['stock_quantity'] < qty thì đóng kết nối và trả lỗi HTTP 400 thông báo chính xác số lượng tồn còn lại."]
        ]
    )

    # -------------------------------------------------------------------------
    # MEMBER 5: PHẠM QUỐC HƯNG
    # -------------------------------------------------------------------------
    add_member_dossier(
        "5",
        "Phạm Quốc Hưng",
        "24CNTT1 • Ngày sinh: 03-03-2006",
        "web_demo/controllers/mod_coach_admin_Hung/ & Cấu hình Cloud (wsgi.py, render.yaml, Procfile)",
        "QA-QC Lead, Mô đun HLV Sân 4 + Quản trị Admin (Least Privilege) & Triển khai Cloud Server",
        [
            "1. File web_demo/controllers/mod_coach_admin_Hung/coach_admin_controller.py: Quản lý Blueprint coach_admin_bp gồm 4 API:\n"
            "   - POST /api/coach/complete-session: Ở Cổng [C] HLV Cơ Hữu (Coach Phạm Tuấn Kiệt), xác nhận hoàn thành buổi dạy trên Sân 4 (mặc định tính thù lao 150.000đ × số giờ đứng lớp) và ghi vào audit_logs.\n"
            "   - POST /api/coach/cancel-slot: Ở Cổng [C] HLV Tự Do (Coach Hoàng - HĐ B2B), thực hiện báo hủy buổi dạy trước 24 giờ để giải phóng slot Sân 4 mà không bị phạt tiền cọc.\n"
            "   - POST /api/admin/backup: Ở Cổng [E] Quản Trị, kích hoạt sao lưu CSDL SQLite (trả về tên file backup kèm Checksum SHA-256 và lưu log kiểm toán).\n"
            "   - GET /health: Healthcheck endpoint trả về HTTP 200 {'status': 'healthy'} để Cloud Server Render giám sát tình trạng sống của web.",
            "2. Nguyên tắc Least Privilege ở Cổng [E] Admin: Giao diện Cổng [E] chỉ chứa nút Sao lưu DB, trạng thái kết nối VietQR/Zalo/OAuth và bảng Audit Logs Realtime — tuyệt đối không cho phép Admin đặt sân, check-in hay thu tiền POS.",
            "3. Hạ tầng Cloud Server kết nối GitHub: File render.yaml khai báo blueprint chạy build 'pip install -r requirements.txt' và lệnh start 'gunicorn wsgi:app --bind 0.0.0.0:$PORT'. File wsgi.py nạp Flask app từ web_demo/app.py. Mọi cập nhật push lên nhánh main GitHub đều được Render tự động deploy lại tại https://pickleball-50b-nguyen-du.onrender.com."
        ],
        [
            "• [PHẦN 2 - CHỨC NĂNG CỔNG C & E]: 'Em là Phạm Quốc Hưng, phụ trách Cổng [C] Huấn Luyện Viên, Cổng [E] Quản Trị Kỹ Thuật và phần triển khai Cloud Server trên Render. Tại Cổng [C], hệ thống tách rõ HLV Cơ Hữu dạy lớp K12 tính thù lao theo giờ và HLV Tự Do B2B có cơ chế báo hủy trước 24h không mất cọc.'",
            "• [PHẦN 3 - MÔ ĐUN & CLOUD]: 'Code phần này nằm trong mod_coach_admin_Hung/ cùng bộ file cấu hình Cloud wsgi.py, render.yaml, Procfile và endpoint /health ở thư mục gốc. Khi nhóm push code lên nhánh main của GitHub, Render tự động build bằng Gunicorn để chạy web online.'",
            "• [PHẦN 4 - DEMO BƯỚC 4 & 5]: (Chuyển sang Cổng [C]) 'Ở Bước 4, em thử bấm xác nhận hoàn thành buổi dạy trên Sân 4 hoặc báo hủy lịch B2B trước 24h.' → (Chuyển sang Cổng [E] Quản Trị) 'Cuối cùng ở Bước 5 tại Cổng [E], Thầy thấy Admin hoàn toàn không có chức năng đặt sân hay POS. Ngược lại, toàn bộ thao tác vừa rồi của Thịnh và Tín (Đặt sân, Check-in, POS, Khóa sự cố, Quản lý mở lại sân, HLV) đều hiện đầy đủ theo thời gian thực ở bảng NHẬT KÝ THAO TÁC HỆ THỐNG (AUDIT LOGS REALTIME). Em bấm Kích Hoạt Sao Lưu CSDL để khép lại toàn bộ luồng chính.'"
        ],
        [
            ["1", "Vì sao Cổng [E] Admin lại cấm không cho đặt sân hay bán hàng POS?", "Để tuân thủ nguyên tắc phân quyền tối thiểu (Least Privilege): Admin nắm quyền kỹ thuật cao nhất (DB, phân quyền, logs); nếu vừa nắm code/DB vừa trực tiếp thu tiền hay tạo đơn sẽ dễ xảy ra gian lận xóa log hoặc sửa doanh thu."],
            ["2", "Render kết nối với GitHub và chạy code Python của nhóm bằng công cụ gì?", "Nhóm dùng file render.yaml liên kết nhánh main trên GitHub và dùng Gunicorn WSGI server (lệnh gunicorn wsgi:app) thay cho Flask development server để chạy ổn định trên môi trường Production Cloud."],
            ["3", "Tại sao thỉnh thoảng mở link .onrender.com lần đầu phải đợi tầm 30–50 giây?", "Vì gói Free Web Service của Render tự động đưa container vào trạng thái ngủ (spin down) sau 15 phút không có truy cập; khi có request mới tới (hoặc Render kiểm tra /health), container mất khoảng nửa phút để khởi động lại."],
            ["4", "Nếu một chức năng bị lỗi hoặc nhóm cần sửa giao diện thì cập nhật lên Cloud mất bao lâu?", "Chỉ cần sửa code trong đúng thư mục MVC, test ở máy rồi chạy git push origin main; Render tự động nhận commit mới và cập nhật trang web sau 1–2 phút mà không đổi đường link."]
        ]
    )

    # =========================================================================
    # PHẦN III: BẢNG TỔNG HỢP LUỒNG DEMO TRỰC TIẾP & XỬ LÝ TÌNH HUỐNG
    # =========================================================================
    add_heading_1(doc, "PHẦN III. KỊCH BẢN THAO TÁC LUỒNG CHÍNH TỪ ĐẦU ĐẾN CUỐI (CHEAT SHEET KHI DEMO)")

    add_body_p(
        doc,
        "Bảng dưới đây dùng để cả nhóm nhìn nhanh khi thao tác nối tiếp trên một màn hình trình duyệt duy nhất "
        "tại đường dẫn https://pickleball-50b-nguyen-du.onrender.com:"
    )

    headers_demo = ["Bước", "Người Nói", "Cổng Trên Web", "Thao Tác Bấm Chuột Cụ Thể", "Kết Quả Hệ Thống Cần Chỉ Cho Thầy Thấy"]
    data_demo = [
        ["1", "Thịnh", "[A] Khách Hàng", "Bật 'Thành Viên VIP' → Tab '2. Đặt Sân Tùy Chỉnh' → Chọn Sân 1, 18:00 (60p) → Đặt sân. Sau đó thử chọn Sân 4.", "• Ví Gold bị trừ tiền (giảm 10%), sinh mã PKB-...\n• Tab '1. Lịch Biểu Tổng Quan' khóa ngay slot vừa đặt.\n• Chọn Sân 4 bị hệ thống chặn báo lỗi dành riêng cho HLV."],
        ["2", "Tín", "[B] Vận Hành", "Tìm mã đơn vừa đặt ở bảng Check-in → Bấm Check-in. Sau đó qua bảng 'MÁY POS' chọn Lavie + Thuê vợt → 'Xuất Hóa Đơn & Thu Tiền'.", "• Đơn chuyển sang đã Check-in.\n• Hóa đơn POS mới xuất hiện ở 'Hóa Đơn POS Vừa Bán' và tồn kho sản phẩm giảm ngay lập tức."],
        ["3", "Tín", "[B] → [D]", "Ở [B] bấm 'Báo Sự Cố & Khóa Sân' cho Sân 3 → Sang [D] Quản Lý tìm Sân 3 bấm 'Nghiệm Thu & Mở Lại'.", "• Sân 3 chuyển đỏ KHÓA SỰ CỐ, tự cấp Voucher 50%.\n• Cho Thầy thấy ở [B] không có nút mở lại sân; sang [D] Quản lý bấm nghiệm thu thì Sân 3 mới xanh trở lại."],
        ["4", "Hưng", "[C] HLV", "Mở [C] Huấn Luyện Viên → Bấm xác nhận hoàn thành ca dạy Lớp K12 (hoặc sang 'HLV Tự Do (HĐ B2B)' bấm 'Báo Hủy Buổi Dạy Ngày Mai (Trước 24h)').", "• Thông báo ghi nhận +300.000đ thù lao giờ dạy (150k/h) hoặc giải phóng slot Sân 4 không bị phạt tiền cọc."],
        ["5", "Hưng", "[E] Quản Trị", "Mở [E] Quản Trị → Cuộn xuống 'NHẬT KÝ THAO TÁC HỆ THỐNG' → Bấm 'Kích Hoạt Sao Lưu CSDL'.", "• Tất cả 4 bước vừa thao tác (MEMBER_BOOKING, STAFF_CHECKIN, POS_ORDER, EMERGENCY_LOCK, RESOLVE_INCIDENT, COACH_..., DATABASE_BACKUP) hiển thị đủ trong Audit Logs."]
    ]
    format_general_table(doc, headers_demo, data_demo, [0.5, 0.75, 1.15, 2.5, 2.8], align_center_cols=[0, 1])

    doc.save(OUT_DOCX)
    print(f"[OK] Saved team study & presentation guide to: {OUT_DOCX}")


if __name__ == "__main__":
    build_guide()
