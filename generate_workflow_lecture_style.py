import os
import math
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_IMG = os.path.join(OUTPUT_DIR, "diagram_workflow_lecture_style.png")

# High-resolution canvas
W, H = 2600, 1550
img = Image.new("RGBA", (W, H), (248, 250, 252, 255))
draw = ImageDraw.Draw(img)

# Font loading helper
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
f_box_title = get_font(17, bold=True)
f_box_desc = get_font(13, bold=False)
f_tag = get_font(12, bold=True)
f_db = get_font(13, bold=True)
f_arrow = get_font(13, bold=True)

# 1. Header Banner
draw.rectangle([(0, 0), (W, 115)], fill=(15, 23, 42, 255))
draw.text((60, 20), "SƠ ĐỒ LUỒNG CÔNG VIỆC CHUẨN HÓA (WORKFLOW) & ÁNH XẠ TRUY VẤN CƠ SỞ DỮ LIỆU", fill=(255, 255, 255), font=f_super)
draw.text((60, 68), "Đề tài: Quản lý & Kinh doanh Sân Pickleball 50B Nguyễn Du  •  Mô hình chuẩn theo yêu cầu TS. Đặng Hùng Vĩ", fill=(56, 189, 248), font=f_sub)

# 2. Legend / Color bar
leg_y = 130
draw.rectangle([(50, leg_y), (W - 50, leg_y + 46)], fill=(255, 255, 255), outline=(226, 232, 240), width=1)
draw.text((70, leg_y + 13), "PHÂN HỆ (MODULES):", fill=(71, 85, 105), font=f_tag)

legend_items = [
    ("MOD-01: Khách hàng (Portal A)", (2, 132, 199)),
    ("MOD-02: Nhân viên Quầy (Portal B)", (16, 185, 129)),
    ("MOD-03: Huấn luyện viên (Portal C)", (139, 92, 246)),
    ("MOD-04: Quản lý cơ sở (Portal D)", (234, 88, 12)),
    ("MOD-05: Quản trị Hệ thống (Admin)", (225, 29, 72)),
    ("Bảng & Thao tác CSDL (Database)", (15, 23, 42))
]

cur_x = 230
for name, color in legend_items:
    draw.rounded_rectangle([(cur_x, leg_y + 11), (cur_x + 22, leg_y + 33)], radius=4, fill=color)
    draw.text((cur_x + 30, leg_y + 14), name, fill=(51, 65, 85), font=f_tag)
    cur_x += len(name) * 8 + 48

# Helper to draw box
def draw_node(x, y, w, h, title, mod_code, mod_name, mod_col, db_table, db_op, desc, is_oval=False):
    # Shadow
    draw.rounded_rectangle([(x + 4, y + 4), (x + w + 4, y + h + 4)], radius=14 if not is_oval else h//2, fill=(203, 213, 225, 160))
    
    # Body
    if is_oval:
        draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=h//2, fill=(255, 255, 255), outline=mod_col, width=3)
    else:
        draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=12, fill=(255, 255, 255), outline=mod_col, width=2)
    
    # Header Module Tag
    tag_str = f"[{mod_code}] {mod_name}"
    tag_w = len(tag_str) * 8 + 18
    tag_x = x + 18 if not is_oval else x + (w - tag_w)//2
    draw.rounded_rectangle([(tag_x, y + 10), (tag_x + tag_w, y + 30)], radius=5, fill=mod_col)
    draw.text((tag_x + 8, y + 12), tag_str, fill=(255, 255, 255), font=f_tag)
    
    # Title
    t_y = y + 36
    draw.text((x + 18 if not is_oval else x + 25, t_y), title, fill=(15, 23, 42), font=f_box_title)
    
    # Desc
    d_y = y + 64
    draw.text((x + 18 if not is_oval else x + 25, d_y), desc, fill=(71, 85, 105), font=f_box_desc)
    
    # DB badge at bottom
    db_y = y + h - 36
    db_bg = (241, 245, 249)
    draw.rounded_rectangle([(x + 14, db_y), (x + w - 14, y + h - 10)], radius=6, fill=db_bg, outline=(203, 213, 225), width=1)
    db_str = f"💾 CSDL: {db_op} [{db_table}]"
    draw.text((x + 22, db_y + 4), db_str, fill=(15, 23, 42), font=f_db)

# Helper to draw arrow
def draw_line_arrow(p1, p2, col=(100, 116, 139), label=""):
    x1, y1 = p1
    x2, y2 = p2
    draw.line([p1, p2], fill=col, width=3)
    
    # Arrow head
    angle = math.atan2(y2 - y1, x2 - x1)
    arrow_len = 12
    arrow_angle = math.pi / 6
    pa = (x2 - arrow_len * math.cos(angle - arrow_angle), y2 - arrow_len * math.sin(angle - arrow_angle))
    pb = (x2 - arrow_len * math.cos(angle + arrow_angle), y2 - arrow_len * math.sin(angle + arrow_angle))
    draw.polygon([p2, pa, pb], fill=col)
    
    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        draw.text((mx + 6, my - 16), label, fill=col, font=f_arrow)

def draw_corner_arrow(points, col=(100, 116, 139), label=""):
    for i in range(len(points) - 1):
        if i == len(points) - 2:
            draw_line_arrow(points[i], points[i+1], col=col, label=label if i==0 else "")
        else:
            draw.line([points[i], points[i+1]], fill=col, width=3)
    if label and len(points) > 2:
        mx = (points[0][0] + points[1][0]) / 2
        my = (points[0][1] + points[1][1]) / 2
        draw.text((mx + 6, my - 16), label, fill=col, font=f_arrow)

# -------------------------------------------------------------
# NODES DEFINITION
# Row 1: Supporting & Platform (Y: 210 -> 350)
# (Tương tự các khối Quản lý Cán bộ, Quản lý Phòng học trong mẫu của Thầy)
# -------------------------------------------------------------
# Node S1: Quản trị Tài khoản & Phân quyền
draw_node(70, 210, 420, 140, "1. Cấp quyền & Quản trị TK", "MOD-05", "Quản trị Admin", (225, 29, 72),
          "users, roles, user_roles", "INSERT/UPDATE", "Khởi tạo TK Lễ tân, Thu ngân, HLV;\nÁp dụng Least Privilege không đặt sân.")

# Node S2: Cấu hình Sân & Bảng giá
draw_node(570, 210, 430, 140, "2. Cấu hình Sân & Bảng giá", "MOD-04", "Quản lý Cơ sở", (234, 88, 12),
          "courts, price_rules", "INSERT/UPDATE", "Cấu hình 4 sân, khung giờ vàng 17-21h\n(250k/h), gắn nhãn Sân 4 đào tạo HLV.")

# Node S3: Đăng ký Lịch dạy & Khóa Sân 4
draw_node(1080, 210, 430, 140, "3. Khóa Lịch Dạy Sân 4 (HLV)", "MOD-03", "Huấn Luyện Viên", (139, 92, 246),
          "coach_schedules, contracts", "INSERT/SELECT", "HLV Cơ hữu lên lịch dạy lớp K12;\nHLV B2B thuê cố định, chặn trùng lịch.")

# Node S4: Mở Ca Trực & Tiền Đầu Ca
draw_node(1590, 210, 430, 140, "4. Mở Ca Trực & Khai Báo Tiền", "MOD-02", "Nhân Viên Quầy", (16, 185, 129),
          "shifts", "INSERT", "Lễ tân đăng nhập ca trực, khai báo\ntiền quỹ đầu ca, đồng bộ trạng thái.")

# Node S5: Kho bãi & Dụng cụ F&B
draw_node(2100, 210, 430, 140, "5. Nhập Kho Dụng Cụ & F&B", "MOD-04", "Quản lý Cơ sở", (234, 88, 12),
          "products", "INSERT/UPDATE", "Nhập bóng Franklin X-40, vợt Joola,\nnước uống Lavie; thiết lập tồn kho.")

# -------------------------------------------------------------
# Row 2: Customer Booking Flow (Y: 480 -> 620)
# Main Stream Part 1 (Từ Bắt đầu -> Thanh toán -> Nhận vé)
# -------------------------------------------------------------
# Node M1: BẮT ĐẦU (Hình Oval tương tự "Tuyển sinh" của Thầy)
draw_node(70, 480, 420, 140, "★ BẮT ĐẦU: Tra Cứu & Chọn Sân", "MOD-01", "Khách Hàng (Portal A)", (2, 132, 199),
          "courts, price_rules, bookings", "SELECT", "Xem timeline trực quan, chọn sân 1-4,\nchọn khung 30p-2h; hệ thống tính giá.", is_oval=True)

# Node M2: Khóa giữ chỗ tạm 5 phút
draw_node(570, 480, 430, 140, "6. Khóa Giữ Chỗ Tạm Thời", "MOD-01", "Khách Hàng", (2, 132, 199),
          "bookings, booking_slots", "INSERT (status='HOLDING')", "Khóa slot 5 phút chống đặt trùng;\nKhách vãng lai xác thực OTP SĐT.")

# Node M3: Thanh toán VietQR Động
draw_node(1080, 480, 430, 140, "7. Thanh Toán & Trừ Ví", "MOD-01", "Khách Hàng / Cổng TT", (2, 132, 199),
          "bookings, memberships", "UPDATE (status='CONFIRMED')", "VietQR tự động khớp tiền qua Webhook;\nTrừ số dư ví hội viên (chiết khấu -10%).")

# Node M4: Phát hành Vé Điện Tử QR
draw_node(1590, 480, 430, 140, "8. Phát Hành Vé QR & Zalo ZNS", "MOD-01", "Hệ Thống Tự Động", (2, 132, 199),
          "bookings, audit_logs", "SELECT & INSERT log", "Sinh mã QR 8 ký tự gửi qua Zalo/SMS;\nLưu vết lịch sử đặt sân an toàn.")

# Node M5: Khách đến sân Check-in
draw_node(2100, 480, 430, 140, "9. Quét QR Check-in Vào Sân", "MOD-02", "Nhân Viên Quầy", (16, 185, 129),
          "bookings, courts", "UPDATE (status='CHECKED_IN')", "Khách quét mã QR tại quầy lễ tân;\nHệ thống kích hoạt đèn sân, đổi màu.")

# -------------------------------------------------------------
# Row 3: Operation, POS, Incidents & Checkout (Y: 770 -> 910)
# Main Stream Part 2 (Diễn ra tại sân & Dịch vụ đi kèm)
# -------------------------------------------------------------
# Node M6: Bán hàng POS & Thuê Vợt
draw_node(2100, 770, 430, 140, "10. Bán Hàng POS Theo Giỏ Đơn", "MOD-02", "Thu Ngân Quầy", (16, 185, 129),
          "pos_orders, items, products", "INSERT / UPDATE kho", "Chọn nhiều món F&B, nước khoáng, vợt;\nIn bill nhiệt tức thì, trừ tồn kho kho.")

# Node M7: Xử lý sự cố sân khẩn cấp (First Responder)
draw_node(1590, 770, 430, 140, "11. Khóa Sân Khẩn Cấp (Sự Cố)", "MOD-02", "Nhân Viên Trực Ca", (16, 185, 129),
          "incidents, courts", "INSERT & UPDATE='MAINTENANCE'", "Sự cố rách lưới, mưa dột; Nhân viên\nkhóa sân 30s; đính kèm ảnh hiện trường.")

# Node M8: Đổi sân hoặc Bồi thường Voucher
draw_node(1080, 770, 430, 140, "12. Đổi Sân / Cấp Voucher Đền Bù", "MOD-04", "Quản Lý & Quầy", (234, 88, 12),
          "bookings, vouchers", "UPDATE bookings, INSERT vouchers", "1-click chuyển khách sang sân trống\nhoặc hoàn 100% tiền + tặng voucher 50k.")

# Node M9: Nghiệm thu & Phê duyệt Mở lại Sân
draw_node(570, 770, 430, 140, "13. Nghiệm Thu & Mở Lại Sân", "MOD-04", "Quản Lý Cơ Sở", (234, 88, 12),
          "incidents, courts", "UPDATE (status='ACTIVE')", "Quản lý nghiệm thu sửa chữa hoàn tất;\nphê duyệt mở lại; Nhân viên không tự ý mở.")

# Node M10: Trả sân & Nghiệm thu hết giờ
draw_node(70, 770, 420, 140, "14. Trả Sân & Hoàn Tất Trận", "MOD-02", "Nhân Viên Quầy", (16, 185, 129),
          "bookings, courts", "UPDATE (status='COMPLETED')", "Khách chơi hết giờ; nhân viên kiểm tra\nlưới bóng, cập nhật sân về trạng thái rảnh.")

# -------------------------------------------------------------
# Row 4: Closing Shift & Financial Audit (Y: 1060 -> 1200)
# Kết thúc vòng đời (Tương tự "Tốt nghiệp" của Thầy)
# -------------------------------------------------------------
# Node M11: Đóng ca trực & Kết quỹ tiền mặt
draw_node(70, 1060, 420, 140, "15. Đóng Ca & Kết Quỹ Tiền Mặt", "MOD-02", "Thu Ngân Quầy", (16, 185, 129),
          "shifts", "UPDATE (cash_end, diff)", "Đếm tiền mặt thực tế đối chiếu phần mềm;\nphát hiện thừa/thiếu, bàn giao ca tiếp.")

# Node M12: QL Đối soát & Chấm công
draw_node(570, 1060, 430, 140, "16. Đối Soát Quỹ & Chấm Công", "MOD-04", "Quản Lý Cơ Sở", (234, 88, 12),
          "shifts, coach_schedules", "SELECT & UPDATE", "Quản lý duyệt chênh lệch quỹ tiền mặt;\nxác nhận giờ dạy HLV cơ hữu để tính lương.")

# Node M13: Báo cáo Doanh thu & Tỉ lệ lấp đầy
draw_node(1080, 1060, 430, 140, "17. Báo Cáo Doanh Thu & Lấp Đầy", "MOD-04", "Quản Lý Cơ Sở", (234, 88, 12),
          "bookings, pos_orders, shifts", "SELECT (Doanh thu)", "Tổng hợp tiền sân, tiền F&B, hợp đồng HLV;\nphân tích giờ vàng 17h-21h tại 50B Nguyễn Du.")

# Node M14: Kiểm toán Hệ thống Audit Logs
draw_node(1590, 1060, 430, 140, "18. Kiểm Toán Giám Sát Realtime", "MOD-05", "Quản Trị Admin", (225, 29, 72),
          "audit_logs, users", "SELECT (Lưu vết)", "Giám sát 100% vết thao tác nhân viên;\nphát hiện gian lận tiền bạc hoặc khóa sân.")

# Node M15: KẾT THÚC (Hình Oval tương tự "Tốt nghiệp" của Thầy)
draw_node(2100, 1060, 430, 140, "★ KẾT THÚC: Sao Lưu & Khép Chu Trình", "MOD-05", "Quản Trị Admin", (225, 29, 72),
          "system_settings, DB Backup", "BACKUP DB (SHA-256)", "Tự động sao lưu CSDL nén mã hóa;\nHoàn tất 1 chu trình vận hành hoàn chỉnh.", is_oval=True)

# -------------------------------------------------------------
# CONNECTING ARROWS (Mô phỏng đúng luồng nối chức năng)
# -------------------------------------------------------------

# --- Hỗ trợ từ Row 1 xuống Row 2 ---
# S1 (Admin) -> trỏ xuống hệ thống
draw_line_arrow((280, 350), (280, 480), col=(225, 29, 72), label="Cấp quyền")
# S2 (Cấu hình sân) -> trỏ xuống M1 (Khách xem sân)
draw_corner_arrow([(785, 350), (785, 415), (280, 415)], col=(234, 88, 12), label="Bảng giá & Sân")
# S3 (HLV) -> trỏ xuống M2 (Khóa giữ chỗ)
draw_line_arrow((1295, 350), (1295, 420), col=(139, 92, 246), label="Chặn slot Sân 4")
# S4 (Mở ca) -> trỏ xuống M5 (Check-in)
draw_corner_arrow([(1805, 350), (1805, 415), (2315, 415), (2315, 480)], col=(16, 185, 129), label="Mở quầy")
# S5 (Kho F&B) -> trỏ xuống M6 (POS)
draw_corner_arrow([(2315, 350), (2420, 350), (2420, 770)], col=(234, 88, 12), label="Hàng sẵn sàng")

# --- Trục chính Row 2: Khách đặt sân (M1 -> M2 -> M3 -> M4 -> M5) ---
draw_line_arrow((490, 550), (570, 550), col=(2, 132, 199), label="Chọn giờ")
draw_line_arrow((1000, 550), (1080, 550), col=(2, 132, 199), label="Giữ slot")
draw_line_arrow((1510, 550), (1590, 550), col=(2, 132, 199), label="Đã thanh toán")
draw_line_arrow((2020, 550), (2100, 550), col=(2, 132, 199), label="Đến sân")

# --- Mũi tên u-turn từ Row 2 xuống Row 3: M5 (Check-in) -> M6 (POS) & M7 (Sự cố) ---
draw_line_arrow((2315, 620), (2315, 770), col=(16, 185, 129), label="Khách chơi")

# --- Trục chính Row 3 (chạy ngược sang trái: M6 -> M7/M8/M9 -> M10) ---
draw_line_arrow((2100, 840), (2020, 840), col=(16, 185, 129), label="Nếu có sự cố")
draw_line_arrow((1590, 840), (1510, 840), col=(234, 88, 12), label="Bồi thường")
draw_line_arrow((1080, 840), (1000, 840), col=(234, 88, 12), label="Đã sửa xong")
draw_line_arrow((570, 840), (490, 840), col=(16, 185, 129), label="Hết giờ")

# --- Mũi tên từ Row 3 xuống Row 4: M10 (Trả sân) -> M11 (Đóng ca) ---
draw_line_arrow((280, 910), (280, 1060), col=(16, 185, 129), label="Hết ca trực")

# --- Trục chính Row 4 (chạy sang phải: M11 -> M12 -> M13 -> M14 -> M15) ---
draw_line_arrow((490, 1130), (570, 1130), col=(16, 185, 129), label="Bàn giao quỹ")
draw_line_arrow((1000, 1130), (1080, 1130), col=(234, 88, 12), label="Duyệt ca")
draw_line_arrow((1510, 1130), (1590, 1130), col=(234, 88, 12), label="Xuất số liệu")
draw_line_arrow((2020, 1130), (2100, 1130), col=(225, 29, 72), label="Kiểm toán xong")

# Footer Note Box
foot_y = 1250
draw.rounded_rectangle([(50, foot_y), (W - 50, foot_y + 110)], radius=12, fill=(241, 245, 249), outline=(203, 213, 225), width=2)
draw.text((75, foot_y + 18), "★ ĐÁP ỨNG TIÊU CHÍ ĐÁNH GIÁ CỦA TS. ĐẶNG HÙNG VĨ:", fill=(15, 23, 42), font=f_box_title)
note_t1 = "1. Luồng công việc tuần tự khép kín (End-to-End): Từ lúc Khách hàng tìm sân -> Giữ chỗ -> Thanh toán QR -> Check-in -> Dịch vụ POS -> Xử lý sự cố -> Đóng ca & Báo cáo."
note_t2 = "2. Phân định rõ Mô đun tham gia: Mỗi chức năng đều gán mã Module chuẩn [MOD-01] đến [MOD-05] thuộc 5 Portal tương ứng (Khách, Quầy, HLV, Quản lý, Admin)."
note_t3 = "3. Chỉ định chính xác Bảng CSDL và Thao tác: Ghi rõ câu lệnh SQL (SELECT / INSERT / UPDATE) tác động lên từng bảng trong 14 thực thể CSDL chuẩn 3NF."
draw.text((75, foot_y + 48), note_t1, fill=(51, 65, 85), font=f_box_desc)
draw.text((75, foot_y + 68), note_t2, fill=(51, 65, 85), font=f_box_desc)
draw.text((75, foot_y + 88), note_t3, fill=(51, 65, 85), font=f_box_desc)

# Save
img.save(OUT_IMG, "PNG")
print(f"Standardized workflow image created at: {OUT_IMG}")
