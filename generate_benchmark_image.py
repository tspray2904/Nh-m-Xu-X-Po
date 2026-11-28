import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_IMG = os.path.join(OUTPUT_DIR, "diagram_benchmark_5_websites.png")

W, H = 2200, 1300
img = Image.new("RGBA", (W, H), (248, 250, 252, 255))
draw = ImageDraw.Draw(img)

def get_font(size, bold=False):
    font_names = [
        "arialbd.ttf" if bold else "arial.ttf",
        "segoeuib.ttf" if bold else "segoeui.ttf",
        "tahomabd.ttf" if bold else "tahoma.ttf"
    ]
    for fn in font_names:
        try:
            return ImageFont.truetype(f"C:/Windows/Fonts/{fn}", size)
        except:
            pass
    return ImageFont.load_default()

f_super = get_font(34, bold=True)
f_sub = get_font(18, bold=False)
f_card_title = get_font(20, bold=True)
f_badge = get_font(13, bold=True)
f_label = get_font(15, bold=True)
f_body = get_font(14, bold=False)
f_footer = get_font(15, bold=False)

# Header
draw.rectangle([(0, 0), (W, 110)], fill=(15, 23, 42, 255))
draw.text((60, 22), "PHÂN TÍCH BENCHMARK 5 WEBSITE ĐẸP & CHUYÊN NGHIỆP NHẤT LIÊN QUAN ĐẾN ĐỀ TÀI", fill=(255, 255, 255), font=f_super)
draw.text((60, 68), "KHẢO SÁT HỆ THỐNG ĐẶT SÂN & QUẢN LÝ THỂ THAO TOÀN CẦU  •  Bài học ứng dụng cho Sân Pickleball 50B Nguyễn Du", fill=(56, 189, 248), font=f_sub)

# 5 Websites Data
websites = [
    {
        "name": "1. CourtReserve (Mỹ)",
        "url": "courtreserve.com",
        "badge": "SaaS Quản lý Sân #1 Toàn cầu",
        "badge_col": (2, 132, 199),
        "ui_ux": "• Dashboard trực quan, bố cục Timeline Grid 30p.\n• Live Court Matrix: Màu sắc phân loại rõ (Trống/Đã đặt/HLV).\n• Trải nghiệm mượt mà cả Desktop và Mobile App.",
        "features": "• Đặt sân theo gói hội viên đa cấp (VIP/Standard).\n• Phân bổ lịch dạy chuyên biệt cho Huấn luyện viên.\n• Điểm danh Kiosk tự động & Bán lẻ POS Pro-Shop.",
        "lesson": "★ ỨNG DỤNG CHO 50B NGUYỄN DU:\nChuẩn hóa lưới Timeline 34 slot 30 phút, phân lập Sân 4 dành riêng HLV, phân quyền nhân viên quầy và quản lý."
    },
    {
        "name": "2. Playbypoint (Mỹ / EU)",
        "url": "playbypoint.com",
        "badge": "Booking Thể thao Siêu tốc",
        "badge_col": (16, 185, 129),
        "ui_ux": "• Thiết kế Mobile-first hiện đại, bo góc mềm mại.\n• Đặt sân siêu tốc chỉ trong 3 chạm (3-tap booking).\n• Hình ảnh sân 3D và hiển thị minh bạch biểu giá.",
        "features": "• Cho phép đặt sân linh hoạt từ 30 phút đến 3 giờ.\n• Tính năng 'Open Play' - chia tiền sân nhóm bạn.\n• Tự động tính giá động theo khung giờ cao điểm.",
        "lesson": "★ ỨNG DỤNG CHO 50B NGUYỄN DU:\nXây dựng quy trình Guest Checkout không cần mật khẩu (OTP), thuật toán cộng dồn giá động giờ vàng 17h-22h."
    },
    {
        "name": "3. The Picklr (Bắc Mỹ)",
        "url": "thepicklr.com",
        "badge": "Chuỗi CLB Pickleball Nhượng quyền",
        "badge_col": (139, 92, 246),
        "ui_ux": "• Phong cách Dark Mode thể thao, sang trọng, cao cấp.\n• Typography đậm nét, hình ảnh sân thi đấu chuẩn quốc tế.\n• Thẻ Hội viên số Digital Membership Pass đẹp mắt.",
        "features": "• Gói thành viên tháng/năm tích hợp ví nạp trả trước.\n• Tích hợp cửa hàng Pro-Shop bán vợt, thuê dụng cụ.\n• Quản lý giải đấu nội bộ và phân hạng trình độ DUPR.",
        "lesson": "★ ỨNG DỤNG CHO 50B NGUYỄN DU:\nXây dựng Cổng Hội viên Member VIP (ví trả trước, voucher), tích hợp module POS giỏ hàng bán nước & cho thuê vợt Joola."
    },
    {
        "name": "4. Sporta / Datsan247 (VN)",
        "url": "sporta.vn • datsan247.com",
        "badge": "Nền tảng Đặt sân Thể thao #1 VN",
        "badge_col": (234, 88, 12),
        "ui_ux": "• Giao diện tiếng Việt tối ưu cho người dùng Việt Nam.\n• Tìm kiếm sân thông minh tích hợp bản đồ Google Maps.\n• Bộ lọc nâng cao theo khu vực (Quận 1, Bến Nghé...).",
        "features": "• Thanh toán tự động qua mã VietQR Pro (xác nhận 3s).\n• Gửi tin nhắn xác nhận vé điện tử QR qua Zalo ZNS.\n• Đặt lịch định kỳ theo tuần cho các câu lạc bộ cơ quan.",
        "lesson": "★ ỨNG DỤNG CHO 50B NGUYỄN DU:\nTích hợp cổng thanh toán VietQR động tạo mã QR tự động nhận diện giao dịch, liên kết bản đồ chỉ đường tới 50B Nguyễn Du."
    },
    {
        "name": "5. Reclub & Match! (Quốc tế)",
        "url": "reclub.co • matchpickleball.com",
        "badge": "Cộng đồng & Xếp hạng Trình độ",
        "badge_col": (225, 29, 72),
        "ui_ux": "• Giao diện mạng xã hội thể thao (Community-driven).\n• Hồ sơ người chơi với huy hiệu thành tích và chỉ số.\n• Cây bảng đấu (Bracket) giải đấu trực quan, sống động.",
        "features": "• Tính năng ghép cặp đấu giao lưu (Matchmaking lobby).\n• Đặt lịch học riêng 1-kèm-1 với HLV có chứng chỉ.\n• Quản lý hợp đồng đào tạo B2B theo mùa giải.",
        "lesson": "★ ỨNG DỤNG CHO 50B NGUYỄN DU:\nÝ tưởng đột phá Ghép cặp đấu (Open Match), quy chế quản lý hợp đồng thuê sân đào tạo cố định cho HLV tự do."
    }
]

# Draw 5 columns
col_w = 400
gap = 22
start_x = 55
card_y = 135
card_h = 1040

for idx, site in enumerate(websites):
    cx = start_x + idx * (col_w + gap)
    
    # Shadow & Card
    draw.rounded_rectangle([(cx + 4, card_y + 4), (cx + col_w + 4, card_y + card_h + 4)], radius=14, fill=(203, 213, 225, 140))
    draw.rounded_rectangle([(cx, card_y), (cx + col_w, card_y + card_h)], radius=14, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    
    # Top banner with category color
    draw.rounded_rectangle([(cx, card_y), (cx + col_w, card_y + 80)], radius=14, fill=site["badge_col"])
    draw.rectangle([(cx, card_y + 40), (cx + col_w, card_y + 80)], fill=site["badge_col"]) # Flatten bottom corners
    
    draw.text((cx + 18, card_y + 14), site["name"], fill=(255, 255, 255), font=f_card_title)
    draw.text((cx + 18, card_y + 46), site["url"], fill=(241, 245, 249), font=f_badge)
    
    # Badge Pill
    pill_w = len(site["badge"]) * 8 + 24
    draw.rounded_rectangle([(cx + 18, card_y + 95), (cx + 18 + pill_w, card_y + 120)], radius=6, fill=(241, 245, 249), outline=site["badge_col"], width=1)
    draw.text((cx + 26, card_y + 100), site["badge"], fill=site["badge_col"], font=f_badge)

    # Section 1: UI/UX
    draw.text((cx + 18, card_y + 140), "🎨 THIẾT KẾ GIAO DIỆN & TRẢI NGHIỆM (UI/UX):", fill=(15, 23, 42), font=f_label)
    draw.text((cx + 18, card_y + 168), site["ui_ux"], fill=(71, 85, 105), font=f_body)

    # Section 2: Features
    draw.text((cx + 18, card_y + 360), "⚡ TÍNH NĂNG ĐẶT SÂN & VẬN HÀNH NỔI BẬT:", fill=(15, 23, 42), font=f_label)
    draw.text((cx + 18, card_y + 388), site["features"], fill=(71, 85, 105), font=f_body)

    # Section 3: Takeaway / Lesson for 50B Nguyen Du
    lesson_box_y = card_y + 600
    lesson_box_h = 420
    draw.rounded_rectangle([(cx + 14, lesson_box_y), (cx + col_w - 14, lesson_box_y + lesson_box_h)], radius=10, fill=(248, 250, 252), outline=site["badge_col"], width=2)
    
    # Inner header
    draw.rounded_rectangle([(cx + 14, lesson_box_y), (cx + col_w - 14, lesson_box_y + 36)], radius=10, fill=site["badge_col"])
    draw.rectangle([(cx + 14, lesson_box_y + 20), (cx + col_w - 14, lesson_box_y + 36)], fill=site["badge_col"])
    draw.text((cx + 24, lesson_box_y + 8), "BÀI HỌC KẾ THỪA CHO 50B NGUYỄN DU", fill=(255, 255, 255), font=f_badge)
    
    draw.text((cx + 24, lesson_box_y + 50), site["lesson"].replace("★ ỨNG DỤNG CHO 50B NGUYỄN DU:\n", ""), fill=(15, 23, 42), font=f_body)

# Bottom note
draw.rectangle([(50, H - 90), (W - 50, H - 20)], fill=(241, 245, 249), outline=(203, 213, 225), width=1)
draw.text((70, H - 75), "★ TỔNG KẾT BENCHMARK: Hệ thống sân 50B Nguyễn Du chắt lọc những tinh hoa công nghệ thể thao hàng đầu:", fill=(15, 23, 42), font=f_label)
draw.text((70, H - 50), "Timeline Grid (CourtReserve) + Đặt nhanh OTP (Playbypoint) + Cổng Hội viên & POS (The Picklr) + VietQR động (Sporta) + Matchmaking (Reclub).", fill=(71, 85, 105), font=f_footer)

img.save(OUT_IMG)
print(f"Generated Benchmark 5 Websites successfully at: {OUT_IMG}")
