import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUT_IMG = os.path.join(OUTPUT_DIR, "diagram_functional_decomposition_summary.png")

W, H = 2400, 1450
img = Image.new("RGBA", (W, H), (248, 250, 252, 255))
draw = ImageDraw.Draw(img)

def get_font(size, bold=False):
    font_names = [
        "segoeuib.ttf" if bold else "segoeui.ttf",
        "arialbd.ttf" if bold else "arial.ttf",
        "tahomabd.ttf" if bold else "tahoma.ttf"
    ]
    for fn in font_names:
        try:
            return ImageFont.truetype(f"C:/Windows/Fonts/{fn}", size)
        except:
            pass
    return ImageFont.load_default()

f_header = get_font(30, bold=True)
f_sub = get_font(16, bold=False)
f_card_h = get_font(18, bold=True)
f_badge = get_font(13, bold=True)
f_fn_title = get_font(14, bold=True)
f_fn_desc = get_font(12, bold=False)

# Header
draw.rectangle([(0, 0), (W, 110)], fill=(15, 23, 42, 255))
draw.text((60, 22), "TỔNG HỢP CÁC CHỨC NĂNG CON & GIẢI TRÌNH TÁC DỤNG NGHIỆP VỤ HỆ THỐNG", fill=(255, 255, 255), font=f_header)
draw.text((60, 68), "HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU  •  Chuẩn hóa 5 Phân hệ (Multi-Portal Architecture)", fill=(56, 189, 248), font=f_sub)

# Helper for card
def draw_portal_card(x, y, w, h, title, subtitle, badge_col, bg_col, border_col, items):
    # Shadow
    draw.rounded_rectangle([(x + 4, y + 4), (x + w + 4, y + h + 4)], radius=12, fill=(203, 213, 225, 140))
    # Body
    draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=12, fill=bg_col, outline=border_col, width=2)
    # Header tag
    draw.text((x + 20, y + 16), title, fill=border_col, font=f_card_h)
    draw.text((x + 20, y + 42), subtitle, fill=(100, 116, 139), font=f_sub)
    
    cur_y = y + 74
    for fn_name, fn_desc in items:
        # Dot badge
        draw.ellipse([(x + 20, cur_y + 4), (x + 28, cur_y + 12)], fill=border_col)
        draw.text((x + 36, cur_y), fn_name, fill=(15, 23, 42), font=f_fn_title)
        cur_y += 22
        # Text wrap desc
        draw.text((x + 36, cur_y), f"-> Tác dụng: {fn_desc}", fill=(71, 85, 105), font=f_fn_desc)
        cur_y += 34

# Row 1: Portal A & Portal B (Top Row, Y: 140 -> 760)
items_a = [
    ("1. Sơ đồ Timeline ma trận 30 phút", "Trực quan hóa 34 slot theo thời gian thực; khách chọn khung giờ 30p-2h, triệt tiêu 100% đặt trùng."),
    ("2. Guest Checkout (Xác thực OTP)", "Khách vãng lai đặt sân siêu tốc qua SĐT + OTP, không bắt buộc tạo tài khoản, tăng 35% tỷ lệ chốt đơn."),
    ("3. Khóa giữ slot tạm thời 5 phút", "Tự động khóa 300s khi khách chọn sân; chống xung đột đồng thời (Race Condition) giữa online và quầy."),
    ("4. Thanh toán tự động VietQR động", "Tự sinh mã QR đúng số tiền; Webhook ngân hàng khớp tiền trong 3 giây và tự xác nhận CONFIRMED."),
    ("5. Phát hành Vé điện tử QR Zalo/SMS", "Tự động sinh mã QR 8 ký tự gửi qua Zalo/SMS; khách tự quét tại quầy check-in, loại bỏ 100% vé giấy."),
    ("6. Ví hội viên & Tự hủy lịch 12h", "Nạp tiền trước hưởng chiết khấu 5-15%; chủ động hủy lịch trước 12h để nhận hoàn tiền tự động vào ví.")
]
draw_portal_card(60, 135, 1110, 480, "PORTAL A: PHÂN HỆ KHÁCH HÀNG (URL: /)", "Đối tượng: Khách vãng lai (Guest) & Khách thành viên (Member)",
                 (2, 132, 199), (240, 249, 255), (2, 132, 199), items_a)

items_b = [
    ("1. Mở ca trực & Khai quỹ tiền két", "Lễ tân đăng nhập bắt buộc nhập tiền mặt trong két; làm mốc chuẩn đối soát chốt ca, chống thất thoát."),
    ("2. Quét mã QR Check-in đón khách", "Quét vé QR của khách trong 2 giây; đổi trạng thái CHECKED_IN và tự động bật đèn chiếu sáng sân."),
    ("3. Đặt sân hộ Walk-in / Hotline", "Nhân viên tạo đơn hộ khách đến trực tiếp hoặc gọi điện; thu tiền mặt/VietQR, đồng bộ ngay tức thì với Online."),
    ("4. Bán hàng POS theo giỏ đơn", "Bán nước giải khát, bóng Franklin, thuê vợt Joola; in bill nhiệt tức thì và tự động trừ kho hàng hóa."),
    ("5. Khóa sân khẩn cấp 30s (First Responder)", "Khi gặp sự cố (lưới rách, ngập nước), nhân viên khóa sân 30s + gửi ảnh; lập tức chặn toàn bộ booking mới."),
    ("6. Đổi sân linh hoạt & Cấp Voucher", "1-click chuyển khách sang sân trống tương đương; nếu hết sân, hoàn 100% tiền + tặng Voucher 50k xin lỗi.")
]
draw_portal_card(1230, 135, 1110, 480, "PORTAL B: VẬN HÀNH QUẦY (URL: /staff)", "Đối tượng: Nhân viên lễ tân & Thu ngân trực ca tại 50B Nguyễn Du",
                 (16, 185, 129), (236, 253, 245), (16, 185, 129), items_b)

# Row 2: Portal C, D & E (Bottom Row, Y: 645 -> 1410)
items_c = [
    ("1. HLV Cơ hữu dạy lớp K12 Sân 4", "Xem lịch dạy cố định Sân 4; bấm xác nhận buổi dạy để tính lương (+300k/ca)."),
    ("2. HLV Tự do (B2B) thuê định kỳ", "Khóa slot cố định theo hợp đồng tháng tại Sân 4 (giảm 15%), tự thu học phí riêng."),
    ("3. Báo hủy lịch dạy trước 24h", "HLV B2B báo nghỉ trước 24h không phạt; giải phóng Sân 4 mở bán lại cho khách lẻ."),
    ("4. Tra cứu lịch sử & Bảng công", "Tra cứu chi tiết các buổi dạy đã hoàn thành, tổng giờ đứng lớp và thù lao dự kiến.")
]
draw_portal_card(60, 645, 730, 440, "PORTAL C: HLV SÂN 4 (URL: /coach)", "Đối tượng: HLV Cơ hữu K12 & HLV Tự do B2B",
                 (139, 92, 246), (245, 243, 255), (139, 92, 246), items_c)

items_d = [
    ("1. Cấu hình Sân & Bảng giá động", "Thiết lập 4 sân, đổi giá giờ vàng 17h-21h (250k/h) và giờ thường (150k/h)."),
    ("2. Nghiệm thu sự cố & Mở lại sân", "Thẩm quyền ĐỘC QUYỀN Quản lý; kiểm tra kỹ thuật an toàn mới duyệt mở lại sân."),
    ("3. Quản lý kho F&B & Cảnh báo tồn", "Quản lý giá vốn, giá bán lẻ nước/vợt; tự cảnh báo khi tồn kho dưới 5 sản phẩm."),
    ("4. Báo cáo Doanh thu & Lấp đầy", "Thống kê dòng tiền (tiền sân, F&B, HLV); biểu đồ nhiệt nhận diện giờ vắng để giảm giá.")
]
draw_portal_card(835, 645, 730, 440, "PORTAL D: QUẢN LÝ (URL: /manager)", "Đối tượng: Chủ sân & Quản lý vận hành cơ sở",
                 (217, 119, 6), (254, 243, 199), (217, 119, 6), items_d)

items_e = [
    ("1. Phân quyền RBAC Least Privilege", "Cấp tài khoản nhân sự; áp dụng chuẩn đặc quyền tối thiểu: Admin tuyệt đối cấm đặt sân."),
    ("2. Giám sát Audit Logs Realtime", "Lưu vết 100% hành vi nhạy cảm (nhân viên nào khóa sân lúc mấy giờ, IP nào sửa đơn)."),
    ("3. Cấu hình tích hợp API Gateway", "Khai báo & kiểm tra kết nối API VietQR Pro, VNPay, Zalo ZNS OTP và Google Maps."),
    ("4. Sao lưu CSDL tức thời (SHA-256)", "Kích hoạt backup CSDL nén mã hóa tức thời kèm SHA-256; phục hồi hệ thống trong 5 phút.")
]
draw_portal_card(1610, 645, 730, 440, "PORTAL E: ADMIN (URL: /admin)", "Đối tượng: Quản trị viên kỹ thuật hệ thống",
                 (225, 29, 72), (255, 228, 230), (225, 29, 72), items_e)

# Footer banner
foot_y = 1115
draw.rounded_rectangle([(60, foot_y), (W - 60, foot_y + 90)], radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=2)
draw.text((80, foot_y + 15), "★ Ý NGHĨA THIẾT KẾ PHÂN RÃ CHỨC NĂNG:", fill=(15, 23, 42), font=f_card_h)
note_txt = "Mỗi chức năng con được thiết kế chuyên biệt cho từng Portal theo nguyên tắc Phân quyền đặc quyền tối thiểu (Least Privilege). Khách hàng tự phục vụ 100% online; Nhân viên quầy xử lý tác nghiệp tại chỗ; Quản lý nắm quyền sinh sát tài chính & an toàn sân; Admin kỹ thuật bảo vệ toàn vẹn dữ liệu mà không can thiệp kinh doanh."
draw.text((80, foot_y + 45), note_txt, fill=(51, 65, 85), font=f_sub)

img.save(OUT_IMG, "PNG")
print(f"Functional decomposition summary image saved at: {OUT_IMG}")
