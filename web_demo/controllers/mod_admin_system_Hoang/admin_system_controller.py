"""
Controller Mô đun Quản Trị Hệ Thống, Kiểm Toán Audit Logs & Cloud Healthcheck
Thành viên phụ trách: Nguyễn Đức Hoàng (QA-QC Lead / DevOps Specialist)
"""
from flask import Blueprint, jsonify
from models.coach_audit_model import CoachAuditModel

admin_system_bp = Blueprint("admin_system_controller", __name__)


@admin_system_bp.route("/api/admin/backup", methods=["POST"])
def trigger_backup():
    resp = CoachAuditModel.trigger_database_backup()
    return jsonify(resp)


@admin_system_bp.route("/health", methods=["GET"])
def health_check():
    """Endpoint kiểm tra tình trạng sống của Web Service trên Cloud Server (Render/Railway/Koyeb)."""
    return jsonify({"status": "healthy", "service": "pickleball-50b-nguyen-du-mvc"}), 200
