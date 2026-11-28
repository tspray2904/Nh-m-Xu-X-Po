-- =============================================================================
-- HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL
-- CƠ SỞ DỮ LIỆU CHUẨN HÓA CHO WEB DEMO & THUYẾT TRÌNH BẢO VỆ
-- Tương thích: PostgreSQL, MySQL 8.0+, SQLite 3
-- =============================================================================

-- Bật kiểm tra khóa ngoại (nếu chạy trên SQLite)
PRAGMA foreign_keys = ON;

-- =============================================================================
-- PHÂN HỆ 1: PHÂN QUYỀN RBAC & TÀI KHOẢN NGƯỜI DÙNG
-- =============================================================================

-- Bảng Vai trò (Roles) - Rạch ròi 6 vai trò, không chồng chéo
CREATE TABLE IF NOT EXISTS roles (
    id INTEGER PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,          -- ADMIN, MANAGER, STAFF, IN_HOUSE_COACH, FREELANCE_COACH, MEMBER
    name VARCHAR(100) NOT NULL,                -- Tên hiển thị tiếng Việt
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Bảng Người dùng (Users)
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    role_id INTEGER NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,         -- Định danh chính bằng SĐT
    email VARCHAR(150) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    avatar_url VARCHAR(255),
    status VARCHAR(20) DEFAULT 'ACTIVE',       -- ACTIVE, LOCKED, SUSPENDED
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE RESTRICT
);

-- Bảng Hội viên (Memberships) - Dành riêng cho khách quen (Member)
CREATE TABLE IF NOT EXISTS memberships (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL UNIQUE,
    tier VARCHAR(50) DEFAULT 'STANDARD',       -- STANDARD, SILVER, GOLD, DIAMOND
    points_balance INTEGER DEFAULT 0,          -- Điểm thưởng tích lũy
    wallet_balance DECIMAL(12, 2) DEFAULT 0,   -- Số dư ví nội bộ trả trước (VND)
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- =============================================================================
-- PHÂN HỆ 2: CƠ SỞ, SÂN BÃI, TÌNH TRẠNG & BẢNG GIÁ
-- =============================================================================

-- Bảng Cơ sở / Chi nhánh (Branches)
CREATE TABLE IF NOT EXISTS branches (
    id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    address TEXT NOT NULL,
    phone VARCHAR(20),
    open_time TIME NOT NULL DEFAULT '06:00:00',
    close_time TIME NOT NULL DEFAULT '23:00:00',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Bảng Sân (Courts)
CREATE TABLE IF NOT EXISTS courts (
    id INTEGER PRIMARY KEY,
    branch_id INTEGER NOT NULL,
    name VARCHAR(100) NOT NULL,                -- Sân 1, Sân 2, Sân VIP...
    court_type VARCHAR(50) DEFAULT 'INDOOR',   -- INDOOR (Trong nhà), OUTDOOR (Ngoài trời)
    hourly_rate_standard DECIMAL(12, 2) NOT NULL DEFAULT 120000, -- Giá chuẩn
    status VARCHAR(50) DEFAULT 'ACTIVE',       -- ACTIVE (Sẵn sàng), MAINTENANCE (Bảo trì), EMERGENCY_LOCKED (Khóa khẩn cấp)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (branch_id) REFERENCES branches(id) ON DELETE CASCADE
);

-- Bảng Quy tắc giá theo khung giờ (Price Rules: Giờ vàng, Giờ thường, Cuối tuần)
CREATE TABLE IF NOT EXISTS price_rules (
    id INTEGER PRIMARY KEY,
    branch_id INTEGER NOT NULL,
    name VARCHAR(100) NOT NULL,                -- VD: Giờ cao điểm tối, Khung sáng sớm
    day_of_week VARCHAR(50) NOT NULL,          -- ALL, WEEKDAY, WEEKEND
    start_time TIME NOT NULL,                  -- VD: 17:00:00
    end_time TIME NOT NULL,                    -- VD: 21:00:00
    price_per_hour DECIMAL(12, 2) NOT NULL,    -- VD: 200000
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (branch_id) REFERENCES branches(id) ON DELETE CASCADE
);

-- =============================================================================
-- PHÂN HỆ 3: ĐẶT SÂN, GIỮ CHỖ THỜI GIAN THỰC & CHECK-IN
-- =============================================================================

-- Bảng Đơn đặt sân (Bookings) - Phân định rõ Online Guest, Online Member, Offline Quầy
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    booking_code VARCHAR(50) NOT NULL UNIQUE,  -- Mã đặt sân (VD: PKB-20261016-8921)
    booking_type VARCHAR(50) NOT NULL,         -- ONLINE_GUEST, ONLINE_MEMBER, OFFLINE_WALKIN, RECURRING_COACH
    user_id INTEGER,                           -- NULL nếu là Khách vãng lai (Guest Checkout)
    guest_name VARCHAR(150),                   -- Dành cho Khách vãng lai
    guest_phone VARCHAR(20),                   -- Dành cho Khách vãng lai (xác thực OTP)
    total_amount DECIMAL(12, 2) NOT NULL,
    discount_amount DECIMAL(12, 2) DEFAULT 0,
    final_amount DECIMAL(12, 2) NOT NULL,
    payment_status VARCHAR(50) DEFAULT 'PENDING',  -- PENDING, PAID, REFUNDED, PARTIALLY_REFUNDED
    booking_status VARCHAR(50) DEFAULT 'CONFIRMED',-- HOLDING (Khóa tạm 5p), CONFIRMED, COMPLETED, CANCELLED
    hold_expires_at TIMESTAMP,                 -- Hết hạn khóa tạm nếu chưa thanh toán (Redis/DB lock)
    qr_checkin_code VARCHAR(255) UNIQUE,       -- Mã QR sinh ra để quét check-in tại quầy
    check_in_at TIMESTAMP,                     -- Thời gian quét QR đón khách vào sân
    check_out_at TIMESTAMP,
    created_by_staff_id INTEGER,               -- NULL nếu đặt Online. Có giá trị nếu Nhân viên đặt tại quầy
    cancellation_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    FOREIGN KEY (created_by_staff_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Bảng Chi tiết khung giờ đặt sân (Booking Slots)
CREATE TABLE IF NOT EXISTS booking_slots (
    id INTEGER PRIMARY KEY,
    booking_id INTEGER NOT NULL,
    court_id INTEGER NOT NULL,
    booking_date DATE NOT NULL,
    start_time TIME NOT NULL,                  -- VD: 18:00:00
    end_time TIME NOT NULL,                    -- VD: 20:00:00
    slot_price DECIMAL(12, 2) NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES bookings(id) ON DELETE CASCADE,
    FOREIGN KEY (court_id) REFERENCES courts(id) ON DELETE RESTRICT
);

-- Chỉ mục tối ưu tìm kiếm lịch trống & chống trùng lịch (Anti-Overbooking Index)
CREATE INDEX IF NOT EXISTS idx_booking_slots_search 
ON booking_slots(court_id, booking_date, start_time, end_time);

-- =============================================================================
-- PHÂN HỆ 4: POS BÁN HÀNG TẠI QUẦY, THUÊ THIẾT BỊ & QUẢN LÝ CA TRỰC
-- =============================================================================

-- Bảng Hàng hóa & Dịch vụ (Products & Services)
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,                -- Nước khoáng, Vợt Pickleball Pro, Bóng thi đấu
    category VARCHAR(50) NOT NULL,             -- DRINK, ACCESSORY, RENTAL_EQUIPMENT
    sale_price DECIMAL(12, 2) NOT NULL,        -- Giá bán lẻ hoặc giá thuê/giờ
    cost_price DECIMAL(12, 2) DEFAULT 0,       -- Giá vốn
    stock_quantity INTEGER DEFAULT 0,          -- Tồn kho
    is_active BOOLEAN DEFAULT TRUE
);

-- Bảng Ca trực nhân viên (Staff Shifts) - Bàn giao tiền mặt & đối soát
CREATE TABLE IF NOT EXISTS staff_shifts (
    id INTEGER PRIMARY KEY,
    staff_id INTEGER NOT NULL,
    branch_id INTEGER NOT NULL,
    shift_date DATE NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP,
    starting_cash DECIMAL(12, 2) DEFAULT 0,    -- Tiền mặt bàn giao đầu ca
    ending_cash DECIMAL(12, 2) DEFAULT 0,      -- Tiền mặt bàn giao cuối ca
    total_system_cash DECIMAL(12, 2) DEFAULT 0,-- Tiền mặt hệ thống ghi nhận
    total_transfer DECIMAL(12, 2) DEFAULT 0,   -- Tiền chuyển khoản / VietQR
    status VARCHAR(50) DEFAULT 'OPEN',         -- OPEN (Đang trực), CLOSED (Đã chốt ca)
    notes TEXT,
    FOREIGN KEY (staff_id) REFERENCES users(id) ON DELETE RESTRICT,
    FOREIGN KEY (branch_id) REFERENCES branches(id) ON DELETE RESTRICT
);

-- Bảng Đơn bán hàng POS tại quầy (POS Orders)
CREATE TABLE IF NOT EXISTS pos_orders (
    id INTEGER PRIMARY KEY,
    shift_id INTEGER,
    staff_id INTEGER NOT NULL,
    booking_id INTEGER,                        -- Gắn vào đơn sân (nếu khách mua kèm)
    total_amount DECIMAL(12, 2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,       -- CASH, VIETQR, WALLET
    payment_status VARCHAR(50) DEFAULT 'PAID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (shift_id) REFERENCES staff_shifts(id) ON DELETE SET NULL,
    FOREIGN KEY (staff_id) REFERENCES users(id) ON DELETE RESTRICT,
    FOREIGN KEY (booking_id) REFERENCES bookings(id) ON DELETE SET NULL
);

-- Bảng Chi tiết đơn hàng POS (POS Order Items)
CREATE TABLE IF NOT EXISTS pos_order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(12, 2) NOT NULL,
    item_type VARCHAR(50) DEFAULT 'SELL',      -- SELL (Bán đứt), RENT (Cho thuê dụng cụ)
    return_status VARCHAR(50) DEFAULT 'NONE',  -- NONE, RENTED, RETURNED, DAMAGED
    FOREIGN KEY (order_id) REFERENCES pos_orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
);

-- =============================================================================
-- PHÂN HỆ 5: HUẤN LUYỆN VIÊN (HLV NỘI BỘ & HLV TỰ DO B2B)
-- =============================================================================

-- Bảng Lớp học do sân tổ chức (Dành cho HLV Cơ Hữu / In-house Coach)
CREATE TABLE IF NOT EXISTS classes (
    id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,                -- Lớp Pickleball Cơ Bản K01
    court_id INTEGER NOT NULL,                 -- Sân cố định để dạy
    coach_id INTEGER NOT NULL,                 -- HLV nội bộ phụ trách (users.id)
    recurring_days VARCHAR(50) NOT NULL,       -- 'TUE,THU,SAT'
    start_time TIME NOT NULL,                  -- 18:00:00
    end_time TIME NOT NULL,                    -- 20:00:00
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    max_students INTEGER DEFAULT 8,
    tuition_fee DECIMAL(12, 2) NOT NULL,       -- Học phí
    status VARCHAR(50) DEFAULT 'OPEN',         -- OPEN, IN_PROGRESS, FINISHED
    FOREIGN KEY (court_id) REFERENCES courts(id) ON DELETE RESTRICT,
    FOREIGN KEY (coach_id) REFERENCES users(id) ON DELETE RESTRICT
);

-- Bảng Học viên đăng ký lớp (Class Enrollments)
CREATE TABLE IF NOT EXISTS class_enrollments (
    id INTEGER PRIMARY KEY,
    class_id INTEGER NOT NULL,
    student_user_id INTEGER NOT NULL,
    enrolled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    payment_status VARCHAR(50) DEFAULT 'PAID',
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE,
    FOREIGN KEY (student_user_id) REFERENCES users(id) ON DELETE RESTRICT
);

-- Bảng Điểm danh học viên theo buổi (Class Attendance)
CREATE TABLE IF NOT EXISTS class_attendances (
    id INTEGER PRIMARY KEY,
    class_id INTEGER NOT NULL,
    session_date DATE NOT NULL,
    student_user_id INTEGER NOT NULL,
    status VARCHAR(50) DEFAULT 'ATTENDED',     -- ATTENDED (Có mặt), ABSENT (Vắng), EXCUSED (Có phép)
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE,
    FOREIGN KEY (student_user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Bảng Hợp đồng thuê sân cố định (Dành riêng cho HLV Tự Do / Freelance Coach B2B)
CREATE TABLE IF NOT EXISTS freelance_coach_contracts (
    id INTEGER PRIMARY KEY,
    coach_id INTEGER NOT NULL,                 -- HLV tự do (users.id)
    court_id INTEGER NOT NULL,
    recurring_days VARCHAR(50) NOT NULL,       -- 'MON,WED,FRI'
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    monthly_fee DECIMAL(12, 2) NOT NULL,       -- Tiền thuê bao trọn tháng
    deposit_amount DECIMAL(12, 2) NOT NULL,    -- Cọc giữ sân
    status VARCHAR(50) DEFAULT 'ACTIVE',       -- ACTIVE, EXPIRED, TERMINATED
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (coach_id) REFERENCES users(id) ON DELETE RESTRICT,
    FOREIGN KEY (court_id) REFERENCES courts(id) ON DELETE RESTRICT
);

-- =============================================================================
-- PHÂN HỆ 6: XỬ LÝ SỰ CỐ CƠ SỞ VẬT CHẤT & BẢO TRÌ SÂN
-- =============================================================================

-- Bảng Sự cố cơ sở vật chất (Facility Incidents - First Responder: Nhân viên ca)
CREATE TABLE IF NOT EXISTS facility_incidents (
    id INTEGER PRIMARY KEY,
    court_id INTEGER NOT NULL,
    reported_by_staff_id INTEGER NOT NULL,     -- Nhân viên trực ca đầu tiên phát hiện & khóa
    incident_type VARCHAR(100) NOT NULL,       -- BROKEN_NET (Rách lưới), LIGHT_FAILURE (Mất đèn), WET_FLOOR (Đọng nước), SURFACE_TEAR (Rách thảm)
    severity VARCHAR(50) NOT NULL,             -- LOW (Nhẹ <15p), HIGH (Nghiêm trọng - cần đóng sân)
    description TEXT,
    proof_image_url VARCHAR(255) NOT NULL,     -- BẮT BUỘC: Ảnh chụp bằng chứng chống nhân viên lạm quyền
    locked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expected_fix_at TIMESTAMP,
    actual_fix_at TIMESTAMP,
    resolved_by_user_id INTEGER,               -- Quản lý duyệt hoàn thành sửa chữa
    status VARCHAR(50) DEFAULT 'EMERGENCY_LOCKED', -- EMERGENCY_LOCKED, IN_PROGRESS, RESOLVED
    FOREIGN KEY (court_id) REFERENCES courts(id) ON DELETE RESTRICT,
    FOREIGN KEY (reported_by_staff_id) REFERENCES users(id) ON DELETE RESTRICT,
    FOREIGN KEY (resolved_by_user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Bảng Mã giảm giá / Voucher đền bù sự cố (Vouchers)
CREATE TABLE IF NOT EXISTS vouchers (
    id INTEGER PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,          -- VD: COMPENSATION-S2-50, HELLO-PICKLEBALL
    user_id INTEGER,                           -- NULL nếu là voucher dùng chung; Có ID nếu là voucher tặng riêng khách bị sự cố
    discount_percent INTEGER DEFAULT 0,        -- VD: 20%, 50%
    discount_amount_max DECIMAL(12, 2),        -- Mức giảm tối đa
    valid_from TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    valid_to TIMESTAMP NOT NULL,
    is_used BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- =============================================================================
-- PHÂN HỆ 7: GIAO DỊCH THANH TOÁN & NHẬT KÝ HỆ THỐNG (AUDIT LOGS)
-- =============================================================================

-- Bảng Giao dịch thanh toán trực tuyến (Payment Transactions)
CREATE TABLE IF NOT EXISTS payment_transactions (
    id INTEGER PRIMARY KEY,
    booking_id INTEGER,
    provider VARCHAR(50) NOT NULL,             -- VNPAY, MOMO, VIETQR, INTERNAL_WALLET, CASH
    amount DECIMAL(12, 2) NOT NULL,
    transaction_code VARCHAR(100),             -- Mã giao dịch ngân hàng / cổng thanh toán
    transaction_type VARCHAR(50) DEFAULT 'PAYMENT', -- PAYMENT, REFUND
    status VARCHAR(50) DEFAULT 'SUCCESS',      -- PENDING, SUCCESS, FAILED
    raw_response TEXT,                         -- JSON Webhook lưu trữ đối soát
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES bookings(id) ON DELETE SET NULL
);

-- Bảng Nhật ký thao tác nhạy cảm (Audit Logs - Admin giám sát)
CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,                           -- Ai thực hiện thao tác
    action VARCHAR(100) NOT NULL,              -- EMERGENCY_LOCK, OVERRIDE_PRICE, REFUND_APPROVE, SWITCH_ROLE
    target_table VARCHAR(100),                 -- courts, bookings, price_rules
    record_id INTEGER,
    details TEXT,
    ip_address VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);
