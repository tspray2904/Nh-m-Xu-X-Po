-- =============================================================================
-- DỮ LIỆU MẪU ĐỂ CHẠY WEB DEMO (SEED DATA)
-- Đầy đủ 6 vai trò, các kịch bản thực tế: Guest Checkout, POS, Sự cố, HLV
-- =============================================================================

-- 1. Khởi tạo 6 vai trò chuẩn RBAC
INSERT INTO roles (id, code, name, description) VALUES
(1, 'ADMIN', 'Quản trị hệ thống', 'Quản trị kỹ thuật, API, sao lưu, bảo mật. Không can thiệp đặt sân/POS.'),
(2, 'MANAGER', 'Chủ sân / Quản lý', 'Quản trị kinh doanh, bảng giá, ca trực, kho, báo cáo, duyệt hoàn tiền.'),
(3, 'STAFF', 'Nhân viên trực ca', 'Vận hành tại quầy: Check-in QR, POS bán hàng, đặt hộ khách, khóa sân khẩn cấp.'),
(4, 'IN_HOUSE_COACH', 'HLV Cơ hữu', 'Nhân sự nội bộ: Xem lịch dạy, học viên, điểm danh các lớp của sân.'),
(5, 'FREELANCE_COACH', 'HLV Tự do (B2B)', 'Khách hàng đối tác: Thuê sân cố định định kỳ (Recurring), dẫn học viên ngoài vào tập.'),
(6, 'MEMBER', 'Khách hàng thành viên', 'Khách quen có tài khoản: Đặt sân bằng ví, tích điểm, tự chủ động đổi/hủy lịch.');

-- 2. Khởi tạo người dùng đại diện cho từng vai trò (Mật khẩu demo: 123456)
INSERT INTO users (id, role_id, full_name, phone, email, password_hash, status) VALUES
(1, 1, 'Nguyễn Quản Trị (Admin)', '0901000001', 'admin@pickleball.vn', '$2b$10$demoHashAdmin123456', 'ACTIVE'),
(2, 2, 'Trần Chủ Sân (Manager)', '0902000002', 'manager@pickleball.vn', '$2b$10$demoHashManager123', 'ACTIVE'),
(3, 3, 'Lê Văn Trực Ca (Staff)', '0903000003', 'staff.ca1@pickleball.vn', '$2b$10$demoHashStaff123', 'ACTIVE'),
(4, 4, 'Phạm Huấn Luyện (In-house)', '0904000004', 'coach.pham@pickleball.vn', '$2b$10$demoHashCoach123', 'ACTIVE'),
(5, 5, 'Hoàng Coach Ngoài (B2B)', '0905000005', 'coach.hoang@gmail.com', '$2b$10$demoHashCoachOut', 'ACTIVE'),
(6, 6, 'Đặng Thành Viên VIP', '0906000006', 'khachvip@gmail.com', '$2b$10$demoHashCustomer', 'ACTIVE');

-- 3. Thông tin Hội viên & Ví tiền cho khách quen
INSERT INTO memberships (id, user_id, tier, points_balance, wallet_balance) VALUES
(1, 6, 'GOLD', 450, 1500000.00);

-- 4. Cơ sở và Danh sách Sân
INSERT INTO branches (id, name, address, phone, open_time, close_time) VALUES
(1, 'Pickleball Hub Saigon - Cơ Sở 1', '123 Hoàng Văn Thụ, Phường 2, Tân Bình, TP.HCM', '02838999999', '06:00:00', '23:00:00');

INSERT INTO courts (id, branch_id, name, court_type, hourly_rate_standard, status) VALUES
(1, 1, 'Sân 1 - Thảm Trong Nhà (VIP)', 'INDOOR', 150000.00, 'ACTIVE'),
(2, 1, 'Sân 2 - Thảm Trong Nhà (Tiêu Chuẩn)', 'INDOOR', 130000.00, 'ACTIVE'),
(3, 1, 'Sân 3 - Ngoài Trời Có Mái Che', 'OUTDOOR', 110000.00, 'ACTIVE'),
(4, 1, 'Sân 4 - Sân Đào Tạo Riêng HLV', 'INDOOR', 130000.00, 'ACTIVE');

-- 5. Bảng giá khung giờ (Quy tắc giá linh hoạt)
INSERT INTO price_rules (id, branch_id, name, day_of_week, start_time, end_time, price_per_hour) VALUES
(1, 1, 'Giờ Vàng Buổi Tối (Cao điểm)', 'ALL', '17:00:00', '21:00:00', 200000.00),
(2, 1, 'Giờ Thường Ban Ngày', 'WEEKDAY', '06:00:00', '17:00:00', 120000.00),
(3, 1, 'Giờ Chơi Đêm (Ưu đãi)', 'ALL', '21:00:00', '23:00:00', 100000.00);

-- 6. Hàng hóa POS & Thiết bị cho thuê
INSERT INTO products (id, name, category, sale_price, cost_price, stock_quantity) VALUES
(1, 'Nước khoáng Lavie 500ml', 'DRINK', 15000.00, 5000.00, 120),
(2, 'Nước điện giải Revive Chanh Muối', 'DRINK', 20000.00, 9000.00, 85),
(3, 'Quấn cán vợt Pickleball Pro', 'ACCESSORY', 35000.00, 15000.00, 40),
(4, 'Bóng thi đấu Franklin X-40 (Quả)', 'ACCESSORY', 65000.00, 35000.00, 50),
(5, 'Thuê Vợt Carbon Joola T700 (1 giờ)', 'RENTAL_EQUIPMENT', 30000.00, 0.00, 10);

-- 7. Kịch bản Đơn Đặt Sân thực tế:
-- Đơn A: Khách vãng lai (Guest Checkout - Không cần tài khoản, trả trước 100% qua VietQR)
INSERT INTO bookings (id, booking_code, booking_type, user_id, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code) VALUES
(1, 'PKB-20261016-G01', 'ONLINE_GUEST', NULL, 'Trịnh Khách Mới', '0918111222', 400000.00, 0.00, 400000.00, 'PAID', 'CONFIRMED', 'QR_GUEST_20261016_01');

INSERT INTO booking_slots (id, booking_id, court_id, booking_date, start_time, end_time, slot_price) VALUES
(1, 1, 1, '2026-10-16', '18:00:00', '20:00:00', 400000.00);

-- Đơn B: Khách thành viên (Member - Đặt online trừ ví nội bộ, hưởng giảm giá)
INSERT INTO bookings (id, booking_code, booking_type, user_id, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code) VALUES
(2, 'PKB-20261016-M02', 'ONLINE_MEMBER', 6, NULL, NULL, 400000.00, 40000.00, 360000.00, 'PAID', 'CONFIRMED', 'QR_MEMBER_20261016_02');

INSERT INTO booking_slots (id, booking_id, court_id, booking_date, start_time, end_time, slot_price) VALUES
(2, 2, 2, '2026-10-16', '18:00:00', '20:00:00', 360000.00);

-- Đơn C: Khách Walk-in đến quầy (Nhân viên đặt hộ, thu tiền mặt)
INSERT INTO bookings (id, booking_code, booking_type, user_id, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code, created_by_staff_id, check_in_at) VALUES
(3, 'PKB-20261016-W03', 'OFFLINE_WALKIN', NULL, 'Khách Walkin Chú Ba', '0933444555', 200000.00, 0.00, 200000.00, 'PAID', 'COMPLETED', 'QR_WALKIN_20261016_03', 3, '2026-10-16 17:02:10');

INSERT INTO booking_slots (id, booking_id, court_id, booking_date, start_time, end_time, slot_price) VALUES
(3, 3, 3, '2026-10-16', '17:00:00', '18:00:00', 200000.00);

-- 8. Lớp học do sân tổ chức (HLV Cơ Hữu dạy)
INSERT INTO classes (id, name, court_id, coach_id, recurring_days, start_time, end_time, start_date, end_date, tuition_fee, status) VALUES
(1, 'Khóa Nhập Môn Pickleball K12', 4, 4, 'TUE,THU,SAT', '18:00:00', '19:30:00', '2026-10-01', '2026-10-31', 1200000.00, 'IN_PROGRESS');

-- 9. Hợp đồng thuê sân cố định hàng tháng (HLV Tự Do B2B)
INSERT INTO freelance_coach_contracts (id, coach_id, court_id, recurring_days, start_time, end_time, monthly_fee, deposit_amount, status) VALUES
(1, 5, 2, 'MON,WED,FRI', '19:00:00', '21:00:00', 6000000.00, 2000000.00, 'ACTIVE');

-- 10. Kịch bản Xử lý sự cố cơ sở vật chất đột xuất (Staff First Responder)
INSERT INTO facility_incidents (id, court_id, reported_by_staff_id, incident_type, severity, description, proof_image_url, status) VALUES
(1, 3, 3, 'BROKEN_NET', 'HIGH', 'Khách đánh banh gãy thanh căng lưới giữa sân lúc 16h45, cần thay cáp mới.', '/uploads/incidents/san3_luoi_rach_20261016.jpg', 'EMERGENCY_LOCKED');

-- Voucher đền bù cho khách bị ảnh hưởng vì sự cố Sân 3
INSERT INTO vouchers (id, code, user_id, discount_percent, discount_amount_max, valid_to, is_used) VALUES
(1, 'COMPENSATION-SAN3-50', 6, 50, 200000.00, '2026-11-16 23:59:59', FALSE);

-- 11. Bàn giao ca trực & Bán hàng POS tại quầy
INSERT INTO staff_shifts (id, staff_id, branch_id, shift_date, start_time, starting_cash, status) VALUES
(1, 3, 1, '2026-10-16', '2026-10-16 14:00:00', 1000000.00, 'OPEN');

INSERT INTO pos_orders (id, shift_id, staff_id, booking_id, total_amount, payment_method, payment_status) VALUES
(1, 1, 3, 3, 55000.00, 'CASH', 'PAID');

INSERT INTO pos_order_items (id, order_id, product_id, quantity, unit_price, item_type) VALUES
(1, 1, 1, 1, 15000.00, 'SELL'),
(2, 1, 2, 2, 20000.00, 'SELL');

-- 12. Giao dịch thanh toán mẫu & Nhật ký Audit Log của Admin
INSERT INTO payment_transactions (id, booking_id, provider, amount, transaction_code, status) VALUES
(1, 1, 'VIETQR', 400000.00, 'VQR_TXN_98721345', 'SUCCESS'),
(2, 2, 'INTERNAL_WALLET', 360000.00, 'WALLET_TXN_112233', 'SUCCESS');

INSERT INTO audit_logs (id, user_id, action, target_table, record_id, details) VALUES
(1, 3, 'EMERGENCY_LOCK_COURT', 'courts', 3, 'Nhân viên Lê Văn Trực Ca khóa khẩn cấp Sân 3 vì sự cố gãy thanh lưới.');
