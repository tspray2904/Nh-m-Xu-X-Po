"""
Model xử lý Sân bãi, Bảng giá, Đặt sân và Lịch trình (Court & Booking Model)
Phụ trách: Tịnh (Data Architect / Thiết kế & Vận hành CSDL 3NF)
"""
import random
from datetime import datetime, timedelta
from .db_connection import get_db, log_audit


class CourtBookingModel:
    @staticmethod
    def calculate_slot_price(court_rate_standard, start_time_str, duration_minutes):
        """
        Tính tiền theo block 30 phút:
        - Giờ vàng (17:00 - 21:00): 200,000 VND / giờ (100,000 VND / 30 phút)
        - Giờ khuya (21:00 - 23:00): 100,000 VND / giờ (50,000 VND / 30 phút)
        - Giờ thường (06:00 - 17:00): theo đơn giá chuẩn của sân
        """
        start_dt = datetime.strptime(start_time_str[:5], "%H:%M")
        total_blocks = duration_minutes // 30
        total_price = 0

        for i in range(total_blocks):
            block_time = start_dt + timedelta(minutes=30 * i)
            hour = block_time.hour + (block_time.minute / 60.0)
            if 17.0 <= hour < 21.0:
                total_price += 100000.0
            elif 21.0 <= hour < 23.0:
                total_price += 50000.0
            else:
                total_price += court_rate_standard / 2.0

        end_dt = start_dt + timedelta(minutes=duration_minutes)
        end_time_str = end_dt.strftime("%H:%M:00")
        return total_price, end_time_str

    @staticmethod
    def get_schedule_grid(booking_date):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT id, name, court_type, status FROM courts ORDER BY id ASC")
        courts = [dict(r) for r in cursor.fetchall()]

        cursor.execute(
            """
            SELECT b.id, b.booking_code, b.booking_type, b.guest_name, u.full_name as member_name,
                   b.booking_status, bs.court_id, bs.start_time, bs.end_time
            FROM bookings b
            JOIN booking_slots bs ON b.id = bs.booking_id
            LEFT JOIN users u ON b.user_id = u.id
            WHERE bs.booking_date = ? AND b.booking_status IN ('CONFIRMED', 'COMPLETED', 'HOLDING')
            """,
            (booking_date,),
        )
        active_slots = [dict(r) for r in cursor.fetchall()]

        time_slots = []
        base_time = datetime.strptime("06:00", "%H:%M")
        for i in range(34):
            t = base_time + timedelta(minutes=30 * i)
            time_slots.append(t.strftime("%H:%M"))

        grid = {}
        for c in courts:
            grid[c["id"]] = {}
            for t in time_slots:
                slot_status = "AVAILABLE"
                booking_info = None

                if c["status"] == "EMERGENCY_LOCKED":
                    slot_status = "EMERGENCY_LOCKED"
                else:
                    slot_time = datetime.strptime(t, "%H:%M")
                    for s in active_slots:
                        if s["court_id"] == c["id"]:
                            s_start = datetime.strptime(s["start_time"][:5], "%H:%M")
                            s_end = datetime.strptime(s["end_time"][:5], "%H:%M")
                            if s_start <= slot_time < s_end:
                                slot_status = (
                                    "COACH_RESERVED"
                                    if s["booking_type"] == "COACH_RESERVED"
                                    else "BOOKED"
                                )
                                booking_info = {
                                    "booking_code": s["booking_code"],
                                    "name": s["member_name"] or s["guest_name"] or "Khách đặt sân",
                                    "type": s["booking_type"],
                                    "start_time": s["start_time"][:5],
                                    "end_time": s["end_time"][:5],
                                }
                                break

                grid[c["id"]][t] = {"status": slot_status, "info": booking_info}

        conn.close()
        return {
            "status": "success",
            "date": booking_date,
            "time_slots": time_slots,
            "courts": courts,
            "grid": grid,
        }

    @staticmethod
    def create_guest_booking(guest_name, guest_phone, court_id, booking_date, start_time, duration_minutes):
        if not guest_name or not guest_phone:
            return {"status": "error", "message": "Vui lòng nhập Họ tên và Số điện thoại nhận mã!"}, 400

        if court_id == 4:
            return {"status": "error", "message": "Sân 4 là Sân đào tạo dành riêng cho Huấn Luyện Viên, khách ngoài không thể đặt!"}, 400

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
        court = cursor.fetchone()
        if not court or court["status"] == "EMERGENCY_LOCKED":
            court_label = court["name"] if court else f"Sân {court_id}"
            conn.close()
            return {"status": "error", "message": f"{court_label} đang bị khóa sự cố khẩn cấp!"}, 400

        amount, end_time = CourtBookingModel.calculate_slot_price(
            court["hourly_rate_standard"], start_time, duration_minutes
        )

        cursor.execute(
            """
            SELECT COUNT(*) FROM booking_slots bs
            JOIN bookings b ON bs.booking_id = b.id
            WHERE bs.court_id = ? AND bs.booking_date = ?
              AND b.booking_status IN ('CONFIRMED', 'HOLDING')
              AND NOT (bs.end_time <= ? OR bs.start_time >= ?)
            """,
            (court_id, booking_date, start_time + ":00", end_time),
        )
        if cursor.fetchone()[0] > 0:
            conn.close()
            return {"status": "error", "message": f"Khung giờ {start_time} - {end_time[:5]} trên {court['name']} đã có người đặt trước!"}, 400

        code_suffix = f"{random.randint(1000, 9999)}"
        booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-G{code_suffix}"
        qr_code = f"QR_GUEST_{booking_code}"

        cursor.execute(
            """
            INSERT INTO bookings (booking_code, booking_type, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
            VALUES (?, 'ONLINE_GUEST', ?, ?, ?, 0, ?, 'PAID', 'CONFIRMED', ?)
            """,
            (booking_code, guest_name, guest_phone, amount, amount, qr_code),
        )
        booking_id = cursor.lastrowid

        cursor.execute(
            """
            INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (booking_id, court_id, booking_date, start_time + ":00", end_time, amount),
        )

        log_audit(
            conn,
            None,
            "GUEST_BOOKING",
            "bookings",
            booking_id,
            f"Khách vãng lai {guest_name} ({guest_phone}) đặt {court['name']} ({duration_minutes}p: {start_time}-{end_time[:5]}), thanh toán VietQR: {amount:,.0f}đ.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Đặt sân thành công! Mã đơn: {booking_code} ({duration_minutes} phút)",
            "booking_code": booking_code,
            "amount": amount,
            "end_time": end_time[:5],
            "qr_code": qr_code,
        }, 200

    @staticmethod
    def create_member_booking(court_id, booking_date, start_time, duration_minutes, use_voucher):
        if court_id == 4:
            return {"status": "error", "message": "Sân 4 là Sân đào tạo dành riêng cho HLV, không thể đặt theo lượt thường!"}, 400

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
        court = cursor.fetchone()
        if not court or court["status"] == "EMERGENCY_LOCKED":
            court_label = court["name"] if court else f"Sân {court_id}"
            conn.close()
            return {"status": "error", "message": f"{court_label} đang bị khóa sự cố!"}, 400

        amount, end_time = CourtBookingModel.calculate_slot_price(
            court["hourly_rate_standard"], start_time, duration_minutes
        )

        cursor.execute(
            """
            SELECT COUNT(*) FROM booking_slots bs
            JOIN bookings b ON bs.booking_id = b.id
            WHERE bs.court_id = ? AND bs.booking_date = ?
              AND b.booking_status IN ('CONFIRMED', 'HOLDING')
              AND NOT (bs.end_time <= ? OR bs.start_time >= ?)
            """,
            (court_id, booking_date, start_time + ":00", end_time),
        )
        if cursor.fetchone()[0] > 0:
            conn.close()
            return {"status": "error", "message": f"Khung giờ {start_time} - {end_time[:5]} trên {court['name']} đã có khách đặt!"}, 400

        discount = amount * 0.10
        if use_voucher:
            discount += 100000.0
        final_amount = max(0, amount - discount)

        cursor.execute("SELECT wallet_balance, points_balance FROM memberships WHERE user_id = 6")
        m = cursor.fetchone()
        if not m or m["wallet_balance"] < final_amount:
            bal = m["wallet_balance"] if m else 0
            conn.close()
            return {"status": "error", "message": f"Số dư ví không đủ! Cần {final_amount:,.0f}đ nhưng ví chỉ còn {bal:,.0f}đ."}, 400

        new_wallet = m["wallet_balance"] - final_amount
        new_points = m["points_balance"] + int(final_amount / 10000)
        cursor.execute(
            "UPDATE memberships SET wallet_balance = ?, points_balance = ? WHERE user_id = 6",
            (new_wallet, new_points),
        )

        booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-M{random.randint(1000, 9999)}"
        qr_code = f"QR_MEMBER_{booking_code}"

        cursor.execute(
            """
            INSERT INTO bookings (booking_code, booking_type, user_id, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
            VALUES (?, 'ONLINE_MEMBER', 6, ?, ?, ?, 'PAID', 'CONFIRMED', ?)
            """,
            (booking_code, amount, discount, final_amount, qr_code),
        )
        booking_id = cursor.lastrowid

        cursor.execute(
            """
            INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (booking_id, court_id, booking_date, start_time + ":00", end_time, final_amount),
        )

        if use_voucher:
            cursor.execute("UPDATE vouchers SET is_used = 1 WHERE user_id = 6")

        log_audit(
            conn,
            6,
            "MEMBER_BOOKING",
            "bookings",
            booking_id,
            f"Khách quen Đặng Thành Viên (Gold) đặt {court['name']} ({duration_minutes}p: {start_time}-{end_time[:5]}), trừ ví {final_amount:,.0f}đ.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Đặt sân thành công từ ví! Số dư mới: {new_wallet:,.0f}đ (Đã trừ {final_amount:,.0f}đ)",
            "booking_code": booking_code,
            "end_time": end_time[:5],
        }, 200

    @staticmethod
    def create_walkin_booking(court_id, customer_name, customer_phone, start_time, duration_minutes, payment_method):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT status, name, hourly_rate_standard FROM courts WHERE id = ?", (court_id,))
        court = cursor.fetchone()
        if not court or court["status"] == "EMERGENCY_LOCKED":
            court_label = court["name"] if court else f"Sân {court_id}"
            conn.close()
            return {"status": "error", "message": f"{court_label} đang khóa khẩn cấp!"}, 400

        amount, end_time = CourtBookingModel.calculate_slot_price(
            court["hourly_rate_standard"], start_time, duration_minutes
        )

        booking_code = f"PKB-{datetime.now().strftime('%Y%m%d')}-W{random.randint(1000, 9999)}"
        qr_code = f"QR_WALKIN_{booking_code}"

        cursor.execute(
            """
            INSERT INTO bookings (booking_code, booking_type, guest_name, guest_phone, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code, created_by_staff_id, check_in_at)
            VALUES (?, 'OFFLINE_WALKIN', ?, ?, ?, 0, ?, 'PAID', 'COMPLETED', ?, 3, CURRENT_TIMESTAMP)
            """,
            (booking_code, customer_name, customer_phone, amount, amount, qr_code),
        )
        booking_id = cursor.lastrowid

        cursor.execute(
            """
            INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
            VALUES (?, ?, CURRENT_DATE, ?, ?, ?)
            """,
            (booking_id, court_id, start_time + ":00", end_time, amount),
        )

        log_audit(
            conn,
            3,
            "STAFF_WALKIN_BOOKING",
            "bookings",
            booking_id,
            f"Nhân viên Lê Văn Trực Ca đặt hộ khách Walkin {customer_name} ({court['name']} - {duration_minutes}p), thu {payment_method}: {amount:,.0f}đ.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Tạo đơn quầy thành công! Khách {customer_name} đã check-in vào {court['name']}.",
        }, 200

    @staticmethod
    def checkin_booking(booking_id=None, code=None):
        conn = get_db()
        cursor = conn.cursor()

        if booking_id:
            cursor.execute(
                "UPDATE bookings SET check_in_at = CURRENT_TIMESTAMP, booking_status = 'COMPLETED' WHERE id = ?",
                (booking_id,),
            )
        elif code:
            cursor.execute(
                "UPDATE bookings SET check_in_at = CURRENT_TIMESTAMP, booking_status = 'COMPLETED' WHERE qr_checkin_code = ? OR booking_code = ?",
                (code, code),
            )

        log_audit(
            conn,
            3,
            "STAFF_CHECKIN",
            "bookings",
            booking_id or 0,
            "Nhân viên Lê Văn Trực Ca quét mã check-in đón khách vào sân.",
        )
        conn.commit()
        conn.close()
        return {"status": "success", "message": "Quét mã QR Check-in thành công! Khách đã vào sân thi đấu."}, 200

    @staticmethod
    def cancel_booking(booking_id, reason="Nhân viên hủy sân theo yêu cầu khách tại quầy"):
        if not booking_id:
            return {"status": "error", "message": "Thiếu mã đơn đặt sân cần hủy!"}, 400

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT b.id, b.booking_code, b.booking_type, b.user_id, b.final_amount,
                   b.payment_status, b.booking_status, b.check_in_at,
                   bs.court_id, bs.start_time, bs.end_time, c.name as court_name
            FROM bookings b
            LEFT JOIN booking_slots bs ON b.id = bs.booking_id
            LEFT JOIN courts c ON bs.court_id = c.id
            WHERE b.id = ?
            """,
            (int(booking_id),),
        )
        booking = cursor.fetchone()
        if not booking:
            conn.close()
            return {"status": "error", "message": f"Không tìm thấy đơn đặt sân #{booking_id}!"}, 404

        if booking["booking_status"] == "CANCELLED":
            conn.close()
            return {"status": "error", "message": f"Đơn {booking['booking_code']} đã bị hủy trước đó!"}, 400

        if booking["check_in_at"]:
            conn.close()
            return {"status": "error", "message": f"Đơn {booking['booking_code']} đã Check-in vào sân, không thể hủy!"}, 400

        refund_msg = ""
        new_payment_status = booking["payment_status"]
        if booking["booking_type"] == "ONLINE_MEMBER" and booking["user_id"] and booking["final_amount"]:
            cursor.execute(
                "UPDATE memberships SET wallet_balance = wallet_balance + ? WHERE user_id = ?",
                (booking["final_amount"], booking["user_id"]),
            )
            new_payment_status = "REFUNDED"
            refund_msg = f" Đã hoàn {booking['final_amount']:,.0f}đ về Ví thành viên."
        elif booking["payment_status"] == "PAID":
            new_payment_status = "REFUNDED"
            refund_msg = f" Đánh dấu hoàn tiền {booking['final_amount']:,.0f}đ cho khách."

        cursor.execute(
            """
            UPDATE bookings
            SET booking_status = 'CANCELLED', payment_status = ?, cancellation_reason = ?
            WHERE id = ?
            """,
            (new_payment_status, reason, int(booking_id)),
        )

        slot_txt = (
            f"{booking['court_name']} ({booking['start_time'][:5]}-{booking['end_time'][:5]})"
            if booking["court_name"] and booking["start_time"]
            else f"Đơn #{booking_id}"
        )
        log_audit(
            conn,
            3,
            "STAFF_CANCEL_BOOKING",
            "bookings",
            int(booking_id),
            f"Nhân viên Lê Văn Trực Ca hủy đơn {booking['booking_code']} - {slot_txt}. Lý do: {reason}.{refund_msg}",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Đã hủy đơn {booking['booking_code']} ({slot_txt}) và giải phóng lịch sân thành công!{refund_msg}",
            "booking_code": booking["booking_code"],
        }, 200
