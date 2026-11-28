import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"

def get_fonts():
    try:
        f_title = ImageFont.truetype("arialbd.ttf", 26)
        f_head = ImageFont.truetype("arialbd.ttf", 18)
        f_sub = ImageFont.truetype("arialbd.ttf", 14)
        f_text = ImageFont.truetype("arial.ttf", 13)
        f_small = ImageFont.truetype("arial.ttf", 11)
    except:
        f_title = f_head = f_sub = f_text = f_small = ImageFont.load_default()
    return f_title, f_head, f_sub, f_text, f_small

def draw_arrow(draw, p1, p2, color=(2, 132, 199), width=3):
    # p1 is start, p2 is end
    draw.line([p1, p2], fill=color, width=width)
    # arrow head at p2
    x2, y2 = p2
    x1, y1 = p1
    if x2 > x1: # pointing right
        draw.polygon([(x2, y2), (x2 - 10, y2 - 6), (x2 - 10, y2 + 6)], fill=color)
    elif y2 > y1: # pointing down
        draw.polygon([(x2, y2), (x2 - 6, y2 - 10), (x2 + 6, y2 - 10)], fill=color)
    elif x2 < x1: # pointing left
        draw.polygon([(x2, y2), (x2 + 10, y2 - 6), (x2 + 10, y2 + 6)], fill=color)
    elif y2 < y1: # pointing up
        draw.polygon([(x2, y2), (x2 - 6, y2 + 10), (x2 + 6, y2 + 10)], fill=color)

# ==============================================================================
# 1. ARCHITECTURE DIAGRAM
# ==============================================================================
def create_architecture_diagram():
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title, f_head, f_sub, f_text, f_small = get_fonts()

    # Header Banner
    draw.rectangle([0, 0, w, 70], fill=(15, 23, 42))
    draw.text((40, 20), "KIẾN TRÚC TỔNG THỂ HỆ THỐNG — SÂN PICKLEBALL 50B NGUYỄN DU", font=f_title, fill=(255, 255, 255))

    # Layer 1: Client Portals (4 Cổng)
    draw.rectangle([40, 90, w - 40, 240], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((60, 100), "TẦNG TRUY CẬP (CLIENT PORTALS - 4 CỔNG TRUY CẬP)", font=f_head, fill=(2, 132, 199))

    portals = [
        ("CỔNG KHÁCH HÀNG (/)", "Guest Checkout & Member VIP\nLịch biểu ma trận, Đặt 30p-2h\nTra cứu vé QR, Bảng giá", (2, 132, 199)),
        ("CỔNG VẬN HÀNH (/staff)", "Nhân viên ca trực & POS\nLive Court Matrix, Quét QR\nKhóa khẩn cấp sự cố, POS đơn", (16, 185, 129)),
        ("CỔNG QUẢN LÝ (/manager)", "Chủ sân & Quản lý điều hành\nDoanh thu, Tỷ lệ lấp đầy\nQuản lý Sân 4 HLV, Nghiệm thu", (217, 119, 6)),
        ("CỔNG QUẢN TRỊ (/admin)", "Admin Kỹ Thuật (Least Privilege)\nQuản lý tài khoản, RBAC matrix\nAudit Logs realtime, API config", (225, 29, 72))
    ]
    card_w = 340
    gap = 33
    for i, (p_title, p_desc, p_color) in enumerate(portals):
        cx = 60 + i * (card_w + gap)
        draw.rounded_rectangle([cx, 135, cx + card_w, 225], radius=8, fill=(241, 245, 249), outline=p_color, width=2)
        draw.text((cx + 12, 142), p_title, font=f_sub, fill=p_color)
        draw.text((cx + 12, 168), p_desc, font=f_text, fill=(51, 65, 85))

    # Down Arrows from Portals to Backend
    for i in range(4):
        cx = 60 + i * (card_w + gap) + card_w // 2
        draw_arrow(draw, (cx, 240), (cx, 280), (100, 116, 139), 2)

    # Layer 2: Application / API Layer
    draw.rectangle([40, 280, w - 40, 480], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((60, 290), "TẦNG NGHIỆP VỤ & DỊCH VỤ (APPLICATION & SERVICE LAYER)", font=f_head, fill=(15, 23, 42))

    services = [
        ("Xác Thực & Phân Quyền", "RBAC Engine, JWT / Sessions, Phân quyền Least Privilege"),
        ("Booking & Schedule Engine", "Tính giá động theo block 30p, Giờ vàng 17h-21h, Khóa slot tạm"),
        ("POS Retail & Inventory", "Giỏ hàng đa sản phẩm, Trừ kho thời gian thực, Quản lý ca trực"),
        ("Incident & Compensation", "Khóa khẩn cấp 30s, Cấp voucher tự động, Chống nhân viên gian lận"),
        ("Coach & Court Allocation", "Sân 4 chuyên biệt đào tạo, HLV Cơ hữu vs Hợp đồng B2B 24h")
    ]
    s_w = 280
    s_gap = 20
    for i, (s_title, s_desc) in enumerate(services):
        sx = 60 + i * (s_w + s_gap)
        draw.rounded_rectangle([sx, 330, sx + s_w, 460], radius=8, fill=(248, 250, 252), outline=(203, 213, 225), width=2)
        draw.text((sx + 10, 340), s_title, font=f_sub, fill=(2, 132, 199))
        draw.text((sx + 10, 370), s_desc, font=f_text, fill=(71, 85, 105))

    # Down Arrows from App to Data / Integrations
    draw_arrow(draw, (500, 480), (500, 520), (100, 116, 139), 2)
    draw_arrow(draw, (1100, 480), (1100, 520), (100, 116, 139), 2)

    # Layer 3 Left: Database Layer
    draw.rectangle([40, 520, 850, 850], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((60, 535), "TẦNG DỮ LIỆU CHUẨN HÓA (DATABASE LAYER - 7 PHÂN HỆ)", font=f_head, fill=(15, 23, 42))

    db_modules = [
        ("Tài khoản & Hội viên", "roles, users, memberships"),
        ("Cơ sở & Sân bãi", "branches, courts, price_rules"),
        ("Đặt sân & Lịch biểu", "bookings, booking_slots"),
        ("Bán hàng POS & Ca trực", "products, pos_orders, pos_order_items, staff_shifts"),
        ("Sân đào tạo & HLV", "classes, freelance_coach_contracts"),
        ("Sự cố & Đền bù", "facility_incidents, vouchers"),
        ("Thanh toán & Kiểm toán", "payment_transactions, audit_logs")
    ]
    for i, (m_title, m_desc) in enumerate(db_modules):
        my = 575 + i * 38
        draw.rectangle([60, my, 830, my + 32], fill=(241, 245, 249), outline=(226, 232, 240))
        draw.text((75, my + 7), f"• {m_title}:", font=f_sub, fill=(2, 132, 199))
        draw.text((270, my + 8), m_desc, font=f_text, fill=(51, 65, 85))

    # Layer 3 Right: External Integrations
    draw.rectangle([890, 520, w - 40, 850], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((910, 535), "TẦNG TÍCH HỢP NGOẠI VI (EXTERNAL SERVICES)", font=f_head, fill=(16, 185, 129))

    integrations = [
        ("Cổng Thanh Toán Trực Tuyến", "VietQR Pro (Mã động kèm mã đơn), MoMo, VNPay Gateway.\nXử lý tức thời qua Webhook IPN, hoàn tiền tự động."),
        ("Dịch Vụ Thông Báo & Vé Điện Tử", "Zalo ZNS, SMS Brandname, Email.\nGửi mã OTP xác thực, gửi vé QR check-in vào sân."),
        ("Bản Đồ Định Vị & OAuth", "Google Maps dẫn đường đến 50B Nguyễn Du.\nĐăng nhập nhanh 1 chạm bằng Google / Facebook.")
    ]
    for i, (in_title, in_desc) in enumerate(integrations):
        iy = 585 + i * 85
        draw.rounded_rectangle([910, iy, w - 60, iy + 75], radius=6, fill=(236, 253, 245), outline=(16, 185, 129), width=1)
        draw.text((925, iy + 8), in_title, font=f_sub, fill=(6, 78, 59))
        draw.text((925, iy + 32), in_desc, font=f_text, fill=(51, 65, 85))

    path = os.path.join(OUTPUT_DIR, "diagram_architecture.png")
    img.save(path, quality=95)
    print("Saved architecture diagram to:", path)

# ==============================================================================
# 2. WORKFLOW: BOOKING & TIMING
# ==============================================================================
def create_booking_workflow():
    w, h = 1600, 750
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title, f_head, f_sub, f_text, f_small = get_fonts()

    draw.rectangle([0, 0, w, 70], fill=(15, 23, 42))
    draw.text((40, 20), "QUY TRÌNH ĐẶT SÂN TÙY CHỈNH THỜI GIAN & THANH TOÁN ONLINE", font=f_title, fill=(255, 255, 255))

    # Flowchart Blocks (Horizontal Layout)
    steps = [
        ("1. Chọn Sân & Khung Giờ", "Khách chọn Sân (1, 2, 3)\nChọn Giờ bắt đầu (06h-21h30)\nChọn Thời lượng (30p/1h/1h30p/2h)\n* Sân 4 dành riêng HLV", (2, 132, 199)),
        ("2. Tính Giá Động & Khóa Tạm", "Hệ thống tính tiền từng block 30p:\n• Giờ Vàng (17h-21h): 100k/30p\n• Giờ thường: 60k-75k/30p\nKhóa tạm slot 5 phút (Redis Lock)", (15, 23, 42)),
        ("3. Phân Nhánh Khách Hàng", "GUEST: Nhập Tên + SĐT nhận mã\nMEMBER: Đăng nhập ví nội bộ\nƯu đãi Gold (-10%)\nÁp dụng voucher đền bù (-100k)", (217, 119, 6)),
        ("4. Thực Hiện Thanh Toán", "GUEST: Quét VietQR Pro / MoMo\nMEMBER: Trừ số dư ví trả trước\nWebhook (IPN) xác nhận tức thì\nChuyển trạng thái CONFIRMED", (16, 185, 129)),
        ("5. Xuất Vé QR & Check-in", "Sinh mã vé QR Check-in\nGửi SMS / Zalo ZNS cho khách\nKhách đến sân quét QR tại quầy\nNhân viên đón vào sân thi đấu", (124, 58, 237))
    ]

    block_w = 265
    gap = 45
    for i, (s_title, s_desc, s_color) in enumerate(steps):
        bx = 45 + i * (block_w + gap)
        by = 130
        draw.rounded_rectangle([bx, by, bx + block_w, by + 230], radius=10, fill=(255, 255, 255), outline=s_color, width=2)
        # Header inside box
        draw.rounded_rectangle([bx, by, bx + block_w, by + 40], radius=8, fill=s_color)
        draw.rectangle([bx, by + 30, bx + block_w, by + 40], fill=s_color)
        draw.text((bx + 10, by + 10), s_title, font=f_sub, fill=(255, 255, 255))
        draw.text((bx + 12, by + 55), s_desc, font=f_text, fill=(51, 65, 85))

        # Connecting Arrow to next step
        if i < 4:
            arrow_start = (bx + block_w, by + 115)
            arrow_end = (bx + block_w + gap, by + 115)
            draw_arrow(draw, arrow_start, arrow_end, (2, 132, 199), 3)

    # Bottom Details / Exception Handling box
    draw.rounded_rectangle([45, 400, w - 45, 700], radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=2)
    draw.text((70, 420), "CÁC NGUYÊN TẮC NGHIỆP VỤ & XỬ LÝ NGOẠI LỆ (BUSINESS RULES):", font=f_head, fill=(15, 23, 42))

    rules = [
        ("Chống trùng lịch (Anti-Overbooking):", "Áp dụng Transaction Isolation và kiểm tra xung đột thời gian (start_time < new_end_time AND end_time > new_start_time). Hai khách cùng bấm trong 1 giây, người thanh toán trước chiếm slot."),
        ("Khách Vãng Lai (Guest Checkout):", "Không bắt buộc tạo tài khoản mật khẩu nhằm đạt tỷ lệ chuyển đổi cao nhất. Bắt buộc thanh toán trước 100% qua cổng trực tuyến để tránh tình trạng 'đặt ảo' bỏ sân."),
        ("Thành Viên Thân Thiết (Member VIP):", "Được ưu tiên giữ slot, hưởng chiết khấu theo hạng thẻ (Silver 5%, Gold 10%, Diamond 15%), được quyền hủy/đổi lịch chủ động trước giờ chơi và dùng tiền hoàn vào ví nội bộ."),
        ("Quy chế Hủy & Hoàn tiền:", "Khách tự hủy trước 24 giờ: Hoàn 100% vào Ví tín dụng. Hủy từ 12-24 giờ: Phạt 30% phí hủy. Hủy dưới 12 giờ hoặc No-show: Mất 100% tiền sân.")
    ]
    for i, (r_title, r_desc) in enumerate(rules):
        ry = 460 + i * 55
        draw.text((70, ry), f"• {r_title}", font=f_sub, fill=(2, 132, 199))
        draw.text((370, ry), r_desc, font=f_text, fill=(51, 65, 85))

    path = os.path.join(OUTPUT_DIR, "diagram_workflow_booking.png")
    img.save(path, quality=95)
    print("Saved booking workflow to:", path)

# ==============================================================================
# 3. WORKFLOW: INCIDENT & EMERGENCY LOCK
# ==============================================================================
def create_incident_workflow():
    w, h = 1600, 750
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title, f_head, f_sub, f_text, f_small = get_fonts()

    draw.rectangle([0, 0, w, 70], fill=(225, 29, 72))
    draw.text((40, 20), "QUY TRÌNH XỬ LÝ SỰ CỐ CƠ SỞ VẬT CHẤT ĐỘT XUẤT (FIRST RESPONDER)", font=f_title, fill=(255, 255, 255))

    steps = [
        ("Bước 1: Tiếp Nhận & Khóa Sân", "Người làm: Nhân viên trực ca\n• Phát hiện đứt lưới, hỏng đèn, đọng nước\n• Nhấp chọn sân -> Bấm KHÓA KHẨN CẤP\n• Sân đóng slot trên Web trong 30 giây\n• BẮT BUỘC: Chụp ảnh hiện trường", (225, 29, 72)),
        ("Bước 2: Phân Loại Mức Độ", "Người làm: Nhân viên trực ca\n• Sự cố nhẹ (<15 phút: đứt cáp lưới dự phòng,\n  lau nước trơn): Nhân viên tự sửa tại chỗ\n• Sự cố nặng (chập điện, rách thảm):\n  Chuyển sang Bước 3 & Bước 4", (217, 119, 6)),
        ("Bước 3: Điều Phối Khách Ảnh Hưởng", "Hệ thống tự động hỗ trợ:\n• Có sân trống khác: Đổi sân 1-click\n• Hết sân trống: Kích hoạt Hủy bất khả kháng\n• Tự động hoàn tiền 100% qua cổng TT\n• Tặng Voucher đền bù 50% cho khách", (2, 132, 199)),
        ("Bước 4: Báo Cáo & Nghiệm Thu", "Nhân viên gửi Ticket -> App Quản lý\n• Quản lý nhận cảnh báo tức thì\n• Điều thợ sửa chữa/bảo trì chuyên nghiệp\n• Nghiệm thu xong -> Quản lý bấm MỞ LẠI SÂN\n• Ghi nhật ký vào Audit Logs", (16, 185, 129))
    ]

    card_w = 345
    gap = 45
    for i, (s_title, s_desc, s_color) in enumerate(steps):
        bx = 55 + i * (card_w + gap)
        by = 130
        draw.rounded_rectangle([bx, by, bx + card_w, by + 250], radius=10, fill=(255, 255, 255), outline=s_color, width=2)
        draw.rounded_rectangle([bx, by, bx + card_w, by + 40], radius=8, fill=s_color)
        draw.rectangle([bx, by + 30, bx + card_w, by + 40], fill=s_color)
        draw.text((bx + 12, by + 10), s_title, font=f_sub, fill=(255, 255, 255))
        draw.text((bx + 12, by + 55), s_desc, font=f_text, fill=(51, 65, 85))

        if i < 3:
            arrow_start = (bx + card_w, by + 125)
            arrow_end = (bx + card_w + gap, by + 125)
            draw_arrow(draw, arrow_start, arrow_end, (225, 29, 72), 3)

    # Bottom Anti-Abuse Controls Box
    draw.rounded_rectangle([55, 420, w - 55, 700], radius=10, fill=(255, 241, 242), outline=(225, 29, 72), width=2)
    draw.text((80, 440), "CƠ CHẾ KIỂM SOÁT RỦI RO & CHỐNG NHÂN VIÊN LẠM QUYỀN (ANTI-ABUSE CONTROLS):", font=f_head, fill=(159, 18, 57))

    controls = [
        ("Rủi ro thực tế:", "Nhân viên có thể thông đồng với bạn bè, bấm nút 'Khóa sự cố giả' vào giờ vàng (18h-20h) để giữ sân riêng chơi miễn phí hoặc cho thuê ngoài lấy tiền mặt bỏ túi."),
        ("1. Bắt buộc ảnh chụp hiện trường:", "Khi bấm Khóa khẩn cấp, phần mềm kích hoạt camera điện thoại/quầy yêu cầu chụp ảnh trực tiếp tại sân, không cho phép chọn ảnh cũ có sẵn trong thư viện."),
        ("2. Giới hạn thời gian khóa của Staff:", "Nhân viên chỉ có quyền khóa tạm tối đa 2 tiếng. Muốn đóng sân cả ngày hoặc chuyển sang chế độ Bảo trì dài hạn bắt buộc phải có tài khoản Quản lý (Manager) phê duyệt."),
        ("3. Cảnh báo thời gian thực & Camera đối soát:", "Mỗi khi phát sinh lệnh khóa khẩn cấp, hệ thống tự động bắn Notification về điện thoại của Quản lý để kiểm tra chéo qua hệ thống Camera an ninh của sân.")
    ]
    for i, (c_title, c_desc) in enumerate(controls):
        cy = 480 + i * 50
        draw.text((80, cy), f"• {c_title}", font=f_sub, fill=(225, 29, 72))
        draw.text((370, cy), c_desc, font=f_text, fill=(76, 5, 25))

    path = os.path.join(OUTPUT_DIR, "diagram_workflow_incident.png")
    img.save(path, quality=95)
    print("Saved incident workflow to:", path)

# ==============================================================================
# 4. WORKFLOW: POS RETAIL & COACH ALLOCATION
# ==============================================================================
def create_pos_coach_workflow():
    w, h = 1600, 750
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title, f_head, f_sub, f_text, f_small = get_fonts()

    draw.rectangle([0, 0, w, 70], fill=(16, 185, 129))
    draw.text((40, 20), "QUY TRÌNH POS BÁN HÀNG THEO ĐƠN & ĐIỀU PHỐI SÂN 4 DÀNH RIÊNG HLV", font=f_title, fill=(255, 255, 255))

    # Left: POS Workflow
    draw.rectangle([40, 90, 770, 710], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((60, 110), "1. QUY TRÌNH BÁN HÀNG POS THEO GIỎ ĐƠN (ORDER-BASED POS)", font=f_head, fill=(16, 185, 129))

    pos_steps = [
        ("1. Thêm Món Vào Giỏ Hàng", "Nhân viên chọn nước (Lavie, Revive), phụ kiện (quấn cán, bóng Franklin X-40), thuê vợt Carbon Joola T700. Món được đẩy vào Giỏ hàng hiện tại."),
        ("2. Điều Chỉnh Số Lượng & Ghi Chú", "Dễ dàng tăng giảm số lượng (+ / -), xóa món. Gắn kèm thông tin: Gắn vào Sân 1/Sân 2 hoặc Khách lẻ mua mang đi."),
        ("3. Chọn Phương Thức Thanh Toán", "Hỗ trợ linh hoạt: Tiền mặt (Cash), Chuyển khoản VietQR động (khách quét tại quầy), hoặc Trừ trực tiếp vào Ví hội viên của khách."),
        ("4. Xuất Hóa Đơn & Trừ Tồn Kho", "Bấm 'Xuất Hóa Đơn' -> Hệ thống sinh mã hóa đơn #POS-xxx, tự động trừ số lượng tồn kho trong database, in bill giao khách."),
        ("5. Bàn Giao & Chốt Ca Trực", "Cuối ca, nhân viên đối soát tổng tiền mặt, tiền chuyển khoản. Phần mềm tính chênh lệch quỹ và tạo biên bản chốt ca giao ca sau.")
    ]
    for i, (pt, pd) in enumerate(pos_steps):
        py = 150 + i * 105
        draw.rounded_rectangle([60, py, 750, py + 92], radius=8, fill=(240, 253, 250), outline=(16, 185, 129), width=2)
        draw.text((75, py + 10), pt, font=f_sub, fill=(13, 148, 136))
        draw.text((75, py + 35), pd, font=f_text, fill=(51, 65, 85))

    # Right: Coach Court 4 Workflow
    draw.rectangle([830, 90, w - 40, 710], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((850, 110), "2. QUY CHẾ VẬN HÀNH SÂN 4 (DÀNH RIÊNG HUẤN LUYỆN VIÊN)", font=f_head, fill=(124, 58, 237))

    coach_steps = [
        ("Mục Đích & Trang Bị Sân 4", "Sân 4 là sân chuyên biệt dành riêng cho đào tạo kỹ thuật, trang bị máy bắn bóng tự động và lưới phụ. KHÔNG mở bán theo lượt lẻ cho khách vãng lai."),
        ("HLV Cơ Hữu (Coach Phạm - In-house)", "Thuộc nhân sự biên chế sân. Quản lý tạo lớp Nhập môn K12 (18h-19h30 Ba-Năm-Bảy). Hệ thống TỰ ĐỘNG KHÓA CỐ ĐỊNH Sân 4. HLV hưởng lương + hoa hồng buổi dạy."),
        ("HLV Tự Do (Coach Hoàng - B2B Partner)", "Là Khách hàng Đối tác B2B. Thuê cố định slot 19h30-21h Hai-Tư-Sáu để dạy học trò riêng. Ký hợp đồng tháng, đặt cọc tối thiểu 30-50%."),
        ("Quy Chế Báo Hủy Sân B2B", "HLV B2B phải báo hủy slot trước ít nhất 24 giờ qua app -> Tiền giờ được hoàn vào Ví cấn trừ. Hệ thống tự động nhả slot mở bán Flash Sale cho khách lẻ."),
        ("Chế Tài Hủy Trễ & Phạt No-show", "Hủy dưới 24 giờ hoặc bỏ sân không đến: Phạt 100% tiền sân. Vi phạm quá 3 lần/tháng sẽ bị tước đặc quyền thuê sân cố định.")
    ]
    for i, (ct, cd) in enumerate(coach_steps):
        cy = 150 + i * 105
        draw.rounded_rectangle([850, cy, w - 60, cy + 92], radius=8, fill=(250, 245, 255), outline=(147, 51, 234), width=2)
        draw.text((865, cy + 10), ct, font=f_sub, fill=(126, 34, 206))
        draw.text((865, cy + 35), cd, font=f_text, fill=(51, 65, 85))

    path = os.path.join(OUTPUT_DIR, "diagram_workflow_pos_coach.png")
    img.save(path, quality=95)
    print("Saved POS & Coach workflow to:", path)

if __name__ == "__main__":
    create_architecture_diagram()
    create_booking_workflow()
    create_incident_workflow()
    create_pos_coach_workflow()
