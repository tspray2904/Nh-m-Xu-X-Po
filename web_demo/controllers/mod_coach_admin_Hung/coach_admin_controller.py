"""
Controller Mô đun Huấn Luyện Viên Sân 4, Quản Trị Admin & Cloud DevOps
Thành viên phụ trách: Hưng (QA-QC Lead, Quản trị Hệ thống & Triển khai Cloud)
"""
from flask import Blueprint, request, jsonify
from models.coach_audit_model import CoachAuditModel

coach_admin_bp = Blueprint("coach_admin_controller", __name__)


@coach_admin_bp.route("/api/coach/complete-session", methods=["POST"])
def complete_coach_session():
    data = request.json or {}
    resp = CoachAuditModel.complete_coach_session(
        schedule_id=data.get("schedule_id", 1),
        coach_name=data.get("coach_name", "Coach Phạm Tuấn Kiệt"),
        hours=float(data.get("hours", 2.0)),
    )
    return jsonify(resp)


@coach_admin_bp.route("/api/coach/cancel-slot", methods=["POST"])
def cancel_coach_slot():
    data = request.json or {}
    resp = CoachAuditModel.cancel_coach_slot(
        contract_id=data.get("contract_id", 1),
        coach_name=data.get("coach_name", "Coach Hoàng (B2B)"),
    )
    return jsonify(resp)


@coach_admin_bp.route("/api/admin/backup", methods=["POST"])
def trigger_backup():
    resp = CoachAuditModel.trigger_database_backup()
    return jsonify(resp)


@coach_admin_bp.route("/health", methods=["GET"])
def health_check():
    """Endpoint kiểm tra tình trạng sống của Web Service trên Cloud Server (Render/Railway/Koyeb)."""
    return jsonify({"status": "healthy", "service": "pickleball-50b-nguyen-du-mvc"}), 200
