import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
PPTX_PATH = os.path.join(OUTPUT_DIR, "Quan_Ly_San_Pickleball_Updated.pptx")

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    NAVY = RGBColor(15, 23, 42)
    SLATE = RGBColor(30, 41, 59)
    TEXT_MAIN = RGBColor(15, 23, 42)
    TEXT_MUTED = RGBColor(100, 116, 139)
    TEXT_WHITE = RGBColor(255, 255, 255)
    
    PRIMARY = RGBColor(2, 132, 199)
    PRIMARY_LIGHT = RGBColor(240, 249, 255)
    
    ACCENT_GREEN = RGBColor(16, 185, 129)
    ACCENT_GREEN_BG = RGBColor(236, 253, 245)
    
    CARD_BG = RGBColor(248, 250, 252)
    CARD_BORDER = RGBColor(226, 232, 240)
    
    TAG_ORANGE = RGBColor(217, 119, 6)
    TAG_ORANGE_BG = RGBColor(254, 243, 199)
    
    TAG_RED = RGBColor(225, 29, 72)
    TAG_RED_BG = RGBColor(255, 228, 230)
    
    PURPLE = RGBColor(139, 92, 246)
    PURPLE_BG = RGBColor(245, 243, 255)

    def add_header(slide, title_text, category_text="QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU"):
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(11.7), Inches(0.35))
        tf_c = cat_box.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
        p_c = tf_c.paragraphs[0]
        p_c.text = category_text.upper()
        p_c.font.size = Pt(11)
        p_c.font.bold = True
        p_c.font.color.rgb = PRIMARY
        p_c.font.name = "Segoe UI"

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.7), Inches(0.65))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(20)
        p_t.font.bold = True
        p_t.font.color.rgb = NAVY
        p_t.font.name = "Segoe UI"

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1.5)
        else:
            shape.line.fill.background()
        return shape

    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = NAVY
    bg1.line.fill.background()

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.9), Inches(6.6), Inches(0.42))
    badge.fill.solid()
    badge.fill.fore_color.rgb = PRIMARY
    badge.line.fill.background()
    p_b = badge.text_frame.paragraphs[0]
    p_b.text = "★ BẢN THIẾT KẾ ĐÃ CHUẨN HÓA & ĐÁP ỨNG ĐẦY ĐỦ YÊU CẦU CỦA THẦY"
    p_b.font.size = Pt(11)
    p_b.font.bold = True
    p_b.font.color.rgb = TEXT_WHITE
    p_b.font.name = "Segoe UI"

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.4), Inches(11.333), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU"
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "Phân Tích 5 Website Đẹp Nhất • Hệ CSDL 14 Bảng 3NF • Sơ Đồ Luồng Công Việc Nối Chức Năng & Ánh Xạ CSDL"
    p2.font.size = Pt(14)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.font.name = "Segoe UI"
    p2.space_before = Pt(8)

    cards_data = [
        ("Benchmark 5 Website", "Khảo sát CourtReserve, Playbypoint, The Picklr... Rút ra bài học cho 50B Nguyễn Du"),
        ("Hệ CSDL Chuẩn 3NF", "Sơ đồ ERD 14 bảng quan hệ, ràng buộc toàn vẹn, phân định Sân 4 HLV chuyên biệt"),
        ("Workflow Nối Chức Năng", "Sơ đồ luồng công việc tuần tự, chỉ rõ từng Mô đun tham gia và Bảng DL truy vấn"),
        ("Tách Biệt Vai Trò RBAC", "Least Privilege: Admin cấm đặt sân/POS; Khách vãng lai OTP; Quản lý nghiệm thu sự cố")
    ]
    for i, (title, desc) in enumerate(cards_data):
        c = add_card(s1, Inches(1.0) + i * Inches(2.88), Inches(3.8), Inches(2.7), Inches(2.7), SLATE, RGBColor(51, 65, 85))
        tf_c = c.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = Inches(0.2)
        tf_c.margin_top = Inches(0.2)
        p = tf_c.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = RGBColor(56, 189, 248)
        p.font.name = "Segoe UI"
        pd = tf_c.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10.5)
        pd.font.color.rgb = RGBColor(203, 213, 225)
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(10)

    # =========================================================================
    # SLIDE 2: BỐI CẢNH & TỔNG HỢP TIÊU CHÍ HOÀN THIỆN
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "TỔNG HỢP CÁC YÊU CẦU & NHẬN XÉT CỦA THẦY ĐẶNG HÙNG VĨ", "BỐI CẢNH & ĐỊNH HƯỚNG NÂNG CẤP")

    points = [
        ("1. Phân tích 5 website đẹp nhất liên quan đề tài",
         "Khảo sát các nền tảng hàng đầu (CourtReserve, Playbypoint, The Picklr, Sporta, Reclub) để học hỏi UI/UX, Timeline Grid, quy trình đặt sân và bố trí giỏ hàng POS bán lẻ."),
        ("2. Xây dựng hệ Cơ sở Dữ liệu cho đề tài (Hệ CSDL)",
         "Chuẩn hóa 14 bảng dữ liệu đạt chuẩn 3NF: users, roles, courts, bookings, price_rules, products, shifts, incidents, coaches... Sơ đồ ERD có quan hệ chặt chẽ."),
        ("3. Xác định luồng công việc (Workflow) nối các chức năng",
         "Vẽ sơ đồ luồng công việc tuần tự các khối chức năng nối tiếp nhau (theo đúng ví dụ mẫu của thầy), thể hiện rõ từng mô đun nào tham gia và truy vấn đến bảng CSDL nào."),
        ("4. Tách biệt tuyệt đối vai trò (Nguyên tắc Least Privilege)",
         "Admin chỉ quản trị kỹ thuật, tuyệt đối cấm đặt sân / check-in / bán hàng POS. Nhân viên quầy xử lý sự cố cấp 1 nhưng chỉ Quản lý mới có quyền nghiệm thu mở lại sân."),
        ("5. Minh bạch phân hệ Huấn luyện viên & Sân 4 chuyên biệt",
         "Sân 4 dành riêng đào tạo HLV; loại bỏ chức năng điểm danh rườm rà; chỉ tập trung vào điều phối lịch dạy cố định và hợp đồng B2B thuê khung giờ định kỳ.")
    ]
    for i, (title, desc) in enumerate(points):
        c = add_card(s2, Inches(0.8), Inches(1.4) + i * Inches(1.12), Inches(11.733), Inches(1.02), CARD_BG, CARD_BORDER)
        tf_p = c.text_frame
        tf_p.word_wrap = True
        tf_p.margin_left = Inches(0.25)
        tf_p.margin_top = Inches(0.12)
        p = tf_p.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        pd = tf_p.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_MAIN
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(3)

    # =========================================================================
    # SLIDE 3: PHẦN 1 · TỔNG QUAN: 9 ĐỐI TƯỢNG THAM GIA HỆ THỐNG
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "9 ĐỐI TƯỢNG THAM GIA HỆ THỐNG SÂN 50B NGUYỄN DU", "PHẦN 1 · TỔNG QUAN HỆ THỐNG")

    col1_users = [
        ("1. Khách Vãng Lai (Guest)", "Xem sân, bảng giá; Đặt sân nhanh qua SĐT + OTP Zalo/SMS (trả trước 100% qua VietQR)."),
        ("2. Khách Thành Viên (Member)", "Có tài khoản, đặt sân bằng Ví trả trước, tích lũy điểm VIP, tự hủy/đổi lịch có hoàn tiền."),
        ("3. Nhân Viên Trực Ca (Staff)", "Vận hành tại quầy 50B Nguyễn Du: Check-in QR, POS bán hàng giỏ đơn, khóa khẩn cấp sự cố.")
    ]
    col2_users = [
        ("4. HLV Cơ Hữu & Tự Do (Coach)", "Điều hành Sân 4 chuyên biệt: xem lịch đào tạo, nhận hợp đồng B2B định kỳ theo tháng."),
        ("5. Chủ Sân / Quản Lý (Manager)", "Điều hành kinh doanh: Thiết lập giá động, duyệt mở lại sân sau sự cố, xem báo cáo doanh thu."),
        ("6. Quản Trị Hệ Thống (System Admin)", "Kỹ thuật thuần túy: Phân quyền RBAC, tích hợp API, lưu vết Audit Logs. CẤM đặt sân / bán hàng.")
    ]
    for i, (ut, ud) in enumerate(col1_users):
        c = add_card(s3, Inches(0.8), Inches(1.45) + i * Inches(1.8), Inches(3.8), Inches(1.65), CARD_BG, CARD_BORDER)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = ut
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = ud
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_MAIN
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(4)

    for i, (ut, ud) in enumerate(col2_users):
        c = add_card(s3, Inches(4.8), Inches(1.45) + i * Inches(1.8), Inches(3.8), Inches(1.65), CARD_BG, CARD_BORDER)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = ut
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ACCENT_GREEN
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = ud
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_MAIN
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(4)

    ext_systems = [
        ("7. Cổng Thanh Toán Trực Tuyến", "VietQR Pro • VNPay • MoMo\nXử lý thanh toán tức thời, trả Webhook IPN, đối soát tự động."),
        ("8. Dịch Vụ Thông Báo Đa Kênh", "Zalo ZNS • SMS Brandname\nGửi mã OTP xác thực, vé điện tử QR check-in, nhắc lịch thi đấu."),
        ("9. Nền Tảng Định Vị & OAuth", "Google Maps • Google OAuth\nChỉ đường tới 50B Nguyễn Du, đăng nhập 1 chạm không cần mật khẩu.")
    ]
    for i, (et, ed) in enumerate(ext_systems):
        c = add_card(s3, Inches(8.8), Inches(1.45) + i * Inches(1.8), Inches(3.733), Inches(1.65), PRIMARY_LIGHT, PRIMARY)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = et
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = ed
        pd.font.size = Pt(10)
        pd.font.color.rgb = SLATE
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(4)

    # =========================================================================
    # SLIDE 4: PHẦN 1 · HỆ CƠ SỞ DỮ LIỆU: SƠ ĐỒ ERD 14 BẢNG CHUẨN 3NF
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "SƠ ĐỒ QUAN HỆ THỰC THỂ (DATABASE ERD) — HỆ THỐNG 14 BẢNG CHUẨN 3NF", "PHẦN 1 · THIẾT KẾ CƠ SỞ DỮ LIỆU")
    erd_img_path = os.path.join(OUTPUT_DIR, "erd_diagram.png")
    if os.path.exists(erd_img_path):
        s4.shapes.add_picture(erd_img_path, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.65))

    # =========================================================================
    # SLIDE 5 (CHAPTER 2 - SLIDE 1): KIẾN TRÚC 4 CỔNG TRUY CẬP (MULTI-PORTAL)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "KIẾN TRÚC 4 CỔNG TRUY CẬP (MULTI-PORTAL SYSTEM)", "PHẦN 2 · KIẾN TRÚC PHÂN HỆ")

    portals = [
        ("CỔNG A: KHÁCH HÀNG", "URL: /", "Cơ sở: 50B Nguyễn Du (Guest & Member)",
         ["Xem Timeline 34 slot thời gian thực", "Đặt sân linh hoạt 30p/1h/1h30m (Guest OTP / Ví VIP)",
          "Đăng ký thành viên, mua thẻ hội viên, voucher", "Giỏ hàng POS thuê vợt Joola & nước giải khát", "Tra cứu đơn hàng VietQR & vé điện tử"]),
        ("CỔNG B: VẬN HÀNH CA", "URL: /staff", "Đối tượng: Nhân viên quầy 50B Nguyễn Du",
         ["Live Court Dashboard: Trạng thái sân tức thời", "POS Thu ngân theo giỏ đơn: In bill nhiệt, trừ tồn kho",
          "Check-in / Check-out quét mã QR", "Khóa sân khẩn cấp khi sự cố (First Responder)", "Quản lý đóng/mở ca trực & kết quỹ tiền mặt"]),
        ("CỔNG C: QUẢN LÝ CƠ SỞ", "URL: /manager", "Đối tượng: Chủ sân & Quản lý vận hành",
         ["Dashboard doanh thu, tỷ lệ lấp đầy giờ vàng", "Cấu hình bảng giá động & Sân 4 đào tạo HLV",
          "Quản lý hợp đồng HLV tự do B2B (Recurring Slot)", "Nghiệm thu sự cố & Duyệt mở lại sân sau sửa chữa", "Báo cáo tài chính & hiệu suất nhân viên ca"]),
        ("CỔNG D: QUẢN TRỊ HỆ THỐNG", "URL: /admin", "Đối tượng: Quản trị viên kỹ thuật (Admin)",
         ["Giám sát tài nguyên máy chủ & kết nối API", "Quản lý tài khoản & ma trận phân quyền RBAC",
          "Cấu hình Cổng thanh toán (VietQR/VNPay/MoMo)", "Cấu hình SMS Brandname & Zalo ZNS OTP", "Audit Logs (Nhật ký kiểm toán) & Sao lưu CSDL"])
    ]
    card_pw = Inches(5.7)
    card_ph = Inches(2.6)
    positions = [
        (Inches(0.8), Inches(1.45)),
        (Inches(6.8), Inches(1.45)),
        (Inches(0.8), Inches(4.35)),
        (Inches(6.8), Inches(4.35))
    ]
    for idx, (p_name, p_url, p_target, p_items) in enumerate(portals):
        px, py = positions[idx]
        c = add_card(s5, px, py, card_pw, card_ph, CARD_BG, CARD_BORDER)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = f"{p_name}   [{p_url}]"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        p_sub = tf.add_paragraph()
        p_sub.text = p_target
        p_sub.font.size = Pt(9.5)
        p_sub.font.color.rgb = TEXT_MUTED
        p_sub.font.name = "Segoe UI"
        for item in p_items:
            pi = tf.add_paragraph()
            pi.text = f"• {item}"
            pi.font.size = Pt(10)
            pi.font.color.rgb = TEXT_MAIN
            pi.font.name = "Segoe UI"
            pi.space_before = Pt(2)

    # =========================================================================
    # SLIDE 6 (CHAPTER 2 - SLIDE 2): NGHIỆP VỤ ĐẶT SÂN: GUEST VS MEMBER
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "CHUYÊN ĐỀ: ĐẶT SÂN TÙY BIẾN — KHÁCH VÃNG LAI VS THÀNH VIÊN", "PHẦN 2 · NGHIỆP VỤ CỐT LÕI")

    c_left = add_card(s6, Inches(0.8), Inches(1.45), Inches(5.7), Inches(5.4), CARD_BG, CARD_BORDER)
    tf_l = c_left.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0.25)
    tf_l.margin_top = Inches(0.15)
    pl = tf_l.paragraphs[0]
    pl.text = "KHÁCH VÃNG LAI (GUEST CHECKOUT)"
    pl.font.size = Pt(13.5)
    pl.font.bold = True
    pl.font.color.rgb = TAG_ORANGE
    pl.font.name = "Segoe UI"
    guest_points = [
        ("Mục đích", "Tối ưu hóa trải nghiệm khách mới đến sân 50B Nguyễn Du, không mất khách vì bắt buộc tạo tài khoản."),
        ("Quy trình xác thực", "Nhập SĐT + Tên -> Nhận mã OTP nhanh 4 số (qua Zalo/SMS) tại bước thanh toán."),
        ("Phương thức thanh toán", "Bắt buộc trả trước 100% qua VietQR Pro / VNPay / MoMo (hệ thống giữ slot 5 phút)."),
        ("Tra cứu & Check-in", "Nhận vé điện tử có QR qua Zalo/SMS; tra cứu lại tại trang: /tra-cuu-don (SĐT + Mã đơn)."),
        ("Hạn chế chính sách", "Không được tích điểm; Không hoàn tiền tự động khi hủy (phải liên hệ hotline trước 24h)."),
        ("Phễu chuyển đổi (Growth)", "Sau khi đặt thành công, gửi link: 'Bấm tạo mật khẩu nhận ngay Voucher 50K' -> Kích hoạt Member.")
    ]
    for k, v in guest_points:
        p = tf_l.add_paragraph()
        p.text = f"• {k}: {v}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p.space_before = Pt(5)

    c_right = add_card(s6, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.4), PRIMARY_LIGHT, PRIMARY)
    tf_r = c_right.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0.25)
    tf_r.margin_top = Inches(0.15)
    pr = tf_r.paragraphs[0]
    pr.text = "KHÁCH THÀNH VIÊN (REGISTERED MEMBER)"
    pr.font.size = Pt(13.5)
    pr.font.bold = True
    pr.font.color.rgb = PRIMARY
    pr.font.name = "Segoe UI"
    member_points = [
        ("Mục đích", "Xây dựng khách hàng thân thiết, khách chơi cố định theo tuần/tháng tại 50B Nguyễn Du."),
        ("Quy trình xác thực", "Đăng nhập bằng SĐT/Mật khẩu hoặc 1 chạm qua Google / Facebook OAuth."),
        ("Phương thức thanh toán", "Linh hoạt: Trả trước qua Ví điện tử nội bộ, Thẻ hội viên (Membership), Cấn trừ điểm thưởng."),
        ("Tra cứu & Check-in", "Mã QR tích hợp ngay trong app/web cá nhân; lưu lịch sử thi đấu và hóa đơn điện tử."),
        ("Đặc quyền vượt trội", "Chủ động Hủy / Đổi lịch trên tài khoản (theo chính sách hoàn tiền lũy tiến trước giờ chơi)."),
        ("Chính sách thành viên", "Tích lũy điểm thăng hạng (Silver, Gold, Diamond); ưu tiên đặt giữ sân khung giờ vàng.")
    ]
    for k, v in member_points:
        p = tf_r.add_paragraph()
        p.text = f"• {k}: {v}"
        p.font.size = Pt(10)
        p.font.color.rgb = SLATE
        p.font.name = "Segoe UI"
        p.space_before = Pt(5)

    # =========================================================================
    # SLIDE 7 (CHAPTER 2 - SLIDE 3): PHÂN ĐỊNH ONLINE VS QUẦY OFFLINE
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "PHÂN ĐỊNH VẬN HÀNH TRỰC TUYẾN (ONLINE) VS TẠI QUẦY (OFFLINE)", "PHẦN 2 · VẬN HÀNH KHÔNG XUNG ĐỘT")

    c_on = add_card(s7, Inches(0.8), Inches(1.45), Inches(5.7), Inches(3.6), CARD_BG, CARD_BORDER)
    tf_on = c_on.text_frame
    tf_on.word_wrap = True
    tf_on.margin_left = Inches(0.25)
    tf_on.margin_top = Inches(0.15)
    p_on = tf_on.paragraphs[0]
    p_on.text = "KÊNH TRỰC TUYẾN (ONLINE) — TỰ ĐỘNG HÓA 100%"
    p_on.font.size = Pt(13)
    p_on.font.bold = True
    p_on.font.color.rgb = PRIMARY
    p_on.font.name = "Segoe UI"
    on_steps = [
        "Ai thực hiện? Hệ sinh thái phần mềm tự động xử lý, nhân viên KHÔNG duyệt thủ công.",
        "Khóa giữ chỗ (Temporary Lock): Ngay khi khách chọn slot, hệ thống khóa Redis trong 5 phút.",
        "Xác nhận thanh toán: Cổng thanh toán gửi Webhook (IPN) -> Hệ thống tự động chuyển trạng thái SÂN ĐÃ ĐẶT.",
        "Vé điện tử QR: Tự động phát hành mã QR check-in gửi tức thì qua SMS/Zalo.",
        "Nhân viên ca trực: Chỉ thấy trạng thái sân trên sơ đồ chuyển từ XANH (trống) sang ĐỎ (đã đặt)."
    ]
    for st in on_steps:
        p = tf_on.add_paragraph()
        p.text = f"• {st}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p.space_before = Pt(3)

    c_off = add_card(s7, Inches(6.8), Inches(1.45), Inches(5.7), Inches(3.6), CARD_BG, CARD_BORDER)
    tf_off = c_off.text_frame
    tf_off.word_wrap = True
    tf_off.margin_left = Inches(0.25)
    tf_off.margin_top = Inches(0.15)
    p_off = tf_off.paragraphs[0]
    p_off.text = "KÊNH TRỰC TIẾP (OFFLINE / QUẦY) — DO NHÂN VIÊN CA ĐẢM NHIỆM"
    p_off.font.size = Pt(13)
    p_off.font.bold = True
    p_off.font.color.rgb = ACCENT_GREEN
    p_off.font.name = "Segoe UI"
    off_steps = [
        "Ai thực hiện? Nhân viên trực ca thao tác trên POS / Live Court Dashboard.",
        "Tiếp nhận khách Walk-in: Khách đến sân trực tiếp hoặc gọi hotline đặt giữ chỗ.",
        "Thu tiền tại quầy: Tiền mặt hoặc VietQR quét tại quầy, xuất hóa đơn nhiệt ngay tại chỗ.",
        "Check-in khách đến: Quét mã QR trên điện thoại khách để xác nhận vào sân; kích hoạt hệ thống đèn.",
        "Bán hàng tiện ích: Nước giải khát, thuê vợt Carbon, bóng thi đấu trên cùng giao diện POS."
    ]
    for st in off_steps:
        p = tf_off.add_paragraph()
        p.text = f"• {st}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p.space_before = Pt(3)

    c_mid = add_card(s7, Inches(0.8), Inches(5.2), Inches(11.733), Inches(1.7), TAG_ORANGE_BG, TAG_ORANGE)
    tf_m = c_mid.text_frame
    tf_m.word_wrap = True
    tf_m.margin_left = Inches(0.25)
    tf_m.margin_top = Inches(0.12)
    pm = tf_m.paragraphs[0]
    pm.text = "★ GIẢI PHÁP CHỐNG XUNG ĐỘT (RACE CONDITION) GIỮA ONLINE VÀ TẠI QUẦY:"
    pm.font.size = Pt(11)
    pm.font.bold = True
    pm.font.color.rgb = TAG_ORANGE
    pm.font.name = "Segoe UI"
    p_desc = tf_m.add_paragraph()
    p_desc.text = "Khi Nhân viên bấm 'Giữ chỗ cho khách Walk-in', hệ thống lập tức phát đi tín hiệu WebSocket đồng bộ tới tất cả người dùng đang duyệt web -> Slot đó lập tức chuyển sang màu VÀNG ('Đang xử lý'). Khách Online không thể bấm chọn, ngăn chặn triệt để tình huống 2 người đặt trùng 1 sân cùng 1 giờ."
    p_desc.font.size = Pt(10)
    p_desc.font.color.rgb = NAVY
    p_desc.font.name = "Segoe UI"
    p_desc.space_before = Pt(4)

    # =========================================================================
    # SLIDE 8 (CHAPTER 2 - SLIDE 4): SƠ ĐỒ LUỒNG CÔNG VIỆC (WORKFLOW) NỐI CHỨC NĂNG & TRUY VẤN CSDL
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "SƠ ĐỒ LUỒNG CÔNG VIỆC KẾT NỐI CHỨC NĂNG & ÁNH XẠ TRUY VẤN CƠ SỞ DỮ LIỆU", "PHẦN 2 · LUỒNG NGHIỆP VỤ & TRUY VẤN CSDL")
    wf_img_path = os.path.join(OUTPUT_DIR, "diagram_workflow_lecture_style.png")
    if not os.path.exists(wf_img_path):
        wf_img_path = os.path.join(OUTPUT_DIR, "diagram_workflow_function_database.png")
    if os.path.exists(wf_img_path):
        s8.shapes.add_picture(wf_img_path, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.65))

    # =========================================================================
    # SLIDE 9 (CHAPTER 2 - SLIDE 5): PHÂN TÍCH 5 WEBSITE ĐẸP NHẤT LIÊN QUAN ĐẾN ĐỀ TÀI
    # (ĐÚNG THEO YÊU CẦU CỦA THẦY: "slide thứ 5 của Chapter 2")
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "PHÂN TÍCH 5 WEBSITE ĐẸP NHẤT LIÊN QUAN ĐẾN ĐỀ TÀI (BENCHMARKING TOÀN CẦU)", "PHẦN 2 · SLIDE 5: KHẢO SÁT HỆ THỐNG THAM CHIẾU")
    bench_img_path = os.path.join(OUTPUT_DIR, "diagram_benchmark_5_websites.png")
    if os.path.exists(bench_img_path):
        s9.shapes.add_picture(bench_img_path, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.65))

    # =========================================================================
    # SLIDE 10: TỔNG HỢP CÁC CHỨC NĂNG CON & TÁC DỤNG NGHIỆP VỤ (PORTAL A & B)
    # =========================================================================
    s10_funcs_a = prs.slides.add_slide(blank_layout)
    add_header(s10_funcs_a, "TỔNG HỢP CÁC CHỨC NĂNG CON & GIẢI TRÌNH TÁC DỤNG NGHIỆP VỤ (1/2)", "PHẦN 2 · PHÂN RÃ CHỨC NĂNG ĐẾN TẬN CÙNG — PORTAL A & PORTAL B")

    c_pa = add_card(s10_funcs_a, Inches(0.8), Inches(1.42), Inches(5.7), Inches(5.6), PRIMARY_LIGHT, PRIMARY)
    tf_pa = c_pa.text_frame
    tf_pa.word_wrap = True
    tf_pa.margin_left = Inches(0.2)
    tf_pa.margin_top = Inches(0.12)
    p_pa_h = tf_pa.paragraphs[0]
    p_pa_h.text = "1. PHÂN HỆ KHÁCH HÀNG (PORTAL A — URL: /)"
    p_pa_h.font.size = Pt(12)
    p_pa_h.font.bold = True
    p_pa_h.font.color.rgb = PRIMARY
    p_pa_h.font.name = "Segoe UI"
    p_pa_sub = tf_pa.add_paragraph()
    p_pa_sub.text = "Đối tượng: Khách vãng lai (Guest) & Khách thành viên (Member)"
    p_pa_sub.font.size = Pt(8.5)
    p_pa_sub.font.color.rgb = TEXT_MUTED
    p_pa_sub.font.name = "Segoe UI"

    pa_funcs = [
        ("Timeline ma trận 30 phút", "Trực quan hóa 34 slot theo thời gian thực (Trống / Đang giữ / Đã đặt); chọn giờ nhanh 30p-2h như rạp phim, triệt tiêu 100% lỗi nhìn nhầm lịch."),
        ("Guest Checkout (OTP SMS/Zalo)", "Khách vãng lai chỉ cần Họ tên + SĐT nhận mã OTP xác thực; không ép tạo tài khoản rườm rà, tăng 35% tỷ lệ chốt đơn thành công."),
        ("Khóa giữ slot tạm thời 5 phút", "Tự động khóa slot trong 300 giây khi khách bấm thanh toán; chống race condition (xung đột đồng thời) khi nhiều người cùng đặt 1 sân."),
        ("Thanh toán VietQR động tự động", "Tự sinh mã QR chuẩn NAPAS; Webhook ngân hàng khớp tiền trong 3 giây và tự chuyển trạng thái CONFIRMED, không cần kế toán duyệt."),
        ("Phát hành Vé điện tử QR Zalo/SMS", "Tự động tạo mã QR 8 ký tự gửi thẳng qua Zalo ZNS / SMS; khách tự quét tại quầy để check-in và bật đèn sân, tiết kiệm 100% vé giấy."),
        ("Ví hội viên & Tự hủy lịch 12h", "Hội viên nạp tiền trước nhận chiết khấu 5-15%; chủ động hủy/đổi lịch trên web trước 12h và nhận hoàn tiền tự động vào ví nội bộ.")
    ]
    for fn_name, fn_desc in pa_funcs:
        p_fn = tf_pa.add_paragraph()
        p_fn.text = f"• {fn_name}:"
        p_fn.font.size = Pt(9.5)
        p_fn.font.bold = True
        p_fn.font.color.rgb = NAVY
        p_fn.font.name = "Segoe UI"
        p_fn.space_before = Pt(3)

        p_fd = tf_pa.add_paragraph()
        p_fd.text = f"  -> {fn_desc}"
        p_fd.font.size = Pt(8.5)
        p_fd.font.color.rgb = SLATE
        p_fd.font.name = "Segoe UI"

    c_pb = add_card(s10_funcs_a, Inches(6.8), Inches(1.42), Inches(5.7), Inches(5.6), ACCENT_GREEN_BG, ACCENT_GREEN)
    tf_pb = c_pb.text_frame
    tf_pb.word_wrap = True
    tf_pb.margin_left = Inches(0.2)
    tf_pb.margin_top = Inches(0.12)
    p_pb_h = tf_pb.paragraphs[0]
    p_pb_h.text = "2. PHÂN HỆ VẬN HÀNH QUẦY (PORTAL B — URL: /staff)"
    p_pb_h.font.size = Pt(12)
    p_pb_h.font.bold = True
    p_pb_h.font.color.rgb = ACCENT_GREEN
    p_pb_h.font.name = "Segoe UI"
    p_pb_sub = tf_pb.add_paragraph()
    p_pb_sub.text = "Đối tượng: Nhân viên lễ tân & Thu ngân trực ca tại sân 50B Nguyễn Du"
    p_pb_sub.font.size = Pt(8.5)
    p_pb_sub.font.color.rgb = TEXT_MUTED
    p_pb_sub.font.name = "Segoe UI"

    pb_funcs = [
        ("Mở ca trực & Khai báo quỹ tiền két", "Lễ tân bắt buộc nhập số tiền mặt trong két khi đăng nhập; làm mốc chuẩn để phần mềm đối soát chốt ca, chống thất thoát tiền mặt."),
        ("Quét mã QR Check-in đón khách", "Quét vé QR của khách trong 2 giây; tự động chuyển trạng thái đơn sang CHECKED_IN và kích hoạt rơ-le bật đèn chiếu sáng sân."),
        ("Đặt sân hộ Walk-in / Hotline", "Nhân viên tạo đơn hộ khách đến trực tiếp hoặc gọi điện; thu tiền mặt hoặc VietQR tại chỗ, đồng bộ ngay tức thì với lịch Online."),
        ("Bán hàng POS giỏ đơn & In bill nhiệt", "Tích hợp bán nước khoáng, bóng Franklin, thuê vợt Joola; chọn nhiều món cùng lúc, in bill nhiệt tức thì và tự trừ tồn kho."),
        ("Khóa sân khẩn cấp 30s (First Responder)", "Khi gặp sự cố (lưới rách, ngập nước), nhân viên bấm khóa sân 30s + đính kèm ảnh hiện trường; lập tức chặn toàn bộ đơn đặt mới."),
        ("Đổi sân linh hoạt & Cấp Voucher đền bù", "1-click chuyển khách sang sân trống tương đương; nếu hết sân, hoàn 100% tiền + tự động tặng Voucher 50.000đ xin lỗi khách hàng."),
        ("Đóng ca trực & Kết quỹ tiền mặt", "Đếm tiền thực tế nộp két; phần mềm tự động tính chênh lệch thừa/thiếu so với doanh thu ca, xuất biên bản bàn giao minh bạch.")
    ]
    for fn_name, fn_desc in pb_funcs:
        p_fn = tf_pb.add_paragraph()
        p_fn.text = f"• {fn_name}:"
        p_fn.font.size = Pt(9.5)
        p_fn.font.bold = True
        p_fn.font.color.rgb = NAVY
        p_fn.font.name = "Segoe UI"
        p_fn.space_before = Pt(2.5)

        p_fd = tf_pb.add_paragraph()
        p_fd.text = f"  -> {fn_desc}"
        p_fd.font.size = Pt(8.5)
        p_fd.font.color.rgb = SLATE
        p_fd.font.name = "Segoe UI"

    # =========================================================================
    # SLIDE 11: TỔNG HỢP CÁC CHỨC NĂNG CON & TÁC DỤNG NGHIỆP VỤ (PORTAL C, D & E)
    # =========================================================================
    s11_funcs_b = prs.slides.add_slide(blank_layout)
    add_header(s11_funcs_b, "TỔNG HỢP CÁC CHỨC NĂNG CON & GIẢI TRÌNH TÁC DỤNG NGHIỆP VỤ (2/2)", "PHẦN 2 · PHÂN RÃ CHỨC NĂNG ĐẾN TẬN CÙNG — PORTAL C, PORTAL D & PORTAL E")

    card_w3 = Inches(3.7)
    card_h3 = Inches(5.6)

    # Portal C: Coach
    c_pc = add_card(s11_funcs_b, Inches(0.8), Inches(1.42), card_w3, card_h3, PURPLE_BG, PURPLE)
    tf_pc = c_pc.text_frame
    tf_pc.word_wrap = True
    tf_pc.margin_left = Inches(0.18)
    tf_pc.margin_top = Inches(0.12)
    p_pc_h = tf_pc.paragraphs[0]
    p_pc_h.text = "3. HUẤN LUYỆN VIÊN (PORTAL C)"
    p_pc_h.font.size = Pt(11)
    p_pc_h.font.bold = True
    p_pc_h.font.color.rgb = PURPLE
    p_pc_h.font.name = "Segoe UI"
    p_pc_sub = tf_pc.add_paragraph()
    p_pc_sub.text = "URL: /coach • Sân 4 Chuyên Biệt"
    p_pc_sub.font.size = Pt(8)
    p_pc_sub.font.color.rgb = TEXT_MUTED
    p_pc_sub.font.name = "Segoe UI"

    pc_funcs = [
        ("HLV Cơ hữu dạy lớp K12 Sân 4", "Xem lịch đào tạo cố định; bấm xác nhận hoàn thành buổi dạy để hệ thống ghi nhận công tính lương (+300k/ca)."),
        ("HLV Tự do (B2B) thuê định kỳ", "Khóa slot cố định theo hợp đồng tháng tại Sân 4 với chiết khấu 15%; tự thu học phí riêng, độc lập tài chính với sân."),
        ("Báo hủy lịch dạy trước 24h", "HLV B2B báo nghỉ trước 24h không bị phạt cọc; hệ thống tự động giải phóng Sân 4 mở bán lại cho khách vãng lai."),
        ("Tra cứu lịch sử & Bảng công", "Tra cứu chi tiết các buổi dạy đã hoàn thành, tổng giờ đứng lớp và thù lao đào tạo dự kiến nhận cuối kỳ.")
    ]
    for fn_name, fn_desc in pc_funcs:
        p_fn = tf_pc.add_paragraph()
        p_fn.text = f"• {fn_name}:"
        p_fn.font.size = Pt(9)
        p_fn.font.bold = True
        p_fn.font.color.rgb = NAVY
        p_fn.font.name = "Segoe UI"
        p_fn.space_before = Pt(3)

        p_fd = tf_pc.add_paragraph()
        p_fd.text = f"  -> {fn_desc}"
        p_fd.font.size = Pt(8)
        p_fd.font.color.rgb = SLATE
        p_fd.font.name = "Segoe UI"

    # Portal D: Manager
    c_pd = add_card(s11_funcs_b, Inches(4.8), Inches(1.42), card_w3, card_h3, TAG_ORANGE_BG, TAG_ORANGE)
    tf_pd = c_pd.text_frame
    tf_pd.word_wrap = True
    tf_pd.margin_left = Inches(0.18)
    tf_pd.margin_top = Inches(0.12)
    p_pd_h = tf_pd.paragraphs[0]
    p_pd_h.text = "4. QUẢN LÝ CƠ SỞ (PORTAL D)"
    p_pd_h.font.size = Pt(11)
    p_pd_h.font.bold = True
    p_pd_h.font.color.rgb = TAG_ORANGE
    p_pd_h.font.name = "Segoe UI"
    p_pd_sub = tf_pd.add_paragraph()
    p_pd_sub.text = "URL: /manager • Chủ Sân / Quản Lý"
    p_pd_sub.font.size = Pt(8)
    p_pd_sub.font.color.rgb = TEXT_MUTED
    p_pd_sub.font.name = "Segoe UI"

    pd_funcs = [
        ("Cấu hình Sân & Bảng giá động", "Thiết lập 4 sân, đổi giá giờ vàng 17h-21h (250k/h) và giờ thường (150k/h); quy hoạch Sân 4 HLV."),
        ("Nghiệm thu sự cố & Mở lại sân", "Thẩm quyền ĐỘC QUYỀN của Quản lý; trực tiếp kiểm tra an toàn mới duyệt mở lại sân (Nhân viên bị cấm, chống lạm quyền)."),
        ("Quản lý kho F&B & Cảnh báo tồn", "Quản lý giá vốn, giá bán lẻ nước/vợt; hệ thống tự cảnh báo nhập hàng khi tồn kho dưới 5 sản phẩm."),
        ("Báo cáo Doanh thu & Lấp đầy", "Thống kê dòng tiền (tiền sân, F&B, HLV); biểu đồ nhiệt tỷ lệ lấp đầy giúp nhận diện giờ vắng để tung mã giảm giá."),
        ("Đối soát quỹ ca & Duyệt công HLV", "Đối chiếu tiền nộp két thực tế của các ca trực; chốt số giờ dạy thực tế của HLV cơ hữu để duyệt bảng lương.")
    ]
    for fn_name, fn_desc in pd_funcs:
        p_fn = tf_pd.add_paragraph()
        p_fn.text = f"• {fn_name}:"
        p_fn.font.size = Pt(9)
        p_fn.font.bold = True
        p_fn.font.color.rgb = NAVY
        p_fn.font.name = "Segoe UI"
        p_fn.space_before = Pt(2.5)

        p_fd = tf_pd.add_paragraph()
        p_fd.text = f"  -> {fn_desc}"
        p_fd.font.size = Pt(8)
        p_fd.font.color.rgb = SLATE
        p_fd.font.name = "Segoe UI"

    # Portal E: Admin
    c_pe = add_card(s11_funcs_b, Inches(8.8), Inches(1.42), card_w3, card_h3, TAG_RED_BG, TAG_RED)
    tf_pe = c_pe.text_frame
    tf_pe.word_wrap = True
    tf_pe.margin_left = Inches(0.18)
    tf_pe.margin_top = Inches(0.12)
    p_pe_h = tf_pe.paragraphs[0]
    p_pe_h.text = "5. QUẢN TRỊ ADMIN (PORTAL E)"
    p_pe_h.font.size = Pt(11)
    p_pe_h.font.bold = True
    p_pe_h.font.color.rgb = TAG_RED
    p_pe_h.font.name = "Segoe UI"
    p_pe_sub = tf_pe.add_paragraph()
    p_pe_sub.text = "URL: /admin • Quản Trị Viên IT"
    p_pe_sub.font.size = Pt(8)
    p_pe_sub.font.color.rgb = TEXT_MUTED
    p_pe_sub.font.name = "Segoe UI"

    pe_funcs = [
        ("Phân quyền RBAC Least Privilege", "Cấp tài khoản nhân sự theo vai trò; áp dụng chuẩn đặc quyền tối thiểu: Admin tuyệt đối cấm đặt sân và bán POS."),
        ("Giám sát Audit Logs Realtime", "Lưu vết 100% hành vi nhạy cảm (nhân viên nào khóa sân lúc mấy giờ, IP nào sửa đơn, ai xóa lịch) để chống gian lận."),
        ("Cấu hình API Gateway Cổng TT", "Khai báo và kiểm tra kết nối API VietQR Pro, VNPay, Zalo ZNS OTP và tích hợp bản đồ Google Maps định vị 50B Nguyễn Du."),
        ("Sao lưu CSDL tức thời (SHA-256)", "Kích hoạt backup CSDL nén mã hóa tức thời kèm mã hash SHA-256; sẵn sàng phục hồi hệ thống trong 5 phút khi máy chủ gặp sự cố.")
    ]
    for fn_name, fn_desc in pe_funcs:
        p_fn = tf_pe.add_paragraph()
        p_fn.text = f"• {fn_name}:"
        p_fn.font.size = Pt(9)
        p_fn.font.bold = True
        p_fn.font.color.rgb = NAVY
        p_fn.font.name = "Segoe UI"
        p_fn.space_before = Pt(3)

        p_fd = tf_pe.add_paragraph()
        p_fd.text = f"  -> {fn_desc}"
        p_fd.font.size = Pt(8)
        p_fd.font.color.rgb = SLATE
        p_fd.font.name = "Segoe UI"

    # =========================================================================
    # SLIDE 10: CHUYÊN ĐỀ 3 - HUẤN LUYỆN VIÊN & SÂN 4 CHUYÊN BIỆT
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "BÀI TOÁN HUẤN LUYỆN VIÊN: CƠ HỮU VS TỰ DO & ĐIỀU PHỐI SÂN 4 CHUYÊN BIỆT", "NGHIỆP VỤ CỐT LÕI")

    c_in = add_card(s10, Inches(0.8), Inches(1.45), Inches(5.7), Inches(4.3), CARD_BG, CARD_BORDER)
    tf_in = c_in.text_frame
    tf_in.word_wrap = True
    tf_in.margin_left = Inches(0.25)
    tf_in.margin_top = Inches(0.15)
    p_in = tf_in.paragraphs[0]
    p_in.text = "1. HLV CƠ HỮU (IN-HOUSE COACH) — DẠY LỚP NỘI BỘ"
    p_in.font.size = Pt(13)
    p_in.font.bold = True
    p_in.font.color.rgb = PRIMARY
    p_in.font.name = "Segoe UI"
    in_points = [
        ("Mối quan hệ", "Nhân sự cơ hữu ký hợp đồng lao động, giảng dạy các lớp học do sân 50B Nguyễn Du mở."),
        ("Quy chế giữ sân", "Khóa lịch tự động trên Sân 4 (sân đào tạo chuyên biệt) theo khung giờ lớp mở (VD: 07h-09h Thứ 2/4/6)."),
        ("Quyền hạn phần mềm", "Đăng nhập Portal HLV: Chỉ xem lịch dạy cá nhân, danh sách học viên, xác nhận hoàn thành buổi học."),
        ("Thu nhập & Đối soát", "Hưởng lương cơ bản + Thù lao theo số giờ đứng lớp thực tế; phần mềm tự động chốt bảng công cuối tháng.")
    ]
    for k, v in in_points:
        p = tf_in.add_paragraph()
        p.text = f"• {k}: {v}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p.space_before = Pt(4)

    c_free = add_card(s10, Inches(6.8), Inches(1.45), Inches(5.7), Inches(4.3), CARD_BG, CARD_BORDER)
    tf_free = c_free.text_frame
    tf_free.word_wrap = True
    tf_free.margin_left = Inches(0.25)
    tf_free.margin_top = Inches(0.15)
    p_free = tf_free.paragraphs[0]
    p_free.text = "2. HLV TỰ DO (FREELANCE COACH) — HỢP ĐỒNG B2B"
    p_free.font.size = Pt(13)
    p_free.font.bold = True
    p_free.font.color.rgb = ACCENT_GREEN
    p_free.font.name = "Segoe UI"
    free_points = [
        ("Mối quan hệ", "Đối tác ngoài, tự có học viên riêng, ký hợp đồng thuê sân định kỳ theo tháng (Recurring Contract)."),
        ("Quy chế giữ sân", "Được ưu tiên khóa slot cố định trên Sân 4 (hoặc sân khác ngoài giờ vàng) với mức giá ưu đãi chiết khấu 15%."),
        ("Điều kiện ràng buộc", "Bắt buộc cọc trước 1 tháng tiền sân. Phải thanh toán tiền thuê theo chu kỳ tuần/tháng."),
        ("Chính sách hủy sân", "Bắt buộc báo hủy trước tối thiểu 24 giờ để sân mở lại cho khách vãng lai. Hủy sát giờ vẫn bị tính phí 100%.")
    ]
    for k, v in free_points:
        p = tf_free.add_paragraph()
        p.text = f"• {k}: {v}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p.space_before = Pt(4)

    c_coach_note = add_card(s10, Inches(0.8), Inches(5.9), Inches(11.733), Inches(1.15), ACCENT_GREEN_BG, ACCENT_GREEN)
    tf_cn = c_coach_note.text_frame
    tf_cn.word_wrap = True
    tf_cn.margin_left = Inches(0.25)
    tf_cn.margin_top = Inches(0.08)
    pcn = tf_cn.paragraphs[0]
    pcn.text = "★ QUY TẮC BẢO VỆ DOANH THU SÂN 50B NGUYỄN DU TRONG BÀI TOÁN HLV:"
    pcn.font.size = Pt(10.5)
    pcn.font.bold = True
    pcn.font.color.rgb = ACCENT_GREEN
    pcn.font.name = "Segoe UI"
    pcn_d = tf_cn.add_paragraph()
    pcn_d.text = "1. Giới hạn tỷ lệ: HLV tự do chỉ được thuê tối đa 1 sân trong khung giờ vàng 17h-21h để đảm bảo quỹ sân cho khách chơi phong trào.\n2. Minh bạch tài chính: HLV tự do tự thu học phí của học viên mình; hệ thống chỉ quản lý hợp đồng thuê sân B2B giữa HLV và sân."
    pcn_d.font.size = Pt(9.5)
    pcn_d.font.color.rgb = NAVY
    pcn_d.font.name = "Segoe UI"
    pcn_d.space_before = Pt(2)

    # =========================================================================
    # SLIDE 11: CHUYÊN ĐỀ 4 - QUY TRÌNH XỬ LÝ SỰ CỐ ĐỘT XUẤT
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "QUY TRÌNH XỬ LÝ SỰ CỐ CƠ SỞ VẬT CHẤT ĐỘT XUẤT (FIRST RESPONDER)", "NGHIỆP VỤ CỐT LÕI")

    inc_steps = [
        ("BƯỚC 1: PHÁT HIỆN & KHÓA SÂN KHẨN CẤP",
         "Ai làm? Nhân viên trực ca (First Responder).\nThao tác: Bấm 'Khóa khẩn cấp sân' trong 30 giây -> Chọn nguyên nhân (Lưới rách, ngập nước, mất điện đèn).\nTác động: Sân lập tức chuyển sang trạng thái BẢO TRÌ (Màu Vàng). Hệ thống tự động chặn toàn bộ booking mới vào sân này."),
        ("BƯỚC 2: XỬ LÝ ĐỐI VỚI KHÁCH ĐANG CHƠI HOẶC SẮP ĐẾN",
         "Ai làm? Nhân viên trực ca phối hợp phần mềm.\nPhương án A (Ưu tiên): Đổi sang sân trống tương đương chỉ bằng 1 cú nhấp chuột.\nPhương án B: Nếu hết sân, hoàn 100% tiền vào Ví hội viên + Tặng Voucher bồi thường 50.000đ cho lần chơi tiếp theo.\nThông báo: Tự động gửi tin nhắn xin lỗi qua SMS/Zalo kèm mã Voucher."),
        ("BƯỚC 3: SỬA CHỮA, NGHIỆM THU & MỞ LẠI SÂN (CHỐNG LẠM QUYỀN)",
         "Ai làm? Nhân viên báo cáo; QUẢN LÝ CƠ SỞ (MANAGER) nghiệm thu.\nQuy định bảo mật: Nhân viên ca chỉ có quyền KHÓA sân, KHÔNG có quyền tự mở lại sân (để tránh gian lận khóa sân ảo để cho người quen vào chơi miễn phí).\nMở lại sân: Sau khi kỹ thuật sửa xong, Quản lý đăng nhập Cổng C xác nhận 'Đã khắc phục' -> Sân mở lại trạng thái HOẠT ĐỘNG.")
    ]
    for i, (st, sd) in enumerate(inc_steps):
        col_bg = TAG_RED_BG if i == 0 else (TAG_ORANGE_BG if i == 1 else ACCENT_GREEN_BG)
        col_border = TAG_RED if i == 0 else (TAG_ORANGE if i == 1 else ACCENT_GREEN)
        c = add_card(s11, Inches(0.8), Inches(1.45) + i * Inches(1.8), Inches(11.733), Inches(1.65), col_bg, col_border)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = st
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col_border
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = sd
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = NAVY
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(3)

    # =========================================================================
    # SLIDE 12: MA TRẬN PHÂN QUYỀN RBAC (1/2) - NGHIỆP VỤ SÂN
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "MA TRẬN PHÂN QUYỀN RBAC ĐÃ ĐIỀU CHỈNH (1/2) — NGHIỆP VỤ SÂN BÃI", "PHẦN 3 · MA TRẬN PHÂN QUYỀN")

    rows = 7
    cols = 8
    table_shape = s12.shapes.add_table(rows, cols, Inches(0.8), Inches(1.45), Inches(11.733), Inches(4.5))
    table = table_shape.table
    col_widths = [Inches(3.3), Inches(1.1), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.333)]
    for i, w in enumerate(col_widths):
        table.columns[i].width = w

    headers = ["Chức năng nghiệp vụ", "Khách vãng lai", "Thành viên", "Nhân viên ca", "HLV Cơ hữu", "HLV Tự do", "Chủ / Quản lý", "Admin Hệ thống"]
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT

    matrix_data_1 = [
        ("Xem danh sách sân & Lịch còn trống", "✔", "✔", "✔", "✔", "✔", "✔", "○ (Xem)"),
        ("Đặt sân nhanh (Guest Checkout OTP)", "✔", "–", "–", "–", "–", "–", "–"),
        ("Đặt sân bằng Ví / Hạng thẻ / Voucher", "–", "✔", "–", "–", "✔ (B2B)", "–", "–"),
        ("Tự Hủy / Đổi lịch trên tài khoản", "–", "✔ (Theo CS)", "–", "–", "✔ (Trước 24h)", "–", "–"),
        ("Đặt giữ chỗ trực tiếp (Walk-in/Hotline)", "–", "–", "✔", "–", "–", "✔", "– (Cấm)"),
        ("Quét mã QR Check-in đón khách", "–", "–", "✔", "–", "–", "✔", "– (Cấm)")
    ]
    for i, row in enumerate(matrix_data_1):
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if i % 2 == 0 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(9.5)
            p.font.name = "Segoe UI"
            if j == 0:
                p.font.bold = True
                p.font.color.rgb = NAVY
                p.alignment = PP_ALIGN.LEFT
            else:
                p.alignment = PP_ALIGN.CENTER
                if "✔" in val:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                elif "Cấm" in val:
                    p.font.bold = True
                    p.font.color.rgb = TAG_RED
                elif "–" in val:
                    p.font.color.rgb = TEXT_MUTED
                else:
                    p.font.color.rgb = PRIMARY

    c_note1 = add_card(s12, Inches(0.8), Inches(6.1), Inches(11.733), Inches(0.9), CARD_BG, CARD_BORDER)
    tf_n1 = c_note1.text_frame
    tf_n1.margin_left = Inches(0.2)
    tf_n1.margin_top = Inches(0.08)
    pn1 = tf_n1.paragraphs[0]
    pn1.text = "Ghi chú:  ✔ Toàn quyền thao tác   |   ○ Chỉ xem giới hạn   |   – Không có quyền   |   Đặc biệt: Admin bị cắt hoàn toàn quyền đặt sân & check-in."
    pn1.font.size = Pt(9.5)
    pn1.font.bold = True
    pn1.font.color.rgb = NAVY

    # =========================================================================
    # SLIDE 13: MA TRẬN PHÂN QUYỀN RBAC (2/2) - VẬN HÀNH & HỆ THỐNG
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "MA TRẬN PHÂN QUYỀN RBAC ĐÃ ĐIỀU CHỈNH (2/2) — VẬN HÀNH & HỆ THỐNG", "PHẦN 3 · MA TRẬN PHÂN QUYỀN")

    table_shape2 = s13.shapes.add_table(7, 8, Inches(0.8), Inches(1.45), Inches(11.733), Inches(4.5))
    table2 = table_shape2.table
    for i, w in enumerate(col_widths):
        table2.columns[i].width = w

    for j, h in enumerate(headers):
        cell = table2.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT

    matrix_data_2 = [
        ("Bán hàng POS (nước, bóng, thuê vợt)", "–", "–", "✔", "–", "–", "✔", "– (Cấm)"),
        ("Khóa sân khẩn cấp khi gặp sự cố", "–", "–", "✔ (Tối đa 2h)", "–", "–", "✔ (Dài hạn)", "–"),
        ("Nghiệm thu & Mở lại sân sau bảo trì", "–", "–", "– (Cấm mở)", "–", "–", "✔ (Phê duyệt)", "–"),
        ("Thiết lập bảng giá & Khung giờ vàng", "–", "–", "–", "–", "–", "✔", "–"),
        ("Xem báo cáo doanh thu & Lợi nhuận", "–", "–", "○ (Ca trực)", "○ (Thù lao)", "–", "✔ (Toàn diện)", "–"),
        ("Cấu hình API, Phân quyền, Audit Logs", "–", "–", "–", "–", "–", "–", "✔ (Toàn quyền)")
    ]
    for i, row in enumerate(matrix_data_2):
        for j, val in enumerate(row):
            cell = table2.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if i % 2 == 0 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(9.5)
            p.font.name = "Segoe UI"
            if j == 0:
                p.font.bold = True
                p.font.color.rgb = NAVY
                p.alignment = PP_ALIGN.LEFT
            else:
                p.alignment = PP_ALIGN.CENTER
                if "✔" in val:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                elif "Cấm" in val:
                    p.font.bold = True
                    p.font.color.rgb = TAG_RED
                elif "–" in val:
                    p.font.color.rgb = TEXT_MUTED
                else:
                    p.font.color.rgb = PRIMARY

    c_note2 = add_card(s13, Inches(0.8), Inches(6.1), Inches(11.733), Inches(0.9), CARD_BG, CARD_BORDER)
    tf_n2 = c_note2.text_frame
    tf_n2.margin_left = Inches(0.2)
    tf_n2.margin_top = Inches(0.08)
    pn2 = tf_n2.paragraphs[0]
    pn2.text = "Ghi chú: Nguyên tắc Least Privilege (Đặc quyền tối thiểu) được áp dụng nghiêm ngặt nhằm tránh thất thoát tiền bạc và gian lận."
    pn2.font.size = Pt(9.5)
    pn2.font.bold = True
    pn2.font.color.rgb = NAVY

    # =========================================================================
    # SLIDE 14: ĐÁNH GIÁ HỆ THỐNG: MẶT TỐT (ƯU ĐIỂM) & MẶT XẤU (RỦI RO THỰC TẾ)
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "PHÂN TÍCH MẶT TỐT (ƯU ĐIỂM) VÀ MẶT XẤU (RỦI RO THỰC TẾ)", "ĐÁNH GIÁ TOÀN DIỆN HỆ THỐNG")

    eval_data = [
        ("1. Cho Khách Vãng Lai Đặt Sân (Guest Checkout)",
         "• Mặt Tốt (Ưu điểm): Tỷ lệ chuyển đổi tăng 30-40% do khách không bị cản trở bởi tạo tài khoản; tối ưu tỷ lệ lấp đầy sân 50B Nguyễn Du.\n• Mặt Xấu (Rủi ro): Khách nhập sai SĐT sẽ không nhận được vé QR; khó giữ chân lâu dài nếu không chuyển đổi thành hội viên.\n• Biện pháp khắc phục: Gửi OTP xác thực ngay lúc thanh toán; tự động gửi link kích hoạt tài khoản tặng Voucher 50k sau trận."),
        ("2. Tách Biệt Hoàn Toàn Admin và Nhân Viên Quầy",
         "• Mặt Tốt (Ưu điểm): Tuân thủ tiêu chuẩn an toàn thông tin & kiểm toán tài chính. Ngăn ngừa gian lận nội bộ (Admin không thể tự tạo đơn ảo hoặc sửa số liệu quỹ).\n• Mặt Xấu (Rủi ro): Đối với các cơ sở nhỏ có 1-2 người kiêm nhiệm, việc phải đổi tài khoản đăng nhập có thể gây bất tiện.\n• Biện pháp khắc phục: Xây dựng cơ chế 'Chuyển đổi vai trò (Switch Profile)' nếu 1 người được cấp cả 2 quyền."),
        ("3. Cơ Chế Thuê Sân Định Kỳ Cho HLV Tự Do (B2B)",
         "• Mặt Tốt (Ưu điểm): Đem lại dòng tiền 'chắc ăn' và ổn định hàng tháng cho cụm sân 50B Nguyễn Du mà không phải trả lương cứng cho HLV.\n• Mặt Xấu (Rủi ro): HLV 'ôm sân' giờ cao điểm nhưng sát giờ báo hủy khiến sân trống; hoặc HLV chèo kéo học viên lớp nội bộ.\n• Biện pháp khắc phục: Giới hạn tối đa 30% số sân giờ vàng cho HLV ngoài; quy định hạn hủy trước 24h và phạt mất cọc nếu no-show.")
    ]
    for i, (title, content) in enumerate(eval_data):
        c = add_card(s14, Inches(0.8), Inches(1.45) + i * Inches(1.8), Inches(11.733), Inches(1.68), CARD_BG, CARD_BORDER)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.1)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = content
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_MAIN
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(3)

    # =========================================================================
    # SLIDE 15: TÍNH NĂNG ĐỘT PHÁ & Ý TƯỞNG SÁNG TẠO
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "ĐỀ XUẤT Ý TƯỞNG SÁNG TẠO ĐỂ ĐẠT ĐIỂM CỘNG TỐI ĐA", "TÍNH NĂNG ĐỘT PHÁ CHO ĐỀ TÀI")

    ideas = [
        ("Ý TƯỞNG 1: VÉ VỚT GIỜ CHÓT (LAST-MINUTE FLASH SALE)",
         "Bối cảnh giải quyết:\nKhi HLV hoặc khách hủy sân sát giờ (còn 2-4 tiếng), thay vì chịu cảnh sân trống tại 50B Nguyễn Du.\n\nGiải pháp phần mềm:\nHệ thống tự động đẩy slot này lên vị trí đầu trang chủ với nhãn 'Flash Sale Giảm 30% Giờ Chót', đồng thời gửi thông báo Zalo ZNS cho các khách quen hay chơi giờ đó."),
        ("Ý TƯỞNG 2: DIGITAL SIGNAGE KIOSK TẠI SẢNH ĐÓN TIẾP",
         "Bối cảnh giải quyết:\nGiờ cao điểm tại 50B Nguyễn Du có hàng chục khách đến cùng lúc khiến quầy lễ tân quá tải vì khách hỏi số sân.\n\nGiải pháp phần mềm:\nHệ thống cung cấp đường link TV Dashboard (/kiosk) xuất ra màn hình TV treo sảnh. Hiển thị bảng điện tử thời gian thực: Tên khách/Sân số/Trạng thái trận đấu."),
        ("Ý TƯỞNG 3: TÍNH NĂNG GHÉP CẶP ĐẤU (PICKLEBALL MATCHMAKING)",
         "Bối cảnh giải quyết:\nRất nhiều người chơi Pickleball lẻ bóng (chỉ có 1-2 người) không đủ 4 người để lập trận đôi.\n\nGiải pháp phần mềm:\nKhách khi đặt sân có thể chọn tick: 'Mở cửa ghép giao lưu (Open Match)'. Khách lẻ khác lên web có thể tìm thấy trận này và bấm 'Tham gia chia tiền sân'.")
    ]
    for i, (title, content) in enumerate(ideas):
        c = add_card(s15, Inches(0.8) + i * Inches(3.98), Inches(1.45), Inches(3.78), Inches(5.45), CARD_BG, CARD_BORDER)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.18)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        pd = tf.add_paragraph()
        pd.text = content
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_MAIN
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(8)

    # =========================================================================
    # SLIDE 16: BẢNG MA TRẬN ÁNH XẠ CHỨC NĂNG - TRUY VẤN CƠ SỞ DỮ LIỆU (CRUD QUERY MAPPING)
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "MA TRẬN ÁNH XẠ CHỨC NĂNG VÀO TRUY VẤN CSDL (FUNCTION-TO-DATABASE TRACING)", "BẢO VỆ ĐỒ ÁN · TRUY VẤN DỮ LIỆU")

    t16_shape = s16.shapes.add_table(8, 5, Inches(0.8), Inches(1.45), Inches(11.733), Inches(5.4))
    t16 = t16_shape.table
    t16_widths = [Inches(0.6), Inches(2.6), Inches(2.0), Inches(2.5), Inches(4.033)]
    for i, w in enumerate(t16_widths):
        t16.columns[i].width = w

    t16_headers = ["STT", "Chức năng trong Luồng", "Mô đun thực hiện", "Bảng CSDL truy vấn", "Hành động CRUD & Ý nghĩa nghiệp vụ"]
    for j, h in enumerate(t16_headers):
        cell = t16.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER if j in [0, 2] else PP_ALIGN.LEFT

    t16_data = [
        ("1", "Cấu hình Sân & Giá động", "Quản lý cơ sở", "courts, price_rules", "INSERT/UPDATE: Cấu hình 4 sân (Sân 4 HLV), giờ vàng 17h-22h (250k/h)."),
        ("2", "Phân quyền RBAC & User", "Admin kỹ thuật", "users, roles, user_roles", "INSERT: Cấp TK Lễ tân, Thu ngân, HLV; Áp dụng Least Privilege cấm đặt sân."),
        ("3", "Khóa lịch Sân 4 HLV", "Huấn luyện viên", "coach_schedules, contracts", "INSERT/SELECT: Lên lịch lớp K12 hoặc Hợp đồng B2B; tự động khóa slot Sân 4."),
        ("4", "Đặt sân linh hoạt 30p-2h", "Khách hàng / Quầy", "bookings, booking_slots", "SELECT kiểm tra trùng lịch; INSERT bookings (status='HOLDING' khóa tạm 5p)."),
        ("5", "Xử lý Thanh toán VietQR", "Cổng thanh toán / System", "bookings, audit_logs", "UPDATE bookings (status='CONFIRMED', qr_checkin_code); ghi nhận log tiền."),
        ("6", "Bán hàng POS theo đơn", "Thu ngân quầy", "pos_orders, order_items, products", "INSERT pos_orders + items; UPDATE products (stock_quantity = stock - qty)."),
        ("7", "Khóa sân khẩn cấp & Mở lại", "Nhân viên & Quản lý", "incidents, courts, vouchers", "Staff INSERT incidents; Manager UPDATE courts='ACTIVE', cấp voucher bồi thường.")
    ]
    for i, row in enumerate(t16_data):
        for j, val in enumerate(row):
            cell = t16.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if i % 2 == 0 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(9)
            p.font.name = "Segoe UI"
            if j == 0:
                p.font.bold = True
                p.alignment = PP_ALIGN.CENTER
            elif j == 1:
                p.font.bold = True
                p.font.color.rgb = PRIMARY
            elif j == 2:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.color.rgb = TAG_ORANGE
            elif j == 3:
                p.font.bold = True
                p.font.color.rgb = NAVY
            else:
                p.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 17: TỔNG KẾT & KẾT LUẬN
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)
    bg17 = s17.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg17.fill.solid()
    bg17.fill.fore_color.rgb = NAVY
    bg17.line.fill.background()

    tb17 = s17.shapes.add_textbox(Inches(1.0), Inches(1.1), Inches(11.333), Inches(5.3))
    tf17 = tb17.text_frame
    tf17.word_wrap = True

    p_t17 = tf17.paragraphs[0]
    p_t17.text = "TỔNG KẾT HỆ THỐNG SÂN PICKLEBALL 50B NGUYỄN DU"
    p_t17.font.size = Pt(25)
    p_t17.font.bold = True
    p_t17.font.color.rgb = TEXT_WHITE
    p_t17.font.name = "Segoe UI"

    p_sub17 = tf17.add_paragraph()
    p_sub17.text = "Đầy Đủ 3 Tiêu Chí Của Thầy: Benchmark 5 Website • Hệ CSDL 14 Bảng 3NF • Sơ Đồ Workflow Ánh Xạ CSDL"
    p_sub17.font.size = Pt(13)
    p_sub17.font.color.rgb = RGBColor(56, 189, 248)
    p_sub17.font.name = "Segoe UI"
    p_sub17.space_before = Pt(6)

    bullets = [
        ("Phân tích 5 Website thể thao đẹp nhất", "CourtReserve, Playbypoint, The Picklr, Sporta, Reclub; tích hợp slide 5 Chapter 2 đúng chỉ đạo."),
        ("Hệ Cơ sở dữ liệu 14 bảng quan hệ 3NF", "Thiết kế thực thể chặt chẽ, có ERD trực quan, định danh rõ Sân 4 dành riêng đào tạo HLV."),
        ("Sơ đồ Luồng công việc (Workflow) liên hoàn", "Kết nối tuần tự 15 chức năng từ lúc cấu hình sân đến quyết toán ca, chỉ rõ Mô đun và Bảng CSDL."),
        ("Phân quyền chuẩn RBAC & Least Privilege", "Admin tách rời vận hành, Quầy xử lý sự cố cấp 1, Quản lý nghiệm thu mở sân chống gian lận."),
        ("Web Demo tương tác thực tế hoàn chỉnh", "Chạy trên nền Flask + Vue 3 tại http://127.0.0.1:5000, hỗ trợ kiểm thử toàn bộ chức năng.")
    ]
    for b_title, b_desc in bullets:
        p = tf17.add_paragraph()
        p.text = f"✔ {b_title}: {b_desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.font.name = "Segoe UI"
        p.space_before = Pt(10)

    p_end = tf17.add_paragraph()
    p_end.text = "\nCẢM ƠN THẦY ĐẶNG HÙNG VĨ VÀ CÁC BẠN ĐÃ THEO DÕI & GÓP Ý!"
    p_end.font.size = Pt(14)
    p_end.font.bold = True
    p_end.font.color.rgb = RGBColor(56, 189, 248)
    p_end.font.name = "Segoe UI"

    # Save
    prs.save(PPTX_PATH)
    print(f"[OK] PowerPoint upgraded successfully at: {PPTX_PATH} with {len(prs.slides)} slides.")

if __name__ == "__main__":
    create_presentation()
