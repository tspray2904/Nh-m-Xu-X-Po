"""
Controller Mô đun Bán Hàng POS Quầy & Xử Lý Sự Cố Sân Khẩn Cấp
Thành viên phụ trách: Huỳnh Cát Thanh Trúc (Senior Business Analyst - BA)
"""
from flask import Blueprint, request, jsonify
from models.pos_inventory_model import PosInventoryModel
from models.incident_voucher_model import IncidentVoucherModel

pos_incident_bp = Blueprint("pos_incident_controller", __name__)


@pos_incident_bp.route("/api/pos/order", methods=["POST"])
def pos_order():
    data = request.json or {}
    resp, code = PosInventoryModel.create_pos_order(
        items=data.get("items", []),
        payment_method=data.get("payment_method", "CASH"),
        customer_note=data.get("customer_note", "Đơn quầy"),
    )
    return jsonify(resp), code


@pos_incident_bp.route("/api/incidents/emergency-lock", methods=["POST"])
def emergency_lock():
    data = request.json or {}
    resp, code = IncidentVoucherModel.emergency_lock_court(
        court_id=int(data.get("court_id", 3)),
        incident_type=data.get("incident_type", "BROKEN_NET"),
        severity=data.get("severity", "HIGH"),
        description=data.get("description", "Sự cố hư hỏng đột xuất tại sân 50B Nguyễn Du"),
        proof_image=data.get("proof_image", "/uploads/incidents/san3_luoi_rach.jpg"),
    )
    return jsonify(resp), code


@pos_incident_bp.route("/api/incidents/resolve", methods=["POST"])
def resolve_incident():
    data = request.json or {}
    resp, code = IncidentVoucherModel.resolve_court_incident(
        court_id=int(data.get("court_id", 3))
    )
    return jsonify(resp), code
