"""
View xử lý hiển thị giao diện HTML 4 Cổng (Khách hàng, Quầy/HLV, Quản lý, Admin)
Phụ trách: Huỳnh Anh Tài (Frontend Lead / UI-UX Designer)
"""
import os
from flask import Blueprint, Response

VIEW_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(VIEW_DIR, "templates", "index.html")

page_bp = Blueprint("page_view", __name__)


@page_bp.route("/")
def render_portal():
    if os.path.exists(TEMPLATE_PATH):
        with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
            content = f.read()
        return Response(content, mimetype="text/html")
    return "Error: views/templates/index.html not found", 404
