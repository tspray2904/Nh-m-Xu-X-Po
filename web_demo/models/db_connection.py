"""
Quản lý kết nối Cơ sở dữ liệu (SQLite / Cloud DB Ready)
Phụ trách: Tịnh (Data Architect / Thiết kế & Vận hành CSDL 3NF)
"""
import os
import shutil
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB_PATH = os.path.join(BASE_DIR, "pickleball_demo.db")
DB_PATH = os.environ.get("SQLITE_DB_PATH", DEFAULT_DB_PATH)


def get_db():
    """Tạo kết nối tới CSDL SQLite với row_factory dạng dict."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db_if_needed():
    """Đảm bảo tệp CSDL tồn tại và sẵn sàng khi chạy trên Cloud Server."""
    if os.path.exists(DB_PATH):
        return

    os.makedirs(os.path.dirname(os.path.abspath(DB_PATH)), exist_ok=True)
    if DB_PATH != DEFAULT_DB_PATH and os.path.exists(DEFAULT_DB_PATH):
        shutil.copy2(DEFAULT_DB_PATH, DB_PATH)
        return

    root_dir = os.path.dirname(BASE_DIR)
    schema_path = os.path.join(root_dir, "database", "schema.sql")
    seed_path = os.path.join(root_dir, "database", "seed.sql")
    conn = sqlite3.connect(DB_PATH)
    if os.path.exists(schema_path):
        with open(schema_path, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
    if os.path.exists(seed_path):
        with open(seed_path, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
    conn.commit()
    conn.close()


def log_audit(conn, user_id, action, target_table, record_id, details):
    """Ghi nhận nhật ký kiểm toán hành vi vào bảng audit_logs."""
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO audit_logs (user_id, action, target_table, record_id, details)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user_id, action, target_table, record_id, details),
    )
    conn.commit()
