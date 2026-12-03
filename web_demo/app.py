"""
HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU
Kiến trúc: MVC (Model - View - Controller) với Flask Blueprints
Tổ chức theo mô đun thành viên Nhóm Xu Xì Po
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from flask import Flask
from models.db_connection import init_db_if_needed
from views.page_view import page_bp
from controllers import ALL_CONTROLLERS


def create_app():
    """Application Factory khởi tạo Flask App theo chuẩn MVC."""
    init_db_if_needed()

    flask_app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, "views", "templates"),
    )

    # Đăng ký Tầng View
    flask_app.register_blueprint(page_bp)

    # Đăng ký Tầng Controller theo từng mô đun thành viên
    for bp in ALL_CONTROLLERS:
        flask_app.register_blueprint(bp)

    return flask_app


app = create_app()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "0.0.0.0")
    print("================================================================")
    print("  HE THONG QUAN LY SAN PICKLEBALL 50B NGUYEN DU (MVC)")
    print(f"  Web Demo dang chay tai: http://127.0.0.1:{port} (bind {host})")
    print("================================================================")
    app.run(host=host, port=port, debug=False)
