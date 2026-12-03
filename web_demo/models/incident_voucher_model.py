"""
Model xử lý Sự cố Sân Khẩn cấp & Tự động Cấp Voucher Đền bù
Phụ trách: Tịnh (Data Architect / Thiết kế & Vận hành CSDL 3NF)
"""
import random
from datetime import datetime, timedelta
from .db_connection import get_db, log_audit


class IncidentVoucherModel:
    @staticmethod
    def emergency_lock_court(court_id, incident_type, severity, description, proof_image):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("UPDATE courts SET status = 'EMERGENCY_LOCKED' WHERE id = ?", (court_id,))

        cursor.execute(
            """
            INSERT INTO facility_incidents (court_id, reported_by_staff_id, incident_type, severity, description, proof_image_url, status)
            VALUES (?, 3, ?, ?, ?, ?, 'EMERGENCY_LOCKED')
            """,
            (court_id, incident_type, severity, description, proof_image),
        )

        valid_to = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            """
            INSERT INTO vouchers (code, user_id, discount_percent, discount_amount_max, valid_to, is_used)
            VALUES (?, 6, 50, 200000, ?, 0)
            """,
            (f"COMPENSATION-SAN{court_id}-{random.randint(100, 999)}", valid_to),
        )

        cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
        row = cursor.fetchone()
        court_name = row["name"] if row else f"Sân {court_id}"

        log_audit(
            conn,
            3,
            "EMERGENCY_LOCK",
            "courts",
            court_id,
            f"NHÂN VIÊN KHÓA KHẨN CẤP: {court_name} do {incident_type}. Tự động cấp voucher đền bù 50% cho khách.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Đã khóa khẩn cấp {court_name} thành công! Đã đẩy cảnh báo cho Quản lý và tặng Voucher đền bù 50%.",
        }, 200

    @staticmethod
    def resolve_court_incident(court_id):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("UPDATE courts SET status = 'ACTIVE' WHERE id = ?", (court_id,))
        cursor.execute(
            """
            UPDATE facility_incidents
            SET status = 'RESOLVED', actual_fix_at = CURRENT_TIMESTAMP, resolved_by_user_id = 2
            WHERE court_id = ? AND status = 'EMERGENCY_LOCKED'
            """,
            (court_id,),
        )

        cursor.execute("SELECT name FROM courts WHERE id = ?", (court_id,))
        row = cursor.fetchone()
        court_name = row["name"] if row else f"Sân {court_id}"

        log_audit(
            conn,
            2,
            "RESOLVE_INCIDENT",
            "courts",
            court_id,
            f"QUẢN LÝ DUYỆT NGHIỆM THU: {court_name} đã khắc phục xong sự cố, mở lại phục vụ bình thường.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Quản lý đã nghiệm thu thành công! {court_name} đã mở lại đón khách.",
        }, 200
