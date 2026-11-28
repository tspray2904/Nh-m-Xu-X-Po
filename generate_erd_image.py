import os
from PIL import Image, ImageDraw, ImageFont

def draw_erd_image(output_path):
    # Dimensions for 16:9 high-res image
    width, height = 2400, 1350
    img = Image.new("RGB", (width, height), (248, 250, 252)) # Light slate bg
    draw = ImageDraw.Draw(img)

    # Try loading fonts, fallback to default
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 36)
        font_header = ImageFont.truetype("arialbd.ttf", 26)
        font_sub = ImageFont.truetype("arial.ttf", 20)
        font_field_pk = ImageFont.truetype("arialbd.ttf", 18)
        font_field = ImageFont.truetype("arial.ttf", 18)
        font_badge = ImageFont.truetype("arialbd.ttf", 16)
    except:
        font_title = font_header = font_sub = font_field_pk = font_field = font_badge = ImageFont.load_default()

    # Color Palette
    NAVY = (15, 23, 42)
    HEADER_BLUE = (2, 132, 199)
    HEADER_EMERALD = (16, 185, 129)
    HEADER_ORANGE = (217, 119, 6)
    HEADER_PURPLE = (124, 58, 237)
    HEADER_ROSE = (225, 29, 72)
    CARD_BG = (255, 255, 255)
    BORDER_COLOR = (203, 213, 225)
    TEXT_MAIN = (15, 23, 42)
    TEXT_MUTED = (100, 116, 139)
    PK_COLOR = (225, 29, 72)
    FK_COLOR = (2, 132, 199)
    LINE_COLOR = (148, 163, 184)

    # Function to draw an entity table card
    def draw_entity(x, y, w, h, title, category_color, fields):
        # Card shadow & border
        draw.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=CARD_BG, outline=BORDER_COLOR, width=2)
        # Header bar
        draw.rounded_rectangle([x, y, x + w, y + 46], radius=10, fill=category_color)
        draw.rectangle([x, y + 36, x + w, y + 46], fill=category_color) # Flatten bottom corners of header
        # Title text
        draw.text((x + 16, y + 10), title, font=font_header, fill=(255, 255, 255))
        
        # Field rows
        cur_y = y + 56
        for f_key, f_name, f_type in fields:
            # Key indicator (PK, FK, or blank)
            if f_key == "PK":
                draw.text((x + 14, cur_y), "PK", font=font_field_pk, fill=PK_COLOR)
            elif f_key == "FK":
                draw.text((x + 14, cur_y), "FK", font=font_field_pk, fill=FK_COLOR)
            else:
                draw.text((x + 14, cur_y), "•", font=font_field, fill=TEXT_MUTED)
                
            draw.text((x + 50, cur_y), f_name, font=font_field, fill=TEXT_MAIN)
            # Type on the right
            bbox = draw.textbbox((0, 0), f_type, font=font_field)
            tw = bbox[2] - bbox[0]
            draw.text((x + w - tw - 14, cur_y), f_type, font=font_field, fill=TEXT_MUTED)
            cur_y += 28

    # Title Banner at Top
    draw.rectangle([0, 0, width, 90], fill=NAVY)
    draw.text((60, 24), "SƠ ĐỒ QUAN HỆ THỰC THỂ (DATABASE ERD) — CƠ SỞ PICKLEBALL 50B NGUYỄN DU", font=font_title, fill=(255, 255, 255))
    draw.text((1850, 30), "7 PHÂN HỆ CỐT LÕI • CHUẨN RBAC", font=font_sub, fill=(56, 189, 248))

    # Define Entities
    # 1. ROLES & USERS & MEMBERSHIPS (Left Top)
    draw_entity(60, 120, 380, 220, "ROLES (Vai trò)", HEADER_PURPLE, [
        ("PK", "id", "INTEGER"),
        ("", "code", "VARCHAR(50)"),
        ("", "name", "VARCHAR(100)"),
        ("", "description", "TEXT")
    ])

    draw_entity(60, 370, 380, 330, "USERS (Người dùng)", HEADER_PURPLE, [
        ("PK", "id", "INTEGER"),
        ("FK", "role_id", "INTEGER"),
        ("", "full_name", "VARCHAR(150)"),
        ("", "phone (Unique)", "VARCHAR(20)"),
        ("", "email", "VARCHAR(150)"),
        ("", "password_hash", "VARCHAR(255)"),
        ("", "status", "VARCHAR(20)"),
        ("", "created_at", "TIMESTAMP")
    ])

    draw_entity(60, 730, 380, 240, "MEMBERSHIPS (Hội viên)", HEADER_PURPLE, [
        ("PK", "id", "INTEGER"),
        ("FK", "user_id", "INTEGER (UQ)"),
        ("", "tier (Gold/Silver)", "VARCHAR(50)"),
        ("", "points_balance", "INTEGER"),
        ("", "wallet_balance", "DECIMAL(12,2)")
    ])

    # 2. COURTS & PRICE_RULES (Middle Left)
    draw_entity(480, 120, 390, 200, "BRANCHES (50B Nguyễn Du)", HEADER_EMERALD, [
        ("PK", "id", "INTEGER"),
        ("", "name", "VARCHAR(150)"),
        ("", "address", "TEXT"),
        ("", "open/close_time", "TIME")
    ])

    draw_entity(480, 350, 390, 290, "COURTS (Sân bãi)", HEADER_EMERALD, [
        ("PK", "id", "INTEGER"),
        ("FK", "branch_id", "INTEGER"),
        ("", "name (Sân 1..4)", "VARCHAR(100)"),
        ("", "court_type", "IN/OUTDOOR"),
        ("", "hourly_rate_standard", "DECIMAL(12,2)"),
        ("", "status (ACTIVE/LOCKED)", "VARCHAR(50)")
    ])

    draw_entity(480, 670, 390, 250, "PRICE_RULES (Giờ vàng)", HEADER_EMERALD, [
        ("PK", "id", "INTEGER"),
        ("FK", "branch_id", "INTEGER"),
        ("", "name", "VARCHAR(100)"),
        ("", "start_time / end_time", "TIME"),
        ("", "price_per_hour", "DECIMAL(12,2)")
    ])

    # 3. BOOKINGS & BOOKING_SLOTS (Center)
    draw_entity(910, 120, 480, 480, "BOOKINGS (Đơn đặt sân)", HEADER_BLUE, [
        ("PK", "id", "INTEGER"),
        ("", "booking_code (Unique)", "VARCHAR(50)"),
        ("", "booking_type", "GUEST/MEMBER"),
        ("FK", "user_id (Nullable)", "INTEGER"),
        ("", "guest_name / phone", "VARCHAR"),
        ("", "total / final_amount", "DECIMAL(12,2)"),
        ("", "payment_status", "PAID/PENDING"),
        ("", "booking_status", "CONFIRMED/.."),
        ("", "hold_expires_at (5min)", "TIMESTAMP"),
        ("", "qr_checkin_code", "VARCHAR(255)"),
        ("", "check_in/out_at", "TIMESTAMP"),
        ("FK", "created_by_staff_id", "INTEGER")
    ])

    draw_entity(910, 630, 480, 240, "BOOKING_SLOTS (Khung giờ)", HEADER_BLUE, [
        ("PK", "id", "INTEGER"),
        ("FK", "booking_id", "INTEGER"),
        ("FK", "court_id", "INTEGER"),
        ("", "booking_date", "DATE"),
        ("", "start_time / end_time", "TIME"),
        ("", "slot_price", "DECIMAL(12,2)")
    ])

    # 4. POS & PRODUCTS & SHIFTS (Middle Right)
    draw_entity(1430, 120, 450, 310, "STAFF_SHIFTS (Ca trực quầy)", HEADER_ORANGE, [
        ("PK", "id", "INTEGER"),
        ("FK", "staff_id", "INTEGER"),
        ("FK", "branch_id", "INTEGER"),
        ("", "shift_date", "DATE"),
        ("", "starting/ending_cash", "DECIMAL(12,2)"),
        ("", "total_cash / transfer", "DECIMAL(12,2)"),
        ("", "status (OPEN/CLOSED)", "VARCHAR(50)")
    ])

    draw_entity(1430, 460, 450, 240, "POS_ORDERS (Đơn tại quầy)", HEADER_ORANGE, [
        ("PK", "id", "INTEGER"),
        ("FK", "shift_id", "INTEGER"),
        ("FK", "staff_id", "INTEGER"),
        ("FK", "booking_id (Nullable)", "INTEGER"),
        ("", "total_amount", "DECIMAL(12,2)"),
        ("", "payment_method", "CASH/VIETQR")
    ])

    draw_entity(1430, 730, 450, 240, "PRODUCTS (Nước / Thuê vợt)", HEADER_ORANGE, [
        ("PK", "id", "INTEGER"),
        ("", "name", "VARCHAR(150)"),
        ("", "category (DRINK/RENTAL)", "VARCHAR(50)"),
        ("", "sale_price", "DECIMAL(12,2)"),
        ("", "stock_quantity", "INTEGER")
    ])

    # 5. COACHING, INCIDENTS & PAYMENTS (Right Column)
    draw_entity(1920, 120, 420, 260, "CLASSES (Lớp HLV Cơ Hữu)", HEADER_ROSE, [
        ("PK", "id", "INTEGER"),
        ("FK", "court_id", "INTEGER"),
        ("FK", "coach_id", "INTEGER"),
        ("", "recurring_days", "VARCHAR(50)"),
        ("", "start/end_time", "TIME"),
        ("", "tuition_fee", "DECIMAL(12,2)")
    ])

    draw_entity(1920, 410, 420, 340, "FACILITY_INCIDENTS (Sự cố)", HEADER_ROSE, [
        ("PK", "id", "INTEGER"),
        ("FK", "court_id", "INTEGER"),
        ("FK", "reported_by_staff_id", "INTEGER"),
        ("", "incident_type (Rách lưới)", "VARCHAR(100)"),
        ("", "severity (LOW/HIGH)", "VARCHAR(50)"),
        ("", "proof_image_url (Bắt buộc)", "VARCHAR(255)"),
        ("", "status (LOCKED/RESOLVED)", "VARCHAR(50)"),
        ("FK", "resolved_by_user_id", "INTEGER")
    ])

    draw_entity(1920, 780, 420, 220, "AUDIT_LOGS & VOUCHERS", NAVY, [
        ("PK", "id", "INTEGER"),
        ("FK", "user_id", "INTEGER"),
        ("", "action (EMERGENCY_LOCK)", "VARCHAR(100)"),
        ("", "target_table / record_id", "VARCHAR/INT"),
        ("", "created_at", "TIMESTAMP")
    ])

    # Draw Connecting Lines & Relationships (Indicator arrows)
    # Helper to draw clean lines with dots
    def draw_rel(p1, p2, color=LINE_COLOR):
        draw.line([p1, p2], fill=color, width=3)
        draw.ellipse([p1[0]-4, p1[1]-4, p1[0]+4, p1[1]+4], fill=color)
        draw.ellipse([p2[0]-4, p2[1]-4, p2[0]+4, p2[1]+4], fill=color)

    # Roles -> Users
    draw_rel((250, 340), (250, 370), HEADER_PURPLE)
    # Users -> Memberships
    draw_rel((250, 700), (250, 730), HEADER_PURPLE)
    # Branches -> Courts
    draw_rel((670, 320), (670, 350), HEADER_EMERALD)
    # Courts -> Price Rules
    draw_rel((670, 640), (670, 670), HEADER_EMERALD)
    # Bookings -> Booking Slots
    draw_rel((1150, 600), (1150, 630), HEADER_BLUE)
    # Courts -> Booking Slots
    draw_rel((870, 500), (910, 700), HEADER_BLUE)
    # Users -> Bookings
    draw_rel((440, 450), (910, 300), HEADER_PURPLE)
    # Shifts -> POS Orders
    draw_rel((1650, 430), (1650, 460), HEADER_ORANGE)
    # POS Orders -> Products
    draw_rel((1650, 700), (1650, 730), HEADER_ORANGE)
    # Courts -> Incidents
    draw_rel((870, 420), (1920, 520), HEADER_ROSE)
    # Courts -> Classes
    draw_rel((870, 380), (1920, 220), HEADER_ROSE)

    # Bottom Legend Banner
    draw.rectangle([0, 1260, width, height], fill=NAVY)
    draw.text((60, 1285), "QUAN HỆ:  PK = Khóa chính (Primary Key)   |   FK = Khóa ngoại (Foreign Key)   |   1:N = Một - Nhiều   |   1:1 = Một - Một (Users - Memberships)", font=font_sub, fill=(203, 213, 225))
    draw.text((1700, 1285), "SÂN 50B NGUYỄN DU • CƠ SỞ DỮ LIỆU ĐÃ KIỂM THỬ THÀNH CÔNG", font=font_sub, fill=(16, 185, 129))

    img.save(output_path, quality=95)
    print(f"ERD Image saved successfully to {output_path}")

if __name__ == "__main__":
    out = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation\erd_diagram.png"
    draw_erd_image(out)
