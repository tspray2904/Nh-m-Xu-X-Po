import os
import sqlite3
import json
import random
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='templates')

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'pickleball_demo.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'schema.sql')
SEED_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'seed.sql')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def log_audit(conn, user_id, action, target_table, record_id, details):
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO audit_logs (user_id, action, target_table, record_id, details)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, action, target_table, record_id, details))
    conn.commit()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/state', methods=['GET'])
def get_state():
    conn = get_db()
    cursor = conn.cursor()

    # 1. Courts
    cursor.execute("SELECT * FROM courts ORDER BY id ASC")
    courts = [dict(row) for row in cursor.fetchall()]

    # 2. Bookings with slots
    cursor.execute("""
        SELECT b.*, bs.court_id, bs.booking_date, bs.start_time, bs.end_time, bs.slot_price,
               c.name as court_name, u.full_name as member_name
        FROM bookings b
        JOIN booking_slots bs ON b.id = bs.booking_id
        JOIN courts c ON bs.court_id = c.id
        LEFT JOIN users u ON b.user_id = u.id
        ORDER BY b.id DESC
    """)
    bookings = [dict(row) for row in cursor.fetchall()]

    # 3. Products
    cursor.execute("SELECT * FROM products WHERE is_active = 1")
    products = [dict(row) for row in cursor.fetchall()]

    # 4. POS Orders
    cursor.execute("""
        SELECT po.*, u.full_name as staff_name
        FROM pos_orders po
        JOIN users u ON po.staff_id = u.id
        ORDER BY po.id DESC LIMIT 10
    """)
    pos_orders = [dict(row) for row in cursor.fetchall()]

    # 5. Incidents
    cursor.execute("""
        SELECT fi.*, c.name as court_name, u.full_name as reporter_name
        FROM facility_incidents fi
        JOIN courts c ON fi.court_id = c.id
        JOIN users u ON fi.reported_by_staff_id = u.id
        ORDER BY fi.id DESC
    """)
    incidents = [dict(row) for row in cursor.fetchall()]

    # 6. Audit Logs
    cursor.execute("""
        SELECT al.*, u.full_name as user_name, r.name as role_name
        FROM audit_logs al
        LEFT JOIN users u ON al.user_id = u.id
        LEFT JOIN roles r ON u.role_id = r.id
        ORDER BY al.id DESC LIMIT 20
    """)
    audit_logs = [dict(row) for row in cursor.fetchall()]

    # 7. Member info (Dang Thanh Vien)
    cursor.execute("""
        SELECT u.id, u.full_name, u.phone, m.tier, m.points_balance, m.wallet_balance
        FROM users u
        JOIN memberships m ON u.id = m.user_id
        WHERE u.id = 6
    """)
    member = dict(cursor.fetchone() or {})

    # 8. Coach Class & Attendance
    cursor.execute("""
        SELECT c.*, co.name as court_name, u.full_name as coach_name
        FROM classes c
        JOIN courts co ON c.court_id = co.id
        JOIN users u ON c.coach_id = u.id
        WHERE c.id = 1
    """)
    coach_class = dict(cursor.fetchone() or {})

    # 9. Freelance Coach Contract
    cursor.execute("""
        SELECT fc.*, co.name as court_name, u.full_name as coach_name
        FROM freelance_coach_contracts fc
        JOIN courts co ON fc.court_id = co.id
        JOIN users u ON fc.coach_id = u.id
        WHERE fc.id = 1
    """)
    freelance_contract = dict(cursor.fetchone() or {})

    # 10. Available Vouchers
    cursor.execute("SELECT * FROM vouchers WHERE is_used = 0")
    vouchers = [dict(row) for row in cursor.fetchall()]

    # 11. Price Rules
    cursor.execute("SELECT * FROM price_rules WHERE is_active = 1")
    price_rules = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return jsonify({
        "status": "success",
        "courts": courts,
        "bookings": bookings,
        "products": products,
        "pos_orders": pos_orders,
        "incidents": incidents,
        "audit_logs": audit_logs,
        "member": member,
        "coach_class": coach_class,
        "freelance_contract": freelance_contract,
        "vouchers": vouchers,
        "price_rules": price_rules
    })

@app.route('/api/bookings/guest', methods=['POST'])
def book_guest():
    data = request.json or {}
    guest_name = data.get('guest_name')
    guest_phone = data.get('guest_phone')
    court_id = int(data.get('court_id', 1))
    booking_date = data.get('booking_date', datetime.now().strftime('%Y-%m-%d'))
    start_time = data.get('start_time', '18:00:00')
    end_time = data.get('end_time', '20:00:00')
    amount = float(data.get('amount', 400000))

    if not guest_name or not guest_phone:
        return jsonify({"status": "error", "message": "Vui lòng nhập Tên và Số điện thoại"}), 400

    conn = get_db()
    cursor = conn.cursor()

    # Check if court is active
    cursor.execute("SELECT status, name FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang bị khóa sự cố khẩn cấp, không thể đặt!"}), 400

    # Generate booking code & QR
    code_suffix = f"{random.randint(1000, 9999)}"
    booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-G{code_suffix}"
    qr_code = f"QR_GUEST_{booking_code}"

    cursor.execute("""
        INSERT INTO bookings (booking_code, booking_type, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
        VALUES (?, 'ONLINE_GUEST', ?, ?, ?, 0, ?, 'PAID', 'CONFIRMED', ?)
    """, (booking_code, guest_name, guest_phone, amount, amount, qr_code))
    booking_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (booking_id, court_id, booking_date, start_time, end_time, amount))

    log_audit(conn, None, 'GUEST_BOOKING', 'bookings', booking_id, f"Khách vãng lai {guest_name} ({guest_phone}) đặt {court['name']} khung {start_time}-{end_time} thanh toán VietQR.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"Đặt sân thành công! Mã đơn: {booking_code}",
        "booking_code": booking_code,
        "qr_code": qr_code
    })

@app.route('/api/bookings/member', methods=['POST'])
def book_member():
    data = request.json or {}
    court_id = int(data.get('court_id', 2))
    booking_date = data.get('booking_date', datetime.now().strftime('%Y-%m-%d'))
    start_time = data.get('start_time', '18:00:00')
    end_time = data.get('end_time', '20:00:00')
    total_amount = float(data.get('amount', 400000))
    use_voucher = data.get('use_voucher', False)

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT status, name FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang bị khóa sự cố!"}), 400

    # Discount: 10% for Gold member + voucher if applicable
    discount = total_amount * 0.10
    if use_voucher:
        discount += 100000 # voucher compensation discount
    final_amount = max(0, total_amount - discount)

    # Check member wallet balance
    cursor.execute("SELECT wallet_balance, points_balance FROM memberships WHERE user_id = 6")
    m = cursor.fetchone()
    if m['wallet_balance'] < final_amount:
        conn.close()
        return jsonify({"status": "error", "message": "Số dư ví nội bộ không đủ!"}), 400

    new_wallet = m['wallet_balance'] - final_amount
    new_points = m['points_balance'] + int(final_amount / 10000)
    cursor.execute("UPDATE memberships SET wallet_balance = ?, points_balance = ? WHERE user_id = 6", (new_wallet, new_points))

    booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-M{random.randint(1000, 9999)}"
    qr_code = f"QR_MEMBER_{booking_code}"

    cursor.execute("""
        INSERT INTO bookings (booking_code, booking_type, user_id, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
        VALUES (?, 'ONLINE_MEMBER', 6, ?, ?, ?, 'PAID', 'CONFIRMED', ?)
    """, (booking_code, total_amount, discount, final_amount, qr_code))
    booking_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (booking_id, court_id, booking_date, start_time, end_time, final_amount))

    if use_voucher:
        cursor.execute("UPDATE vouchers SET is_used = 1 WHERE user_id = 6")

    log_audit(conn, 6, 'MEMBER_BOOKING', 'bookings', booking_id, f"Khách quen Đặng Thành Viên (Gold) đặt {court['name']}, trừ ví {final_amount:,.0f} VND (giảm {discount:,.0f} VND).")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"Đặt sân thành công từ ví! Số dư mới: {new_wallet:,.0f} VND",
        "booking_code": booking_code
    })

@app.route('/api/bookings/walkin', methods=['POST'])
def book_walkin():
    data = request.json or {}
    court_id = int(data.get('court_id', 3))
    customer_name = data.get('customer_name', 'Khách Walkin Quầy')
    customer_phone = data.get('customer_phone', '0988777666')
    hours = int(data.get('hours', 1))
    payment_method = data.get('payment_method', 'CASH')
    rate = 200000 if data.get('is_peak', True) else 120000
    amount = rate * hours

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT status, name FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang khóa khẩn cấp!"}), 400

    booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-W{random.randint(1000, 9999)}"
    qr_code = f"QR_WALKIN_{booking_code}"

    cursor.execute("""
        INSERT INTO bookings (booking_code, booking_type, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code, created_by_staff_id, check_in_at)
        VALUES (?, 'OFFLINE_WALKIN', ?, ?, ?, 0, ?, 'PAID', 'COMPLETED', ?, 3, CURRENT_TIMESTAMP)
    """, (booking_code, customer_name, customer_phone, amount, amount, qr_code))
    booking_id = cursor.lastrowid

    now_h = datetime.now().hour
    start_time = f"{now_h:02d}:00:00"
    end_time = f"{(now_h + hours):02d}:00:00"

    cursor.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, ?, CURRENT_DATE, ?, ?, ?)
    """, (booking_id, court_id, start_time, end_time, amount))

    log_audit(conn, 3, 'STAFF_WALKIN_BOOKING', 'bookings', booking_id, f"Nhân viên Lê Văn Trực Ca đặt hộ khách Walkin {customer_name} tại quầy ({court['name']}), thu tiền {payment_method}: {amount:,.0f} VND.")
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": f"Tạo đơn quầy thành công! Khách đã được Check-in vào {court['name']}."})

@app.route('/api/bookings/checkin', methods=['POST'])
def checkin():
    data = request.json or {}
    booking_id = data.get('booking_id')
    code = data.get('code')

    conn = get_db()
    cursor = conn.cursor()

    if booking_id:
        cursor.execute("UPDATE bookings SET check_in_at = CURRENT_TIMESTAMP, booking_status = 'COMPLETED' WHERE id = ?", (booking_id,))
    elif code:
        cursor.execute("UPDATE bookings SET check_in_at = CURRENT_TIMESTAMP, booking_status = 'COMPLETED' WHERE qr_checkin_code = ? OR booking_code = ?", (code, code))
    
    log_audit(conn, 3, 'STAFF_CHECKIN', 'bookings', booking_id or 0, f"Nhân viên Lê Văn Trực Ca quét mã check-in đón khách vào sân.")
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Quét mã QR Check-in thành công! Chúc quý khách thi đấu vui vẻ."})

@app.route('/api/incidents/emergency-lock', methods=['POST'])
def emergency_lock():
    data = request.json or {}
    court_id = int(data.get('court_id', 3))
    incident_type = data.get('incident_type', 'BROKEN_NET')
    severity = data.get('severity', 'HIGH')
    description = data.get('description', 'Sự cố hư hỏng đột xuất tại sân 50B Nguyễn Du')
    proof_image = data.get('proof_image', '/uploads/incidents/san3_luoi_rach.jpg')

    conn = get_db()
    cursor = conn.cursor()

    # 1. Lock court status
    cursor.execute("UPDATE courts SET status = 'EMERGENCY_LOCKED' WHERE id = ?", (court_id,))

    # 2. Insert incident ticket
    cursor.execute("""
        INSERT INTO facility_incidents (court_id, reported_by_staff_id, incident_type, severity, description, proof_image_url, status)
        VALUES (?, 3, ?, ?, ?, ?, 'EMERGENCY_LOCKED')
    """, (court_id, incident_type, severity, description, proof_image))
    incident_id = cursor.lastrowid

    # 3. Issue compensation voucher for affected members
    cursor.execute("""
        INSERT INTO vouchers (code, user_id, discount_percent, discount_amount_max, valid_to, is_used)
        VALUES (?, 6, 50, 200000, datetime('now', '+30 days'), 0)
    """, (f"COMPENSATION-SAN{court_id}-{random.randint(100, 999)}",))

    cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
    court_name = cursor.fetchone()['name']

    log_audit(conn, 3, 'EMERGENCY_LOCK', 'courts', court_id, f"NHÂN VIÊN KHÓA KHẨN CẤP: {court_name} do {incident_type}. Đã phát voucher đền bù 50% cho khách bị ảnh hưởng.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success", 
        "message": f"Đã khóa khẩn cấp {court_name} thành công trong 30 giây! Đã thông báo tới Quản lý và tặng Voucher đền bù 50% cho khách."
    })

@app.route('/api/incidents/resolve', methods=['POST'])
def resolve_incident():
    data = request.json or {}
    court_id = int(data.get('court_id', 3))

    conn = get_db()
    cursor = conn.cursor()

    # Manager approves reopening
    cursor.execute("UPDATE courts SET status = 'ACTIVE' WHERE id = ?", (court_id,))
    cursor.execute("UPDATE facility_incidents SET status = 'RESOLVED', actual_fix_at = CURRENT_TIMESTAMP, resolved_by_user_id = 2 WHERE court_id = ? AND status = 'EMERGENCY_LOCKED'", (court_id,))

    cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
    court_name = cursor.fetchone()['name']

    log_audit(conn, 2, 'RESOLVE_INCIDENT', 'courts', court_id, f"QUẢN LÝ DUYỆT NGHIỆM THU: {court_name} đã khắc phục xong sự cố, mở lại bán vé bình thường.")
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": f"Quản lý đã nghiệm thu thành công! {court_name} đã sẵn sàng hoạt động trở lại."})

@app.route('/api/pos/order', methods=['POST'])
def pos_order():
    data = request.json or {}
    product_id = int(data.get('product_id', 1))
    quantity = int(data.get('quantity', 1))
    payment_method = data.get('payment_method', 'CASH')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT name, sale_price, stock_quantity FROM products WHERE id = ?", (product_id,))
    p = cursor.fetchone()
    if not p:
        conn.close()
        return jsonify({"status": "error", "message": "Sản phẩm không tồn tại"}), 400

    total_amount = p['sale_price'] * quantity

    cursor.execute("""
        INSERT INTO pos_orders (shift_id, staff_id, total_amount, payment_method, payment_status)
        VALUES (1, 3, ?, ?, 'PAID')
    """, (total_amount, payment_method))
    order_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO pos_order_items (order_id, product_id, quantity, unit_price, item_type)
        VALUES (?, ?, ?, ?, 'SELL')
    """, (order_id, product_id, quantity, p['sale_price']))

    cursor.execute("UPDATE products SET stock_quantity = stock_quantity - ? WHERE id = ?", (quantity, product_id))

    log_audit(conn, 3, 'POS_SALE', 'pos_orders', order_id, f"Nhân viên bán {quantity}x {p['name']} tại quầy, thu {payment_method}: {total_amount:,.0f} VND.")
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": f"Đã in hóa đơn POS! Tổng cộng: {total_amount:,.0f} VND."})

@app.route('/api/coach/attendance', methods=['POST'])
def coach_attendance():
    data = request.json or {}
    student_name = data.get('student_name', 'Học viên Nguyễn Văn An')
    status = data.get('status', 'ATTENDED')

    conn = get_db()
    log_audit(conn, 4, 'COACH_ATTENDANCE', 'class_attendances', 1, f"HLV Phạm Huấn Luyện điểm danh '{student_name}': {status}.")
    conn.close()

    return jsonify({"status": "success", "message": f"Điểm danh thành công: {student_name} -> {status}"})

if __name__ == '__main__':
    print("Starting Pickleball 50B Nguyen Du Web Demo on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=False)
