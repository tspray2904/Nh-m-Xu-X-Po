import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_IMG = os.path.join(OUTPUT_DIR, "diagram_workflow_function_database.png")

# Image dimensions
W, H = 2200, 1350
img = Image.new("RGBA", (W, H), (248, 250, 252, 255)) # Soft slate background
draw = ImageDraw.Draw(img)

# Fonts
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
f_title = get_font(26, bold=True)
f_subtitle = get_font(18, bold=False)
f_box_title = get_font(18, bold=True)
f_box_desc = get_font(14, bold=False)
f_tag = get_font(13, bold=True)
f_db = get_font(13, bold=True)
f_note = get_font(15, bold=False)

# Header
draw.rectangle([(0, 0), (W, 110)], fill=(15, 23, 42, 255))
draw.text((60, 22), "SƠ ĐỒ LUỒNG CÔNG VIỆC KẾT NỐI CHỨC NĂNG VÀ ÁNH XẠ TRUY VẤN CƠ SỞ DỮ LIỆU", fill=(255, 255, 255), font=f_super)
draw.text((60, 68), "HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU  •  Chuẩn hóa End-to-End Workflow & Database Query Mapping", fill=(56, 189, 248), font=f_subtitle)

# Legend / Note at the top-right
legend_y = 125
draw.rectangle([(50, legend_y), (W - 50, legend_y + 45)], fill=(255, 255, 255), outline=(226, 232, 240), width=1)
draw.text((70, legend_y + 12), "CHÚ THÍCH PHÂN HỆ (MODULES):", fill=(71, 85, 105), font=f_tag)

legend_items = [
    ("Module Khách hàng (Portal A)", (2, 132, 199)),
    ("Module Quầy / Tiếp tân (Portal B)", (16, 185, 129)),
    ("Module Huấn luyện viên (Portal C)", (139, 92, 246)),
    ("Module Quản lý cơ sở (Portal D)", (234, 88, 12)),
    ("Module Quản trị Admin", (225, 29, 72)),
    ("Truy vấn Bảng CSDL (DB Table)", (15, 23, 42))
]
cur_lx = 360
for text, col in legend_items:
    draw.rounded_rectangle([(cur_lx, legend_y + 10), (cur_lx + 20, legend_y + 30)], radius=4, fill=col)
    draw.text((cur_lx + 28, legend_y + 12), text, fill=(51, 65, 85), font=f_tag)
    cur_lx += len(text) * 9 + 45

# Draw Box function
def draw_step_box(x, y, w, h, step_no, title, module_name, mod_col, db_query, desc_text, is_oval=False):
    # Shadow
    draw.rounded_rectangle([(x + 4, y + 4), (x + w + 4, y + h + 4)], radius=12, fill=(203, 213, 225, 150))
    # Box
    if is_oval:
        draw.ellipse([(x, y), (x + w, y + h)], fill=(255, 255, 255), outline=mod_col, width=3)
    else:
        draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=12, fill=(255, 255, 255), outline=mod_col, width=2)
    
    # Header tag for Module
    tag_w = len(module_name) * 8 + 20
    draw.rounded_rectangle([(x + 12, y + 10), (x + 12 + tag_w, y + 30)], radius=6, fill=mod_col)
    draw.text((x + 20, y + 12), module_name, fill=(255, 255, 255), font=f_tag)

    # Step No & Title
    draw.text((x + 15, y + 38), f"#{step_no}. {title}", fill=(15, 23, 42), font=f_box_title)
    
    # Description
    draw.text((x + 15, y + 68), desc_text, fill=(71, 85, 105), font=f_box_desc)

    # Database query badge
    db_bg = (241, 245, 249)
    draw.rounded_rectangle([(x + 12, y + h - 36), (x + w - 12, y + h - 10)], radius=6, fill=db_bg, outline=(203, 213, 225), width=1)
    draw.text((x + 20, y + h - 32), f"💾 DB: {db_query}", fill=(15, 23, 42), font=f_db)

# Arrow Drawing
def draw_arrow(start_pt, end_pt, col=(100, 116, 139), label=""):
    x1, y1 = start_pt
    x2, y2 = end_pt
    draw.line([start_pt, end_pt], fill=col, width=3)
    
    # Arrow head
    import math
    angle = math.atan2(y2 - y1, x2 - x1)
    arrow_len = 14
    arrow_angle = math.pi / 6
    p1 = (x2 - arrow_len * math.cos(angle - arrow_angle), y2 - arrow_len * math.sin(angle - arrow_angle))
    p2 = (x2 - arrow_len * math.cos(angle + arrow_angle), y2 - arrow_len * math.sin(angle + arrow_angle))
    draw.polygon([end_pt, p1, p2], fill=col)

    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        draw.text((mx + 6, my - 16), label, fill=col, font=f_tag)

def draw_corner_arrow(points, col=(100, 116, 139), label=""):
    for i in range(len(points) - 1):
        if i == len(points) - 2:
            draw_arrow(points[i], points[i+1], col=col, label=label if i==0 else "")
        else:
            draw.line([points[i], points[i+1]], fill=col, width=3)

# -----------------
# LAYOUT DEFINITIONS
# Row 1: Khởi tạo, cấu hình, chuẩn bị (Y: 200 - 350)
# Row 2: Khách đặt sân & Thanh toán (Y: 420 - 570)
# Row 3: Check-in, Bán hàng & Sự cố sân (Y: 650 - 800)
# Row 4: Đổi sân, Nghiệm thu & Kết thúc ca (Y: 880 - 1030)
# Row 5: Báo cáo & Kiểm toán hệ thống (Y: 1100 - 1250)
# -----------------

# BOX 1: Cấu hình bảng giá sân
draw_step_box(70, 200, 370, 145, "1", "Cấu hình Sân & Bảng giá", "Quản lý cơ sở", (234, 88, 12),
              "INSERT/UPDATE courts, price_rules", "Thiết lập sân 1-4, quy định giờ vàng\n17h-22h (250k/h), Sân 4 đào tạo HLV.")

# BOX 2: Phân quyền & Quản lý User
draw_step_box(510, 200, 370, 145, "2", "Cấp quyền & Quản trị TK", "Quản trị Admin", (225, 29, 72),
              "INSERT users, roles, user_roles", "Khởi tạo TK Lễ tân, Thu ngân, HLV;\nÁp dụng Least Privilege không cấp đặt sân.")

# BOX 3: Đăng ký lịch đào tạo Sân 4
draw_step_box(950, 200, 370, 145, "3", "Khóa lịch Đào tạo Sân 4", "Huấn luyện viên", (139, 92, 246),
              "INSERT/SELECT coach_schedules, contracts", "Lên lịch dạy lớp K12 cố định hoặc HĐ\nB2B thuê định kỳ, tự động khóa Sân 4.")

# BOX 4: Mở ca trực tiếp tân
draw_step_box(1390, 200, 370, 145, "4", "Mở ca trực & Tiền đầu ca", "Nhân viên quầy", (16, 185, 129),
              "INSERT shifts, SELECT bookings", "Lễ tân đăng nhập ca trực, khai báo\ntiền đầu ca, tải lịch đặt sân ngày.")

# BOX 5: Tra cứu & Đặt sân (Online/Quầy)
draw_step_box(1390, 420, 370, 145, "5", "Tra cứu & Đặt sân linh hoạt", "Khách hàng / Quầy", (2, 132, 199),
              "SELECT courts, bookings, price_rules", "Xem timeline trực quan, chọn 30p-2h;\nKhách vãng lai OTP / Hội viên dùng ví.")

# BOX 6: Thanh toán & Khóa giữ sân
draw_step_box(950, 420, 370, 145, "6", "Thanh toán & Xuất mã QR", "Hệ thống Cổng TT", (2, 132, 199),
              "INSERT bookings (status='CONFIRMED')", "VietQR tự động nhận tiền qua Webhook;\nTrừ số dư ví hội viên, tạo mã QR 8 ký tự.")

# BOX 7: Gửi thông báo vé điện tử
draw_step_box(510, 420, 370, 145, "7", "Gửi vé QR qua Zalo/SMS", "Hệ thống Notification", (2, 132, 199),
              "SELECT bookings, users; audit_logs", "Gửi link vé điện tử QR check-in qua\nZalo ZNS, nhắc lịch thi đấu tự động.")

# BOX 8: Khách đến sân Check-in QR
draw_step_box(70, 420, 370, 145, "8", "Quét QR Check-in vào sân", "Nhân viên quầy", (16, 185, 129),
              "UPDATE bookings (status='CHECKED_IN')", "Khách quét QR tại quầy; hệ thống bật đèn\nsân, chuyển trạng thái sân sang Đang chơi.")

# BOX 9: Bán hàng POS & Thuê vợt
draw_step_box(70, 670, 370, 145, "9", "Bán hàng POS theo giỏ hàng", "Thu ngân quầy", (16, 185, 129),
              "INSERT pos_orders, items; UPDATE products", "Chọn nhiều mặt hàng: nước ngọt, bóng, vợt;\nIn bill nhiệt tức thì, trừ tồn kho kho bãi.")

# BOX 10: Xử lý sự cố sân khẩn cấp
draw_step_box(510, 670, 370, 145, "10", "Khóa sân khẩn cấp (Sự cố)", "Nhân viên trực ca", (16, 185, 129),
              "INSERT incidents; UPDATE courts='MAINTENANCE'", "Sự cố lưới rách, mất điện; Nhân viên\nkhóa sân 30s không để khách vào.")

# BOX 11: Đổi sân hoặc Bồi thường Voucher
draw_step_box(950, 670, 370, 145, "11", "Đổi sân / Hoàn Voucher", "Quầy & Quản lý", (234, 88, 12),
              "UPDATE bookings; INSERT vouchers", "1-click đổi khách sang sân trống tương đương\nhoặc hoàn 100% tiền + tặng voucher 50k.")

# BOX 12: Nghiệm thu & Mở lại sân
draw_step_box(1390, 670, 370, 145, "12", "Nghiệm thu & Mở lại sân", "Quản lý cơ sở", (234, 88, 12),
              "UPDATE incidents='RESOLVED', courts='ACTIVE'", "Quản lý kiểm tra sân đã sửa chữa xong,\nphê duyệt mở lại; nhân viên KHÔNG tự ý mở.")

# BOX 13: Đóng ca trực & Kết quỹ
draw_step_box(1390, 920, 370, 145, "13", "Đóng ca & Kết quỹ tiền mặt", "Thu ngân quầy", (16, 185, 129),
              "UPDATE shifts (cash_end, diff, closed_at)", "Đếm tiền mặt thực tế đối chiếu phần mềm,\nghi nhận chênh lệch, bàn giao ca tiếp.")

# BOX 14: Báo cáo Doanh thu & Lấp đầy
draw_step_box(950, 920, 370, 145, "14", "Báo cáo Doanh thu & Tỉ lệ lấp đầy", "Quản lý cơ sở", (234, 88, 12),
              "SELECT bookings, pos_orders, shifts", "Thống kê doanh thu tiền sân + F&B,\ntỉ lệ lấp đầy giờ vàng 50B Nguyễn Du.")

# BOX 15: Kiểm toán hệ thống & Lưu vết
draw_step_box(510, 920, 370, 145, "15", "Kiểm toán & Giám sát Audit Log", "Quản trị Admin", (225, 29, 72),
              "SELECT audit_logs, users; BACKUP DB", "Kiểm tra toàn bộ vết truy cập IP, hành động\nnhân viên sửa đổi; sao lưu CSDL định kỳ.")

# -----------------
# CONNECTING ARROWS
# -----------------
# 1 -> 4
draw_arrow((440, 272), (510, 272), col=(100, 116, 139), label="Sẵn sàng")
draw_arrow((880, 272), (950, 272), col=(100, 116, 139), label="Tài khoản")
draw_arrow((1320, 272), (1390, 272), col=(100, 116, 139), label="Lịch Sân 4")

# 4 -> 5
draw_arrow((1575, 345), (1575, 420), col=(16, 185, 129), label="Mở tiếp nhận")

# 5 -> 6 -> 7 -> 8
draw_arrow((1390, 492), (1320, 492), col=(2, 132, 199), label="Tạo đơn")
draw_arrow((950, 492), (880, 492), col=(2, 132, 199), label="Đã thanh toán")
draw_arrow((510, 492), (440, 492), col=(2, 132, 199), label="Khách có QR")

# 8 -> 9 (Luồng quầy chơi & mua sắm)
draw_arrow((255, 565), (255, 670), col=(16, 185, 129), label="Khách vào sân")

# 8 -> 10 (Nhánh sự cố bất ngờ)
draw_corner_arrow([(350, 565), (350, 615), (700, 615), (700, 670)], col=(225, 29, 72), label="Sự cố đột xuất")

# 10 -> 11 -> 12
draw_arrow((880, 742), (950, 742), col=(225, 29, 72), label="Bảo vệ quyền lợi")
draw_arrow((1320, 742), (1390, 742), col=(234, 88, 12), label="Sửa chữa xong")

# 9 & 12 -> 13 (Hết ca / hoàn tất)
draw_corner_arrow([(255, 815), (255, 870), (1450, 870), (1450, 920)], col=(100, 116, 139), label="Hết ca chơi / Doanh thu F&B")
draw_arrow((1575, 815), (1575, 920), col=(234, 88, 12), label="Sân sẵn sàng")

# 13 -> 14 -> 15
draw_arrow((1390, 992), (1320, 992), col=(16, 185, 129), label="Số liệu ca")
draw_arrow((950, 992), (880, 992), col=(234, 88, 12), label="Đối soát xong")

# Loopback 12 -> 5 (Sân hoạt động lại tiếp tục nhận booking)
draw_corner_arrow([(1760, 742), (1800, 742), (1800, 492), (1760, 492)], col=(16, 185, 129), label="Sân mở lại")

# Footer summary banner
draw.rectangle([(50, H - 75), (W - 50, H - 20)], fill=(241, 245, 249), outline=(203, 213, 225), width=1)
draw.text((70, H - 55), "★ Ý NGHĨA THIẾT KẾ: Luồng công việc khép kín kết nối tuần tự từ Cấu hình -> Vận hành -> Trải nghiệm khách -> Bán hàng & Sự cố -> Quyết toán tài chính & Kiểm toán.", fill=(15, 23, 42), font=f_box_desc)
draw.text((70, H - 35), "★ RÀNG BUỘC CSDL: Mỗi bước thao tác đều chỉ rõ Bảng dữ liệu tương tác (CRUD), phân định rõ vai trò tránh xung đột theo nguyên tắc Least Privilege.", fill=(100, 116, 139), font=f_box_desc)

img.save(OUT_IMG)
print(f"Generated workflow image successfully at: {OUT_IMG}")
