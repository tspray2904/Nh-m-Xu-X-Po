import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'pickleball_demo.db')
conn = sqlite3.connect(db_path)
c = conn.cursor()

# 1. Update Court 4
c.execute("""
    UPDATE courts 
    SET name = 'Sân 4 - Dành Riêng Huấn Luyện Viên', court_type = 'COACH_DEDICATED' 
    WHERE id = 4;
""")

# 2. Add sample coach reservations on Court 4 if not present
# Check if Court 4 has bookings
c.execute("SELECT COUNT(*) FROM booking_slots WHERE court_id = 4;")
cnt = c.fetchone()[0]
if cnt == 0:
    # Add booking for In-house Coach Pham (18:00 - 19:30)
    c.execute("""
        INSERT INTO bookings (booking_code, booking_type, user_id, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
        VALUES ('COACH-INHOUSE-K12', 'COACH_RESERVED', 4, 300000, 0, 300000, 'PAID', 'CONFIRMED', 'QR_COACH_K12');
    """)
    b_id = c.lastrowid
    c.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, 4, CURRENT_DATE, '18:00:00', '19:30:00', 300000);
    """, (b_id,))

    # Add booking for Freelance Coach Hoang B2B (19:30 - 21:00)
    c.execute("""
        INSERT INTO bookings (booking_code, booking_type, user_id, total_amount, discount_amount, final_amount, payment_status, booking_status, qr_checkin_code)
        VALUES ('COACH-B2B-HOANG', 'COACH_RESERVED', 5, 300000, 0, 300000, 'PAID', 'CONFIRMED', 'QR_COACH_HOANG');
    """)
    b_id2 = c.lastrowid
    c.execute("""
        INSERT INTO booking_slots (booking_id, court_id, booking_date, start_time, end_time, slot_price)
        VALUES (?, 4, CURRENT_DATE, '19:30:00', '21:00:00', 300000);
    """, (b_id2,))

conn.commit()
print("Updated database successfully!")
conn.close()
