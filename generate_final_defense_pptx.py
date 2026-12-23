"""
Tạo Slide Thuyết Trình Báo Cáo Cuối Kỳ Trực Tiếp Trên Web
Theo đúng thứ tự 4 phần: 1. Các Phân Hệ -> 2. Các Chức Năng -> 3. Các Mô Đun -> 4. Thao Tác Luồng Chính
Nhóm Xu Xì Po: Trương Gia Thịnh, Lê Xuân Quốc Tịnh, Võ Thanh Hoàng Gia, Nguyễn Quốc Tín, Phạm Quốc Hưng
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding="utf-8")

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_PPTX = os.path.join(OUTPUT_DIR, "Slide_Bao_Cao_Cuoi_Ky_Pickleball_50B_Nguyen_Du.pptx")

# Palette
NAVY = RGBColor(15, 23, 42)
SLATE = RGBColor(30, 41, 59)
TEXT_MAIN = RGBColor(15, 23, 42)
TEXT_MUTED = RGBColor(100, 116, 139)
WHITE = RGBColor(255, 255, 255)

BLUE = RGBColor(2, 132, 199)
BLUE_BG = RGBColor(240, 249, 255)
GREEN = RGBColor(16, 185, 129)
GREEN_BG = RGBColor(236, 253, 245)
PURPLE = RGBColor(139, 92, 246)
PURPLE_BG = RGBColor(245, 243, 255)
AMBER = RGBColor(217, 119, 6)
AMBER_BG = RGBColor(254, 243, 199)
RED = RGBColor(225, 29, 72)
RED_BG = RGBColor(255, 228, 230)
CARD_BG = RGBColor(248, 250, 252)
CARD_BORDER = RGBColor(203, 213, 225)


def add_header(slide, cat, title):
    tb_c = slide.shapes.add_textbox(Inches(0.7), Inches(0.28), Inches(11.9), Inches(0.3))
    tf_c = tb_c.text_frame
    tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
    p_c = tf_c.paragraphs[0]
    p_c.text = cat.upper()
    p_c.font.name = "Segoe UI"
    p_c.font.size = Pt(11)
    p_c.font.bold = True
    p_c.font.color.rgb = BLUE

    tb_t = slide.shapes.add_textbox(Inches(0.7), Inches(0.6), Inches(11.9), Inches(0.55))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Segoe UI"
    p_t.font.size = Pt(21)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY


def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    sh.fill.solid()
    sh.fill.fore_color.rgb = bg
    if border:
        sh.line.color.rgb = border
        sh.line.width = Pt(1.5)
    else:
        sh.line.fill.background()
    return sh


def add_bullets(slide, left, top, width, height, items, font_size=12, color=TEXT_MAIN, bold_prefix=True):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(5)
        if bold_prefix and ":" in item:
            prefix, rest = item.split(":", 1)
            r1 = p.add_run()
            r1.text = prefix + ":"
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = color
            r2 = p.add_run()
            r2.text = rest
            r2.font.name = "Segoe UI"
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = item
            r.font.name = "Segoe UI"
            r.font.size = Pt(font_size)
            r.font.color.rgb = color


def add_footer(slide, page_num):
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(7.08), Inches(11.9), Inches(0.28))
    p = tb.text_frame.paragraphs[0]
    p.text = f"Nhóm Xu Xì Po  •  Pickleball 50B Nguyễn Du  •  https://pickleball-50b-nguyen-du.onrender.com   |   Trang {page_num}"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED


def build_slides():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: COVER
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    badge = add_card(s1, Inches(0.85), Inches(0.7), Inches(6.8), Inches(0.42), bg=BLUE, border=None)
    p_b = badge.text_frame.paragraphs[0]
    p_b.text = "BÁO CÁO CUỐI KỲ · TRÌNH BÀY TRỰC TIẾP TRÊN ỨNG DỤNG WEB"
    p_b.alignment = PP_ALIGN.CENTER
    p_b.font.name = "Segoe UI"
    p_b.font.size = Pt(11.5)
    p_b.font.bold = True
    p_b.font.color.rgb = WHITE

    tb1 = s1.shapes.add_textbox(Inches(0.85), Inches(1.35), Inches(11.6), Inches(1.4))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "HỆ THỐNG QUẢN LÝ & KINH DOANH\nSÂN PICKLEBALL 50B NGUYỄN DU"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(34)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    p2 = tf1.add_paragraph()
    p2.space_before = Pt(10)
    p2.text = "GVHD: TS. Đặng Hùng Vĩ   •   Nhóm thực hiện: Xu Xì Po   •   Trình tự: Phân hệ → Chức năng → Mô đun → Luồng chính"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(14)
    p2.font.color.rgb = RGBColor(56, 189, 248)

    # Team card + Links card
    add_card(s1, Inches(0.85), Inches(3.25), Inches(6.3), Inches(3.35), bg=SLATE, border=RGBColor(51, 65, 85))
    add_bullets(s1, Inches(1.1), Inches(3.45), Inches(5.8), Inches(3.0), [
        "THÀNH VIÊN NHÓM XU XÌ PO (5 THÀNH VIÊN — 100%):",
        "1. Trương Gia Thịnh (24CNTT2 - 29/04/2006) [30%]: Nhóm trưởng, Đặt sân & Check-in",
        "2. Lê Xuân Quốc Tịnh (24CNTT2 - 09/07/2006) [20%]: Tầng Model & CSDL 3NF",
        "3. Võ Thanh Hoàng Gia (24CNTT2 - 24/09/2006) [20%]: Tầng View & UI/UX 5 Portals",
        "4. Nguyễn Quốc Tín (24CNTT1 - 08/08/2006) [20%]: Nghiệp vụ POS & Khóa Sự cố",
        "5. Phạm Quốc Hưng (24CNTT1 - 03/03/2006) [10%]: HLV Sân 4, Admin & Cloud DevOps",
    ], font_size=12, color=WHITE)

    add_card(s1, Inches(7.45), Inches(3.25), Inches(5.0), Inches(3.35), bg=RGBColor(12, 74, 110), border=BLUE)
    add_bullets(s1, Inches(7.7), Inches(3.45), Inches(4.5), Inches(3.0), [
        "LIÊN KẾT TRUY CẬP TRỰC TIẾP:",
        "Web Cloud (Render): https://pickleball-50b-nguyen-du.onrender.com",
        "GitHub MVC Repo: https://github.com/tspray2904/Nh-m-Xu-X-Po",
        "Kiến trúc Code: MVC (Model - View - Controller Blueprints)",
        "Cơ sở dữ liệu: SQLite 20 bảng chuẩn hóa 3NF (tự khởi tạo)",
        "Healthcheck API: /health (HTTP 200 OK)",
    ], font_size=12, color=WHITE)

    # =========================================================================
    # SLIDE 2: ROADMAP 4 PHẦN TRÌNH BÀY
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "CẤU TRÚC BUỔI BÁO CÁO CUỐI KỲ", "TRÌNH TỰ BÁO CÁO 4 PHẦN TRỰC TIẾP TRÊN ỨNG DỤNG WEB")

    steps_info = [
        ("1. CÁC PHÂN HỆ", BLUE, BLUE_BG, "Thanh chuyển 5 Portals trên Web",
         ["• [A] Khách Hàng (/)", "• [B] Vận Hành (/staff)", "• [C] Huấn Luyện Viên (/coach)", "• [D] Quản Lý (/manager)", "• [E] Quản Trị (/admin)"]),
        ("2. CÁC CHỨC NĂNG", GREEN, GREEN_BG, "Menu con & Tác vụ trên từng Portal",
         ["• Cổng A: 6 tab đặt sân, bảng giá, QR", "• Cổng B: Lịch 4 sân, Check-in, POS, Sự cố", "• Cổng C: Lịch Sân 4 Cơ hữu & B2B", "• Cổng D: KPI & Nghiệm thu mở sân", "• Cổng E: Least Privilege & Audit Logs"]),
        ("3. CÁC MÔ ĐUN", PURPLE, PURPLE_BG, "Kiến trúc MVC & GitHub 5 thành viên",
         ["• Model: web_demo/models/ (Tịnh)", "• View: web_demo/views/ (Gia)", "• Controller 1: mod_booking_Thinh (Thịnh)", "• Controller 2: mod_pos_incident_Tin (Tín)", "• Controller 3: mod_coach_admin_Hung (Hưng)"]),
        ("4. LUỒNG CHÍNH", AMBER, AMBER_BG, "Thao tác Demo Live trên Cloud Render",
         ["• B1: Khách đặt sân online [A]", "• B2: Quầy Check-in & bán POS [B]", "• B3: Khóa sự cố [B] → Mở lại [D]", "• B4: HLV xác nhận/hủy lịch [C]", "• B5: Audit Logs & Backup DB [E]"]),
    ]

    for i, (st_title, col, bg_c, sub, pts) in enumerate(steps_info):
        left = Inches(0.7 + i * 3.05)
        add_card(s2, left, Inches(1.5), Inches(2.85), Inches(5.2), bg=bg_c, border=col)
        hdr = add_card(s2, left + Inches(0.15), Inches(1.68), Inches(2.55), Inches(0.55), bg=col, border=None)
        p = hdr.text_frame.paragraphs[0]
        p.text = st_title
        p.alignment = PP_ALIGN.CENTER
        p.font.name = "Segoe UI"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE

        tb_sub = s2.shapes.add_textbox(left + Inches(0.15), Inches(2.35), Inches(2.55), Inches(0.55))
        tf_s = tb_sub.text_frame
        tf_s.word_wrap = True
        ps = tf_s.paragraphs[0]
        ps.text = sub
        ps.alignment = PP_ALIGN.CENTER
        ps.font.name = "Segoe UI"
        ps.font.size = Pt(11)
        ps.font.bold = True
        ps.font.color.rgb = col

        add_bullets(s2, left + Inches(0.15), Inches(3.0), Inches(2.55), Inches(3.5), pts, font_size=11.5, bold_prefix=False)
    add_footer(s2, 2)

    # =========================================================================
    # SLIDE 3: PHẦN 1 - CÁC PHÂN HỆ (5 PORTALS)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "PHẦN 1 · CÁC PHÂN HỆ TRÊN WEB", "5 PHÂN HỆ NGƯỜI DÙNG (5 PORTALS) TÁCH QUYỀN RBAC LEAST PRIVILEGE")

    portals = [
        ("[A] KHÁCH HÀNG (/)", BLUE, BLUE_BG, "Khách Vãng Lai & Thành Viên VIP",
         "• Tự tra cứu ma trận sân trống 30 phút, đặt sân nhanh không cần tạo tài khoản (Guest) hoặc trừ Ví Gold (-10% + Voucher).\n• Chặn tuyệt đối khách lẻ đặt vào Sân 4 của HLV."),
        ("[B] VẬN HÀNH (/staff)", GREEN, GREEN_BG, "Nhân Viên Trực Ca & Thu Ngân POS",
         "• Theo dõi trạng thái 4 sân thời gian thực, đặt hộ khách Walk-in, quét QR Check-in.\n• Bán hàng POS theo giỏ đơn trừ tồn kho và bấm Khóa Khẩn Cấp khi gặp sự cố."),
        ("[C] HUẤN LUYỆN VIÊN (/coach)", PURPLE, PURPLE_BG, "HLV Cơ Hữu (Lớp K12) & Tự Do (B2B)",
         "• Điều phối độc quyền trên Sân 4 (COACH_DEDICATED).\n• Chốt hoàn thành buổi dạy tính thù lao 150k/h hoặc báo hủy lịch B2B trước 24h không phạt cọc."),
        ("[D] QUẢN LÝ (/manager)", AMBER, AMBER_BG, "Chủ Sân / Giám Đốc Điều Hành",
         "• Giám sát doanh thu, tỷ lệ lấp đầy giờ vàng (78.5%), theo dõi lịch Sân 4.\n• Thẩm quyền duy nhất bấm 'Nghiệm Thu & Mở Lại' sân sau sửa chữa sự cố."),
        ("[E] QUẢN TRỊ (/admin)", RED, RED_BG, "Admin Kỹ Thuật (Least Privilege)",
         "• CẤM đặt sân, check-in hay thu ngân POS để tránh gian lận nội bộ.\n• Theo dõi cổng ngoại vi (VietQR, Zalo), kích hoạt Sao lưu DB và kiểm toán Audit Logs."),
    ]
    for idx, (ptitle, col, bgc, role_txt, desc) in enumerate(portals):
        top = Inches(1.38 + idx * 1.1)
        add_card(s3, Inches(0.7), top, Inches(11.9), Inches(0.98), bg=bgc, border=col)
        badge = add_card(s3, Inches(0.85), top + Inches(0.15), Inches(2.9), Inches(0.68), bg=col, border=None)
        pb = badge.text_frame.paragraphs[0]
        pb.text = ptitle
        pb.alignment = PP_ALIGN.CENTER
        pb.font.name = "Segoe UI"
        pb.font.size = Pt(12.5)
        pb.font.bold = True
        pb.font.color.rgb = WHITE

        tb = s3.shapes.add_textbox(Inches(3.95), top + Inches(0.08), Inches(8.45), Inches(0.85))
        tf = tb.text_frame
        tf.word_wrap = True
        p_r = tf.paragraphs[0]
        p_r.text = role_txt
        p_r.font.name = "Segoe UI"
        p_r.font.size = Pt(12)
        p_r.font.bold = True
        p_r.font.color.rgb = col

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = TEXT_MAIN
    add_footer(s3, 3)

    # =========================================================================
    # SLIDE 4: PHẦN 2 - CÁC CHỨC NĂNG (CỔNG A & B)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "PHẦN 2 · CÁC CHỨC NĂNG CHI TIẾT (1/2)", "CHỨC NĂNG TRÊN GIAO DIỆN CỔNG [A] KHÁCH HÀNG & CỔNG [B] VẬN HÀNH")

    add_card(s4, Inches(0.7), Inches(1.4), Inches(5.8), Inches(5.4), bg=BLUE_BG, border=BLUE)
    add_bullets(s4, Inches(0.95), Inches(1.6), Inches(5.3), Inches(5.0), [
        "CỔNG [A] KHÁCH HÀNG — 6 TAB CHỨC NĂNG:",
        "• 1. Lịch Biểu Tổng Quan: Lưới trực quan 4 sân × 34 block 30 phút (06:00–22:30), phân màu Trống / Đã đặt / Sân HLV / Khóa sự cố.",
        "• 2. Đặt Sân Tùy Chỉnh (30p/1h/1h30p): Chọn sân, giờ bắt đầu, thời lượng; tự tính giá giờ vàng (17h–21h: 200k/h) & giờ khuya (21h–23h: 100k/h).",
        "• Chuyển chế độ Guest vs VIP: Khách vãng lai nhập Tên + SĐT sinh VietQR; Thành viên Gold giảm 10% + áp Voucher -100k trừ thẳng vào Ví.",
        "• 3. Bảng Giá & Giờ Vàng: Niêm yết công khai đơn giá theo khung giờ.",
        "• 4. Sân Riêng HLV (Sân 4): Hiển thị lịch đào tạo, khóa thao tác đặt lẻ.",
        "• 5. Nước Uống & Thuê Vợt: Xem danh mục & tồn kho thực tế từ CSDL.",
        "• 6. Tra Cứu Vé Check-in: Hiển thị mã đơn PKB-... và mã QR vào sân.",
    ], font_size=11.5)

    add_card(s4, Inches(6.8), Inches(1.4), Inches(5.8), Inches(5.4), bg=GREEN_BG, border=GREEN)
    add_bullets(s4, Inches(7.05), Inches(1.6), Inches(5.3), Inches(5.0), [
        "CỔNG [B] VẬN HÀNH CA — 4 NHÓM NGHIỆP VỤ:",
        "• Trạng Thái 4 Sân Hiện Tại: Theo dõi trạng thái ACTIVE / EMERGENCY_LOCKED; bấm 'Khóa sự cố' trên từng sân trong 30 giây.",
        "• Báo Sự Cố & Khóa Sân (Modal): Chọn loại sự cố (Đứt lưới, Mất điện, Đọng nước, Rách thảm) + ảnh hiện trường → Tự động cấp Voucher 50% cho khách.",
        "• Danh Sách Đơn Đặt & Check-in Đón Khách: Kiểm tra loại đơn (Online Guest/Member/Walk-in), bấm Check-in hoàn tất vào sân.",
        "• Đặt Hộ Khách Walk-in: Tạo đơn tại quầy cho khách đến trực tiếp.",
        "• Máy POS Lên Đơn Bán Hàng: Chọn nước Lavie/Revive, bóng Franklin, thuê vợt Joola vào giỏ đơn → Chỉnh số lượng → Xuất hóa đơn & trừ tồn kho tự động.",
    ], font_size=11.5)
    add_footer(s4, 4)

    # =========================================================================
    # SLIDE 5: PHẦN 2 - CÁC CHỨC NĂNG (CỔNG C, D, E)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "PHẦN 2 · CÁC CHỨC NĂNG CHI TIẾT (2/2)", "CHỨC NĂNG TRÊN CỔNG [C] HLV, [D] QUẢN LÝ & [E] QUẢN TRỊ")

    cols3 = [
        ("CỔNG [C] HUẤN LUYỆN VIÊN", PURPLE, PURPLE_BG, [
            "• Sân Đào Tạo Riêng SÂN 4: Khóa lịch cố định, cấm khách lẻ đặt đè.",
            "• Chế độ HLV Cơ Hữu (Lớp K12): Xem thẻ ca dạy trong ngày (Coach Phạm Tuấn Kiệt), bấm xác nhận hoàn thành buổi dạy → Cộng thù lao 150.000đ/giờ.",
            "• Chế độ HLV Tự Do (HĐ B2B): Xem hợp đồng thuê cố định (Coach Hoàng Minh), bấm 'Báo Hủy Buổi Dạy Ngày Mai (Trước 24h)' để giải phóng Sân 4 không phạt cọc.",
        ]),
        ("CỔNG [D] QUẢN LÝ CƠ SỞ", AMBER, AMBER_BG, [
            "• Dashboard KPI Kinh Doanh: Doanh thu tạm tính hôm nay, Tỷ lệ lấp đầy (78.5%), Số lượt đặt sân, Số sự cố đang chờ xử lý.",
            "• Giám sát Lịch Hoạt Động Sân 4: Theo dõi toàn bộ ca dạy của HLV cơ hữu và đối tác B2B.",
            "• Nghiệm Thu Sự Cố & Mở Lại Sân: Kiểm tra biên bản nhân viên báo cáo; chỉ Quản lý mới có nút 'Nghiệm Thu & Mở Lại' chuyển sân về ACTIVE.",
        ]),
        ("CỔNG [E] QUẢN TRỊ KỸ THUẬT", RED, RED_BG, [
            "• Tuân thủ Least Privilege: Giao diện hoàn toàn không có form đặt sân hay bán hàng POS.",
            "• Cổng Tích Hợp Ngoại Vi: Giám sát kết nối VietQR Pro, Zalo ZNS OTP, Google OAuth.",
            "• Kích Hoạt Sao Lưu CSDL: Chạy sao lưu tệp SQLite kèm Checksum SHA-256.",
            "• Nhật Ký Audit Logs Realtime: Theo dõi 25 bản ghi mới nhất (Thời gian, Người làm, Hành động, Bảng #ID, Chi tiết).",
        ]),
    ]
    for i, (t, c, bgc, items) in enumerate(cols3):
        left = Inches(0.7 + i * 4.05)
        add_card(s5, left, Inches(1.45), Inches(3.85), Inches(5.3), bg=bgc, border=c)
        bar = add_card(s5, left + Inches(0.15), Inches(1.62), Inches(3.55), Inches(0.5), bg=c, border=None)
        pb = bar.text_frame.paragraphs[0]
        pb.text = t
        pb.alignment = PP_ALIGN.CENTER
        pb.font.name = "Segoe UI"
        pb.font.size = Pt(12.5)
        pb.font.bold = True
        pb.font.color.rgb = WHITE
        add_bullets(s5, left + Inches(0.18), Inches(2.28), Inches(3.48), Inches(4.3), items, font_size=11.5)
    add_footer(s5, 5)

    # =========================================================================
    # SLIDE 6: PHẦN 3 - CÁC MÔ ĐUN (KIẾN TRÚC MVC & THƯ MỤC GITHUB)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "PHẦN 3 · CÁC MÔ ĐUN HỆ THỐNG (1/3)", "TỔ CHỨC MÃ NGUỒN CHUẨN MVC & PHÂN CHIA THƯ MỤC 5 THÀNH VIÊN TRÊN GITHUB")

    # Left: MVC 3-layer explanation
    add_card(s6, Inches(0.7), Inches(1.4), Inches(5.3), Inches(5.35), bg=CARD_BG, border=CARD_BORDER)
    add_bullets(s6, Inches(0.95), Inches(1.6), Inches(4.8), Inches(4.95), [
        "NGUYÊN LÝ VẬN HÀNH MVC TRONG ỨNG DỤNG:",
        "• 1. Tầng VIEW (web_demo/views/ — Võ Thanh Hoàng Gia): Render giao diện HTML/Vue3 5 Portals tại '/', gửi yêu cầu HTTP Fetch tới các API.",
        "• 2. Tầng CONTROLLER (web_demo/controllers/ — 3 Blueprints): Tiếp nhận Request, kiểm tra tham số đầu vào và gọi đúng Model xử lý (đăng ký tập trung trong web_demo/app.py).",
        "• 3. Tầng MODEL (web_demo/models/ — Lê Xuân Quốc Tịnh): Thực thi logic tính tiền block 30p, kiểm tra trùng lịch, trừ tồn kho, khóa sân, ghi audit_logs vào SQLite.",
        "• Kho GitHub: github.com/tspray2904/Nh-m-Xu-X-Po",
    ], font_size=11.5)

    # Right: 5-member module matrix
    rows = [
        ("Thịnh (24CNTT2)", "mod_booking_Thinh/ & app.py", "GET /api/state, /api/schedule • POST /guest, /member, /walkin, /checkin", BLUE, BLUE_BG),
        ("Tịnh (24CNTT2)", "web_demo/models/ & database/", "db_connection, court_booking_model, pos_inventory_model, incident_voucher_model, coach_audit_model", GREEN, GREEN_BG),
        ("Gia (24CNTT2)", "web_demo/views/", "page_view.py, views/templates/index.html (Giao diện 5 Portals)", PURPLE, PURPLE_BG),
        ("Tín (24CNTT1)", "mod_pos_incident_Tin/", "POST /api/pos/order • POST /api/incidents/emergency-lock, /resolve", AMBER, AMBER_BG),
        ("Hưng (24CNTT1)", "mod_coach_admin_Hung/ & Cloud", "POST /api/coach/*, /api/admin/backup, GET /health, wsgi.py, render.yaml", RED, RED_BG),
    ]
    for i, (mem, folder, desc, c, bgc) in enumerate(rows):
        top = Inches(1.4 + i * 1.09)
        add_card(s6, Inches(6.25), top, Inches(6.35), Inches(0.96), bg=bgc, border=c)
        tb = s6.shapes.add_textbox(Inches(6.42), top + Inches(0.08), Inches(6.05), Inches(0.82))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = f"{mem}   →   Thư mục: {folder}"
        p1.font.name = "Segoe UI"
        p1.font.size = Pt(11.5)
        p1.font.bold = True
        p1.font.color.rgb = c
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_MAIN
    add_footer(s6, 6)

    # =========================================================================
    # SLIDE 7: PHẦN 3 - CƠ SỞ DỮ LIỆU & SƠ ĐỒ ERD
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "PHẦN 3 · CÁC MÔ ĐUN HỆ THỐNG (2/3)", "MÔ HÌNH CƠ SỞ DỮ LIỆU QUAN HỆ 3NF (20 BẢNG) & SƠ ĐỒ ERD")

    erd_path = os.path.join(OUTPUT_DIR, "erd_diagram.png")
    if os.path.exists(erd_path):
        s7.shapes.add_picture(erd_path, Inches(0.7), Inches(1.35), width=Inches(8.1))

    add_card(s7, Inches(9.0), Inches(1.35), Inches(3.6), Inches(5.45), bg=CARD_BG, border=BLUE)
    add_bullets(s7, Inches(9.2), Inches(1.55), Inches(3.25), Inches(5.1), [
        "CÁC BẢNG TRỌNG TÂM TRONG CSDL:",
        "• Người dùng: roles, users, memberships (ví & điểm VIP).",
        "• Sân & Giá: branches, courts, price_rules (giờ thường / vàng / khuya).",
        "• Đặt sân: bookings, booking_slots (chống đặt trùng block 30p).",
        "• Bán lẻ POS: products, staff_shifts, pos_orders, pos_order_items.",
        "• Sự cố & Đền bù: facility_incidents, vouchers.",
        "• Đào tạo Sân 4: classes, class_enrollments, freelance_coach_contracts.",
        "• Kiểm toán: audit_logs, payment_transactions.",
    ], font_size=11)
    add_footer(s7, 7)

    # =========================================================================
    # SLIDE 8: PHẦN 3 - CLOUD SERVER & ĐỒNG BỘ CSDL
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "PHẦN 3 · CÁC MÔ ĐUN HỆ THỐNG (3/3)", "HẠ TẦNG CLOUD SERVER KẾT NỐI GITHUB (AUTO-DEPLOY RENDER)")

    chain = [
        ("1. CODE LOCAL & GITHUB", BLUE, BLUE_BG, "https://github.com/tspray2904/Nh-m-Xu-X-Po",
         ["• Đóng gói toàn bộ tầng MVC + file pickleball_demo.db.", "• Push commit lên nhánh main."]),
        ("2. RENDER BLUEPRINT", GREEN, GREEN_BG, "render.yaml • Procfile • wsgi.py",
         ["• Tự bắt sự kiện push từ GitHub.", "• Cài Flask + Gunicorn (requirements.txt).", "• Chạy gunicorn wsgi:app trên 0.0.0.0:$PORT."]),
        ("3. WEB CLOUD ONLINE", PURPLE, PURPLE_BG, "https://pickleball-50b-nguyen-du.onrender.com",
         ["• Phục vụ 5 Portals trực tuyến 24/7.", "• Healthcheck /health trả HTTP 200.", "• init_db_if_needed() tự đảm bảo CSDL SQLite sẵn sàng."]),
    ]
    for i, (t, c, bgc, sub, pts) in enumerate(chain):
        left = Inches(0.7 + i * 4.05)
        add_card(s8, left, Inches(1.5), Inches(3.8), Inches(4.1), bg=bgc, border=c)
        hdr = add_card(s8, left + Inches(0.15), Inches(1.68), Inches(3.5), Inches(0.5), bg=c, border=None)
        ph = hdr.text_frame.paragraphs[0]
        ph.text = t
        ph.alignment = PP_ALIGN.CENTER
        ph.font.name = "Segoe UI"
        ph.font.size = Pt(13)
        ph.font.bold = True
        ph.font.color.rgb = WHITE

        tb_s = s8.shapes.add_textbox(left + Inches(0.15), Inches(2.3), Inches(3.5), Inches(0.55))
        tb_s.text_frame.word_wrap = True
        ps = tb_s.text_frame.paragraphs[0]
        ps.text = sub
        ps.alignment = PP_ALIGN.CENTER
        ps.font.name = "Segoe UI"
        ps.font.size = Pt(10.5)
        ps.font.bold = True
        ps.font.color.rgb = c

        add_bullets(s8, left + Inches(0.2), Inches(2.95), Inches(3.4), Inches(2.4), pts, font_size=11.5, bold_prefix=False)

    add_card(s8, Inches(0.7), Inches(5.85), Inches(11.9), Inches(0.95), bg=AMBER_BG, border=AMBER)
    add_bullets(s8, Inches(0.95), Inches(5.98), Inches(11.4), Inches(0.75), [
        "LƯU Ý VẬN HÀNH CLOUD: Khi nhóm sửa code hoặc cập nhật tính năng, chỉ cần git push origin main → Render tự động build và cập nhật lên đúng đường link cũ sau 1–2 phút. Trước giờ bảo vệ mở sẵn link 1 lần để đánh thức server Free.",
    ], font_size=11.5)
    add_footer(s8, 8)

    # =========================================================================
    # SLIDE 9: PHẦN 4 - SƠ ĐỒ LUỒNG CÔNG VIỆC TỔNG THỂ
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "PHẦN 4 · THAO TÁC LUỒNG CHÍNH (1/2)", "SƠ ĐỒ LUỒNG CÔNG VIỆC KHÉP KÍN KẾT NỐI MÔ ĐUN & BẢNG CSDL")

    wf_path = os.path.join(OUTPUT_DIR, "diagram_workflow_lecture_style.png")
    if os.path.exists(wf_path):
        s9.shapes.add_picture(wf_path, Inches(0.75), Inches(1.25), width=Inches(11.8))
    add_footer(s9, 9)

    # =========================================================================
    # SLIDE 10: PHẦN 4 - KỊCH BẢN THAO TÁC DEMO TRỰC TIẾP 5 BƯỚC
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "PHẦN 4 · THAO TÁC LUỒNG CHÍNH (2/2)", "5 BƯỚC THAO TÁC DEMO TRỰC TIẾP TRÊN WEB CLOUD KHI BẢO VỆ")

    demo_steps = [
        ("BƯỚC 1 • ĐẶT SÂN ONLINE [A]", BLUE, BLUE_BG,
         "Vào [A] Khách Hàng → Tab '2. Đặt Sân Tùy Chỉnh' → Chọn Sân 1, khung 18:00 (60p) → Thử cả 'Khách Vãng Lai' & 'Thành Viên VIP' → Xác nhận đặt → Xem vé QR & Lưới lịch đổi màu. (Thử bấm Sân 4 để thấy hệ thống chặn khách lẻ)."),
        ("BƯỚC 2 • CHECK-IN & BÁN POS [B]", GREEN, GREEN_BG,
         "Vào [B] Vận Hành → Thấy đơn PKB-... vừa đặt ở bảng Check-in → Bấm Check-in đón khách. Qua cột phải 'MÁY POS LÊN ĐƠN BÁN HÀNG' → Chọn nước + thuê vợt → Bấm 'Xuất Hóa Đơn & Thu Tiền' → Tồn kho giảm ngay."),
        ("BƯỚC 3 • KHÓA SỰ CỐ [B] → MỞ LẠI [D]", RED, RED_BG,
         "Ở [B] Vận Hành → Bấm 'Báo Sự Cố & Khóa Sân' (Sân 3) → Sân 3 chuyển đỏ KHÓA SỰ CỐ, tự cấp Voucher 50%. Nhân viên không có quyền tự mở lại → Sang [D] Quản Lý → Bấm 'Nghiệm Thu & Mở Lại' → Sân 3 xanh trở lại."),
        ("BƯỚC 4 • ĐIỀU PHỐI HLV SÂN 4 [C]", PURPLE, PURPLE_BG,
         "Vào [C] Huấn Luyện Viên → Xem lịch Lớp K12 trên Sân 4 → Bấm hoàn thành ca dạy (+150k/h) hoặc chuyển sang 'HLV Tự Do (HĐ B2B)' bấm 'Báo Hủy Buổi Dạy Ngày Mai (Trước 24h)' để giải phóng Sân 4."),
        ("BƯỚC 5 • KIỂM TOÁN AUDIT & BACKUP [E]", NAVY, CARD_BG,
         "Kết thúc tại [E] Quản Trị → Chỉ rõ Admin KHÔNG có nút đặt sân/POS → Xem bảng 'NHẬT KÝ THAO TÁC HỆ THỐNG (AUDIT LOGS REALTIME)' hiển thị đủ 4 bước vừa bấm → Bấm 'Kích Hoạt Sao Lưu CSDL'."),
    ]
    for i, (st, c, bgc, detail) in enumerate(demo_steps):
        top = Inches(1.38 + i * 1.1)
        add_card(s10, Inches(0.7), top, Inches(11.9), Inches(0.98), bg=bgc, border=c)
        b = add_card(s10, Inches(0.85), top + Inches(0.15), Inches(3.25), Inches(0.68), bg=c, border=None)
        pb = b.text_frame.paragraphs[0]
        pb.text = st
        pb.alignment = PP_ALIGN.CENTER
        pb.font.name = "Segoe UI"
        pb.font.size = Pt(11.5)
        pb.font.bold = True
        pb.font.color.rgb = WHITE

        tb = s10.shapes.add_textbox(Inches(4.3), top + Inches(0.12), Inches(8.1), Inches(0.78))
        tb.text_frame.word_wrap = True
        pd = tb.text_frame.paragraphs[0]
        pd.text = detail
        pd.font.name = "Segoe UI"
        pd.font.size = Pt(10.8)
        pd.font.color.rgb = TEXT_MAIN
    add_footer(s10, 10)

    # =========================================================================
    # SLIDE 11: PHÂN CÔNG THUYẾT TRÌNH 5 THÀNH VIÊN
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "ĐIỀU PHỐI NHÓM BẢO VỆ", "PHÂN CÔNG THUYẾT TRÌNH CHO 5 THÀNH VIÊN NHÓM XU XÌ PO (~12 PHÚT)")

    speakers = [
        ("1. TRƯƠNG GIA THỊNH (24CNTT2 - 30%)", "~2.5 phút", "Mở đầu + Phần 1 (5 Phân hệ) + Mô đun Booking & App Factory",
         "Giới thiệu bài toán 50B Nguyễn Du, điểm qua 5 Portals trên web, trình bày mod_booking_Thinh & Demo Bước 1 (Đặt sân + Sân 4 chặn khách lẻ).", BLUE, BLUE_BG),
        ("2. VÕ THANH HOÀNG GIA (24CNTT2 - 20%)", "~2.0 phút", "Phần 2 (Chức năng Cổng A & Giao diện 5 Portals) + Tầng View",
         "Trình bày 6 tab chức năng Cổng [A], lưới 30 phút đổi màu realtime, thiết kế Responsive Vue3/Tailwind tại web_demo/views/.", PURPLE, PURPLE_BG),
        ("3. LÊ XUÂN QUỐC TỊNH (24CNTT2 - 20%)", "~2.5 phút", "Phần 3 (Tầng Model & CSDL 20 bảng 3NF)",
         "Giải thích 5 file trong web_demo/models/, cấu trúc bảng bookings, booking_slots, products, audit_logs và cơ chế tính tiền + chống trùng slot.", GREEN, GREEN_BG),
        ("4. NGUYỄN QUỐC TÍN (24CNTT1 - 20%)", "~2.5 phút", "Phần 2 & 4 (Cổng B & D: POS, Sự cố Khẩn cấp & Nghiệm thu)",
         "Trình bày mod_pos_incident_Tin và thao tác trực tiếp Bước 2 & Bước 3 (Check-in, bán POS trừ tồn kho, Khóa sân 30s → Quản lý mở lại).", AMBER, AMBER_BG),
        ("5. PHẠM QUỐC HƯNG (24CNTT1 - 10%)", "~2.5 phút", "Phần 2, 3 & 4 (Cổng C & E: HLV Sân 4, Admin, Cloud & Audit)",
         "Trình bày mod_coach_admin_Hung + cấu hình Render Cloud, thao tác Bước 4 (HLV Sân 4) & Bước 5 (Audit Logs Realtime + Backup DB) và kết luận.", RED, RED_BG),
    ]
    for i, (name, dur, topic, detail, c, bgc) in enumerate(speakers):
        top = Inches(1.38 + i * 1.1)
        add_card(s11, Inches(0.7), top, Inches(11.9), Inches(0.98), bg=bgc, border=c)
        b = add_card(s11, Inches(0.85), top + Inches(0.14), Inches(3.2), Inches(0.7), bg=c, border=None)
        pb = b.text_frame.paragraphs[0]
        pb.text = f"{name}\n({dur})"
        pb.alignment = PP_ALIGN.CENTER
        pb.font.name = "Segoe UI"
        pb.font.size = Pt(11)
        pb.font.bold = True
        pb.font.color.rgb = WHITE

        tb = s11.shapes.add_textbox(Inches(4.25), top + Inches(0.1), Inches(8.15), Inches(0.8))
        tb.text_frame.word_wrap = True
        pt = tb.text_frame.paragraphs[0]
        pt.text = topic
        pt.font.name = "Segoe UI"
        pt.font.size = Pt(11.5)
        pt.font.bold = True
        pt.font.color.rgb = c
        pd = tb.text_frame.add_paragraph()
        pd.text = detail
        pd.font.name = "Segoe UI"
        pd.font.size = Pt(10.5)
        pd.font.color.rgb = TEXT_MAIN
    add_footer(s11, 11)

    # =========================================================================
    # SLIDE 12: THANK YOU / Q&A
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    bg12 = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg12.fill.solid()
    bg12.fill.fore_color.rgb = NAVY
    bg12.line.fill.background()

    tb12 = s12.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(3.8))
    tf12 = tb12.text_frame
    tf12.word_wrap = True
    p_end = tf12.paragraphs[0]
    p_end.text = "TRÂN TRỌNG CẢM ƠN THẦY ĐẶNG HÙNG VĨ\nVÀ HỘI ĐỒNG ĐÃ LẮNG NGHE!"
    p_end.alignment = PP_ALIGN.CENTER
    p_end.font.name = "Segoe UI"
    p_end.font.size = Pt(30)
    p_end.font.bold = True
    p_end.font.color.rgb = WHITE

    p_sub = tf12.add_paragraph()
    p_sub.space_before = Pt(22)
    p_sub.text = "Nhóm Xu Xì Po: Trương Gia Thịnh • Lê Xuân Quốc Tịnh • Võ Thanh Hoàng Gia • Nguyễn Quốc Tín • Phạm Quốc Hưng"
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.font.name = "Segoe UI"
    p_sub.font.size = Pt(14)
    p_sub.font.color.rgb = RGBColor(56, 189, 248)

    p_lnk = tf12.add_paragraph()
    p_lnk.space_before = Pt(24)
    p_lnk.text = "Web Live: https://pickleball-50b-nguyen-du.onrender.com\nGitHub: https://github.com/tspray2904/Nh-m-Xu-X-Po"
    p_lnk.alignment = PP_ALIGN.CENTER
    p_lnk.font.name = "Segoe UI"
    p_lnk.font.size = Pt(14)
    p_lnk.font.bold = True
    p_lnk.font.color.rgb = RGBColor(52, 211, 153)

    prs.save(OUT_PPTX)
    print(f"[OK] Saved final defense slide deck to: {OUT_PPTX}")


if __name__ == "__main__":
    build_slides()
