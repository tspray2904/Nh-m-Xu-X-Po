"""
Controller Mô đun Huấn Luyện Viên Sân 4 & Quản Lý Cơ Sở
Thành viên phụ trách: Phan Thị Thanh Huyền (Nhóm trưởng / PM & Lead Architect)
"""
from flask import Blueprint, request, jsonify
from models.coach_audit_model import CoachAuditModel

coach_manager_bp = Blueprint("coach_manager_controller", __name__)


@coach_manager_bp.route("/api/coach/complete-session", methods=["POST"])
def complete_coach_session():
    data = request.json or {}
    resp = CoachAuditModel.complete_coach_session(
        schedule_id=data.get("schedule_id", 1),
        coach_name=data.get("coach_name", "Coach Phạm Tuấn Kiệt"),
        hours=float(data.get("hours", 2.0)),
    )
    return jsonify(resp)


@coach_manager_bp.route("/api/coach/cancel-slot", methods=["POST"])
def cancel_coach_slot():
    data = request.json or {}
    resp = CoachAuditModel.cancel_coach_slot(
        contract_id=data.get("contract_id", 1),
        coach_name=data.get("coach_name", "Coach Hoàng (B2B)"),
    )
    return jsonify(resp)
