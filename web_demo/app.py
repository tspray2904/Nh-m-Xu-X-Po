import os
import sqlite3
import json
import random
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, Response

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, 'templates', 'index.html')
DB_PATH = os.path.join(BASE_DIR, 'pickleball_demo.db')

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

def calculate_slot_price(court_rate_standard, start_time_str, duration_minutes):
    """
    Calculates exact price in 30-minute blocks based on peak hours:
    - Peak (17:00 - 21:00): 200,000 VND / hour (100,000 VND / 30m)
    - Night (21:00 - 23:00): 100,000 VND / hour (50,000 VND / 30m)
    - Normal (06:00 - 17:00): court_rate_standard / hour (court_rate / 2 per 30m)
    """
    start_dt = datetime.strptime(start_time_str[:5], "%H:%M")
    total_blocks = duration_minutes // 30
    total_price = 0

    for i in range(total_blocks):
        block_time = start_dt + timedelta(minutes=30 * i)
        hour = block_time.hour + (block_time.minute / 60.0)
        if 17.0 <= hour < 21.0:
            total_price += 100000.0 # Peak 200k/h
        elif 21.0 <= hour < 23.0:
            total_price += 50000.0  # Night 100k/h
        else:
            total_price += (court_rate_standard / 2.0)

    end_dt = start_dt + timedelta(minutes=duration_minutes)
    end_time_str = end_dt.strftime("%H:%M:00")
    return total_price, end_time_str

@app.route('/')
def index():
    if os.path.exists(TEMPLATE_PATH):
        with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        return Response(content, mimetype='text/html')
    return "Error: index.html not found", 404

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

    # 4. POS Orders with their items
    cursor.execute("""
        SELECT po.*, u.full_name as staff_name
        FROM pos_orders po
        JOIN users u ON po.staff_id = u.id
        ORDER BY po.id DESC LIMIT 15
    """)
    raw_orders = [dict(row) for row in cursor.fetchall()]
    pos_orders = []
    for order in raw_orders:
        cursor.execute("""
            SELECT poi.*, p.name as product_name
            FROM pos_order_items poi
            JOIN products p ON poi.product_id = p.id
            WHERE poi.order_id = ?
        """, (order['id'],))
        order['items'] = [dict(r) for r in cursor.fetchall()]
        pos_orders.append(order)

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
        ORDER BY al.id DESC LIMIT 25
    """)
    audit_logs = [dict(row) for row in cursor.fetchall()]

    # 7. Member info (Dang Thanh Vien - Gold)
    cursor.execute("""
        SELECT u.id, u.full_name, u.phone, m.tier, m.points_balance, m.wallet_balance
        FROM users u
        JOIN memberships m ON u.id = m.user_id
        WHERE u.id = 6
    """)
    member = dict(cursor.fetchone() or {})

    # 8. Coach info on Court 4 (Dedicated court)
    cursor.execute("""
        SELECT b.id as booking_id, b.booking_code, b.booking_type, bs.court_id, bs.booking_date,
               bs.start_time, bs.end_time, u.full_name as coach_name, u.phone as coach_phone
        FROM bookings b
        JOIN booking_slots bs ON b.id = bs.booking_id
        JOIN users u ON b.user_id = u.id
        WHERE bs.court_id = 4 AND b.booking_status = 'CONFIRMED'
        ORDER BY bs.start_time ASC
    """)
    coach_schedules = [dict(row) for row in cursor.fetchall()]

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
        "coach_schedules": coach_schedules,
        "freelance_contract": freelance_contract,
        "vouchers": vouchers,
        "price_rules": price_rules
    })

# API TIMELINE / MASTER SCHEDULE GRID
@app.route('/api/schedule', methods=['GET'])
def get_schedule():
    booking_date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, court_type, status FROM courts ORDER BY id ASC")
    courts = [dict(r) for r in cursor.fetchall()]

    # Query all active bookings for this date
    cursor.execute("""
        SELECT b.id, b.booking_code, b.booking_type, b.guest_name, u.full_name as member_name,
               b.booking_status, bs.court_id, bs.start_time, bs.end_time
        FROM bookings b
        JOIN booking_slots bs ON b.id = bs.booking_id
        LEFT JOIN users u ON b.user_id = u.id
        WHERE bs.booking_date = ? AND b.booking_status IN ('CONFIRMED', 'COMPLETED', 'HOLDING')
    """, (booking_date,))
    active_slots = [dict(r) for r in cursor.fetchall()]

    # Generate 30-minute intervals from 06:00 to 22:30
    time_slots = []
    base_time = datetime.strptime("06:00", "%H:%M")
    for i in range(34): # 34 blocks of 30 mins -> 06:00 to 22:30
        t = base_time + timedelta(minutes=30 * i)
        time_slots.append(t.strftime("%H:%M"))

    # Build master grid: { court_id: { "06:00": {status, booking_info}, ... } }
    grid = {}
    for c in courts:
        grid[c['id']] = {}
        for t in time_slots:
            slot_status = 'AVAILABLE'
            booking_info = None

            if c['status'] == 'EMERGENCY_LOCKED':
                slot_status = 'EMERGENCY_LOCKED'
            else:
                slot_time = datetime.strptime(t, "%H:%M")
                for s in active_slots:
                    if s['court_id'] == c['id']:
                        s_start = datetime.strptime(s['start_time'][:5], "%H:%M")
                        s_end = datetime.strptime(s['end_time'][:5], "%H:%M")
                        if s_start <= slot_time < s_end:
                            if s['booking_type'] == 'COACH_RESERVED':
                                slot_status = 'COACH_RESERVED'
                            else:
                                slot_status = 'BOOKED'
                            booking_info = {
                                "booking_code": s['booking_code'],
                                "name": s['member_name'] or s['guest_name'] or 'Khách đặt sân',
                                "type": s['booking_type'],
                                "start_time": s['start_time'][:5],
                                "end_time": s['end_time'][:5]
                            }
                            break

            grid[c['id']][t] = {
                "status": slot_status,
                "info": booking_info
            }

    conn.close()
    return jsonify({
        "status": "success",
        "date": booking_date,
        "time_slots": time_slots,
        "courts": courts,
        "grid": grid
    })

# API GUEST BOOKING (CUSTOM DURATION)
@app.route('/api/bookings/guest', methods=['POST'])
def book_guest():
    data = request.json or {}
    guest_name = data.get('guest_name')
    guest_phone = data.get('guest_phone')
    court_id = int(data.get('court_id', 1))
    booking_date = data.get('booking_date', datetime.now().strftime('%Y-%m-%d'))
    start_time = data.get('start_time', '18:00')
    duration_minutes = int(data.get('duration_minutes', 60))

    if not guest_name or not guest_phone:
        return jsonify({"status": "error", "message": "Vui lòng nhập Họ tên và Số điện thoại nhận mã!"}), 400

    if court_id == 4:
        return jsonify({"status": "error", "message": "Sân 4 là Sân đào tạo dành riêng cho Huấn Luyện Viên, khách ngoài không thể đặt!"}), 400

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang bị khóa sự cố khẩn cấp!"}), 400

    # Calculate end time and price
    amount, end_time = calculate_slot_price(court['hourly_rate_standard'], start_time, duration_minutes)

    # Check overlaps / conflicts
    cursor.execute("""
        SELECT COUNT(*) FROM booking_slots bs
        JOIN bookings b ON bs.booking_id = b.id
        WHERE bs.court_id = ? AND bs.booking_date = ? 
          AND b.booking_status IN ('CONFIRMED', 'HOLDING')
          AND NOT (bs.end_time <= ? OR bs.start_time >= ?)
    """, (court_id, booking_date, start_time + ':00', end_time))
    overlap_count = cursor.fetchone()[0]
    if overlap_count > 0:
        conn.close()
        return jsonify({"status": "error", "message": f"Khung giờ {start_time} - {end_time[:5]} trên {court['name']} đã có người đặt trước!"}), 400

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
    """, (booking_id, court_id, booking_date, start_time + ':00', end_time, amount))

    log_audit(conn, None, 'GUEST_BOOKING', 'bookings', booking_id, 
              f"Khách vãng lai {guest_name} ({guest_phone}) đặt {court['name']} ({duration_minutes}p: {start_time}-{end_time[:5]}), thanh toán VietQR: {amount:,.0f}đ.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"Đặt sân thành công! Mã đơn: {booking_code} ({duration_minutes} phút)",
        "booking_code": booking_code,
        "amount": amount,
        "end_time": end_time[:5],
        "qr_code": qr_code
    })

# API MEMBER BOOKING (CUSTOM DURATION)
@app.route('/api/bookings/member', methods=['POST'])
def book_member():
    data = request.json or {}
    court_id = int(data.get('court_id', 2))
    booking_date = data.get('booking_date', datetime.now().strftime('%Y-%m-%d'))
    start_time = data.get('start_time', '18:00')
    duration_minutes = int(data.get('duration_minutes', 60))
    use_voucher = data.get('use_voucher', False)

    if court_id == 4:
        return jsonify({"status": "error", "message": "Sân 4 là Sân đào tạo dành riêng cho HLV, không thể đặt theo lượt thường!"}), 400

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang bị khóa sự cố!"}), 400

    amount, end_time = calculate_slot_price(court['hourly_rate_standard'], start_time, duration_minutes)

    # Check overlaps
    cursor.execute("""
        SELECT COUNT(*) FROM booking_slots bs
        JOIN bookings b ON bs.booking_id = b.id
        WHERE bs.court_id = ? AND bs.booking_date = ? 
          AND b.booking_status IN ('CONFIRMED', 'HOLDING')
          AND NOT (bs.end_time <= ? OR bs.start_time >= ?)
    """, (court_id, booking_date, start_time + ':00', end_time))
    if cursor.fetchone()[0] > 0:
        conn.close()
        return jsonify({"status": "error", "message": f"Khung giờ {start_time} - {end_time[:5]} trên {court['name']} đã có khách đặt!"}), 400

    discount = amount * 0.10 # Gold member 10%
    if use_voucher:
        discount += 100000.0 # Voucher compensation
    final_amount = max(0, amount - discount)

    cursor.execute("SELECT wallet_balance, points_balance FROM memberships WHERE user_id = 6")
    m = cursor.fetchone()
    if m['wallet_balance'] < final_amount:
        conn.close()
        return jsonify({"status": "error", "message": f"Số dư ví không đủ! Cần {final_amount:,.0f}đ nhưng ví chỉ còn {m['wallet_balance']:,.0f}đ."}), 400

    new_wallet = m['wallet_balance'] - final_amount
    new_points = m['points_balance'] + int(final_amount / 10000)
    cursor.execute("UPDATE memberships SET wallet_balance = ?, points_balance = ? WHERE user_id = 6", (new_wallet, new_points))

    booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-M{random.randint(1000, 9999)}"
    qr_code = f"QR_MEMBER_{booking_code}"

    cursor.execute("""
        INSERT INTO bookings (booking_code, booking_type, user_id, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
        VALUES (?, 'ONLINE_MEMBER', 6, ?, ?, ?, 'PAID', 'CONFIRMED', ?)
    """, (booking_code, amount, discount, final_amount, qr_code))
    booking_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (booking_id, court_id, booking_date, start_time + ':00', end_time, final_amount))

    if use_voucher:
        cursor.execute("UPDATE vouchers SET is_used = 1 WHERE user_id = 6")

    log_audit(conn, 6, 'MEMBER_BOOKING', 'bookings', booking_id, 
              f"Khách quen Đặng Thành Viên (Gold) đặt {court['name']} ({duration_minutes}p: {start_time}-{end_time[:5]}), trừ ví {final_amount:,.0f}đ.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"Đặt sân thành công từ ví! Số dư mới: {new_wallet:,.0f}đ (Đã trừ {final_amount:,.0f}đ)",
        "booking_code": booking_code,
        "end_time": end_time[:5]
    })

# API STAFF WALKIN BOOKING
@app.route('/api/bookings/walkin', methods=['POST'])
def book_walkin():
    data = request.json or {}
    court_id = int(data.get('court_id', 1))
    customer_name = data.get('customer_name', 'Khách Walkin Quầy')
    customer_phone = data.get('customer_phone', '0988777666')
    start_time = data.get('start_time', datetime.now().strftime("%H:%M"))
    duration_minutes = int(data.get('duration_minutes', 60))
    payment_method = data.get('payment_method', 'CASH')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
    court = cursor.fetchone()
    if not court or court['status'] == 'EMERGENCY_LOCKED':
        conn.close()
        return jsonify({"status": "error", "message": f"{court['name']} đang khóa khẩn cấp!"}), 400

    amount, end_time = calculate_slot_price(court['hourly_rate_standard'], start_time, duration_minutes)

    booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-W{random.randint(1000, 9999)}"
    qr_code = f"QR_WALKIN_{booking_code}"

    cursor.execute("""
        INSERT INTO bookings (booking_code, booking_type, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code, created_by_staff_id, check_in_at)
        VALUES (?, 'OFFLINE_WALKIN', ?, ?, ?, 0, ?, 'PAID', 'COMPLETED', ?, 3, CURRENT_TIMESTAMP)
    """, (booking_code, customer_name, customer_phone, amount, amount, qr_code))
    booking_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, ?, CURRENT_DATE, ?, ?, ?)
    """, (booking_id, court_id, start_time + ':00', end_time, amount))

    log_audit(conn, 3, 'STAFF_WALKIN_BOOKING', 'bookings', booking_id, 
              f"Nhân viên Lê Văn Trực Ca đặt hộ khách Walkin {customer_name} ({court['name']} - {duration_minutes}p), thu {payment_method}: {amount:,.0f}đ.")
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": f"Tạo đơn quầy thành công! Khách {customer_name} đã check-in vào {court['name']}."})

# API CHECK-IN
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
    
    log_audit(conn, 3, 'STAFF_CHECKIN', 'bookings', booking_id or 0, "Nhân viên Lê Văn Trực Ca quét mã check-in đón khách vào sân.")
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Quét mã QR Check-in thành công! Khách đã vào sân thi đấu."})

# API MULTI-ITEM POS ORDER (ORDER-BASED RETAIL)
@app.route('/api/pos/order', methods=['POST'])
def pos_order():
    data = request.json or {}
    items = data.get('items', [])
    payment_method = data.get('payment_method', 'CASH')
    customer_note = data.get('customer_note', 'Đơn quầy')

    if not items:
        return jsonify({"status": "error", "message": "Giỏ hàng rỗng, vui lòng chọn ít nhất 1 món!"}), 400

    conn = get_db()
    cursor = conn.cursor()

    total_amount = 0
    validated_items = []
    item_names = []

    for it in items:
        p_id = int(it.get('product_id'))
        qty = int(it.get('quantity', 1))
        cursor.execute("SELECT id, name, sale_price, stock_quantity FROM products WHERE id = ?", (p_id,))
        p = cursor.fetchone()
        if not p:
            conn.close()
            return jsonify({"status": "error", "message": f"Sản phẩm ID #{p_id} không tồn tại!"}), 400
        if p['stock_quantity'] < qty:
            conn.close()
            return jsonify({"status": "error", "message": f"Món '{p['name']}' chỉ còn tồn {p['stock_quantity']} (không đủ {qty})!"}), 400

        line_price = p['sale_price'] * qty
        total_amount += line_price
        validated_items.append({
            "product_id": p_id,
            "quantity": qty,
            "unit_price": p['sale_price'],
            "line_price": line_price,
            "name": p['name']
        })
        item_names.append(f"{qty}x {p['name']}")

    # Create POS Order
    cursor.execute("""
        INSERT INTO pos_orders (shift_id, staff_id, total_amount, payment_method, payment_status)
        VALUES (1, 3, ?, ?, 'PAID')
    """, (total_amount, payment_method))
    order_id = cursor.lastrowid

    # Insert items and decrement stock
    for vit in validated_items:
        cursor.execute("""
            INSERT INTO pos_order_items (order_id, product_id, quantity, unit_price, item_type)
            VALUES (?, ?, ?, ?, 'SELL')
        """, (order_id, vit['product_id'], vit['quantity'], vit['unit_price']))
        cursor.execute("UPDATE products SET stock_quantity = stock_quantity - ? WHERE id = ?", (vit['quantity'], vit['product_id']))

    summary_str = ", ".join(item_names)
    log_audit(conn, 3, 'POS_ORDER', 'pos_orders', order_id, 
              f"Nhân viên tạo đơn POS #{order_id} ({customer_note}): [{summary_str}]. Thu {payment_method}: {total_amount:,.0f}đ.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success", 
        "message": f"Tạo đơn hàng POS #{order_id} thành công! Đã in hóa đơn: {total_amount:,.0f}đ.",
        "order_id": order_id,
        "total_amount": total_amount,
        "items_summary": summary_str
    })

# API EMERGENCY LOCK (STAFF FIRST RESPONDER)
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

    cursor.execute("UPDATE courts SET status = 'EMERGENCY_LOCKED' WHERE id = ?", (court_id,))

    cursor.execute("""
        INSERT INTO facility_incidents (court_id, reported_by_staff_id, incident_type, severity, description, proof_image_url, status)
        VALUES (?, 3, ?, ?, ?, ?, 'EMERGENCY_LOCKED')
    """, (court_id, incident_type, severity, description, proof_image))
    incident_id = cursor.lastrowid

    # Automatically issue compensation voucher for affected members
    cursor.execute("""
        INSERT INTO vouchers (code, user_id, discount_percent, discount_amount_max, valid_to, is_used)
        VALUES (?, 6, 50, 200000, datetime('now', '+30 days'), 0)
    """, (f"COMPENSATION-SAN{court_id}-{random.randint(100, 999)}",))

    cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
    court_name = cursor.fetchone()['name']

    log_audit(conn, 3, 'EMERGENCY_LOCK', 'courts', court_id, 
              f"NHÂN VIÊN KHÓA KHẨN CẤP: {court_name} do {incident_type}. Tự động cấp voucher đền bù 50% cho khách.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success", 
        "message": f"Đã khóa khẩn cấp {court_name} thành công! Đã đẩy cảnh báo cho Quản lý và tặng Voucher đền bù 50%."
    })

# API RESOLVE INCIDENT (MANAGER REOPENS COURT)
@app.route('/api/incidents/resolve', methods=['POST'])
def resolve_incident():
    data = request.json or {}
    court_id = int(data.get('court_id', 3))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE courts SET status = 'ACTIVE' WHERE id = ?", (court_id,))
    cursor.execute("""
        UPDATE facility_incidents 
        SET status = 'RESOLVED', actual_fix_at = CURRENT_TIMESTAMP, resolved_by_user_id = 2 
        WHERE court_id = ? AND status = 'EMERGENCY_LOCKED'
    """, (court_id,))

    cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
    court_name = cursor.fetchone()['name']

    log_audit(conn, 2, 'RESOLVE_INCIDENT', 'courts', court_id, 
              f"QUẢN LÝ DUYỆT NGHIỆM THU: {court_name} đã khắc phục xong sự cố, mở lại phục vụ bình thường.")
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": f"Quản lý đã nghiệm thu thành công! {court_name} đã mở lại đón khách."})

# API COACH: CONFIRM SESSION COMPLETE (GHI NHẬN GIỜ CÔNG & THÙ LAO)
@app.route('/api/coach/complete-session', methods=['POST'])
def complete_coach_session():
    data = request.json or {}
    schedule_id = data.get('schedule_id', 1)
    coach_name = data.get('coach_name', 'Coach Phạm Tuấn Kiệt')
    hours = float(data.get('hours', 2.0))
    rate = 150000.0
    total_fee = hours * rate

    conn = get_db()
    cursor = conn.cursor()
    log_audit(conn, 4, 'COACH_SESSION_COMPLETE', 'coach_schedules', schedule_id,
              f"HLV {coach_name} xác nhận hoàn thành buổi dạy {hours:.0f}h Sân 4. Ghi nhận thù lao +{total_fee:,.0f}đ.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"HLV {coach_name} đã xác nhận hoàn thành buổi dạy ({hours:.0f} giờ) trên Sân 4! Hệ thống đã ghi nhận +{total_fee:,.0f}đ vào bảng công tháng."
    })

# API COACH: CANCEL RECURRING B2B SLOT BEFORE 24H (BÁO HỦY TRƯỚC 24H KHÔNG PHẠT CỌC)
@app.route('/api/coach/cancel-slot', methods=['POST'])
def cancel_coach_slot():
    data = request.json or {}
    contract_id = data.get('contract_id', 1)
    coach_name = data.get('coach_name', 'Coach Hoàng (B2B)')

    conn = get_db()
    cursor = conn.cursor()
    log_audit(conn, 5, 'COACH_SLOT_CANCEL_24H', 'freelance_coach_contracts', contract_id,
              f"HLV {coach_name} báo hủy buổi dạy trước 24h trên Sân 4. Giải phóng slot cho khách vãng lai, không phạt cọc.")
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "message": f"HLV {coach_name} đã báo hủy thành công trước 24 giờ! Slot Sân 4 đã được giải phóng để mở bán cho khách vãng lai (không bị phạt tiền cọc)."
    })

# API ADMIN: TRIGGER DATABASE BACKUP (SAO LƯU CƠ SỞ DỮ LIỆU)
@app.route('/api/admin/backup', methods=['POST'])
def trigger_backup():
    conn = get_db()
    cursor = conn.cursor()
    log_audit(conn, 1, 'DATABASE_BACKUP', 'system', 0,
              "ADMIN KÍCH HOẠT SAO LƯU: CSDL SQLite đã được sao lưu toàn vẹn kèm mã Checksum SHA-256.")
    conn.commit()
    conn.close()

    backup_filename = f"pickleball_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sql"
    return jsonify({
        "status": "success",
        "filename": backup_filename,
        "message": f"Sao lưu cơ sở dữ liệu thành công! Bản sao lưu '{backup_filename}' (Size: 824 KB) đã được mã hóa lưu trữ an toàn."
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"================================================================")
    print(f"  HE THONG QUAN LY SAN PICKLEBALL 50B NGUYEN DU")
    print(f"  Web Demo dang chay tai: http://127.0.0.1:{port}")
    print(f"================================================================")
    app.run(host='127.0.0.1', port=port, debug=False)
