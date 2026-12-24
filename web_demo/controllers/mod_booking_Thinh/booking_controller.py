"""
Controller Mô đun Đặt Sân, Timeline Trạng Thái & Check-in
Thành viên phụ trách: Thịnh (Nhóm trưởng / Backend & Kiến trúc hệ thống)
"""
from datetime import datetime
from flask import Blueprint, request, jsonify
from models.court_booking_model import CourtBookingModel
from models.coach_audit_model import CoachAuditModel

booking_bp = Blueprint("booking_controller", __name__)


@booking_bp.route("/api/state", methods=["GET"])
def get_state():
    data = CoachAuditModel.get_full_system_state()
    return jsonify(data)


@booking_bp.route("/api/schedule", methods=["GET"])
def get_schedule():
    booking_date = request.args.get("date", datetime.now().strftime("%Y-%m-%d"))
    data = CourtBookingModel.get_schedule_grid(booking_date)
    return jsonify(data)


@booking_bp.route("/api/bookings/guest", methods=["POST"])
def book_guest():
    data = request.json or {}
    resp, code = CourtBookingModel.create_guest_booking(
        guest_name=data.get("guest_name"),
        guest_phone=data.get("guest_phone"),
        court_id=int(data.get("court_id", 1)),
        booking_date=data.get("booking_date", datetime.now().strftime("%Y-%m-%d")),
        start_time=data.get("start_time", "18:00"),
        duration_minutes=int(data.get("duration_minutes", 60)),
    )
    return jsonify(resp), code


@booking_bp.route("/api/bookings/member", methods=["POST"])
def book_member():
    data = request.json or {}
    resp, code = CourtBookingModel.create_member_booking(
        court_id=int(data.get("court_id", 2)),
        booking_date=data.get("booking_date", datetime.now().strftime("%Y-%m-%d")),
        start_time=data.get("start_time", "18:00"),
        duration_minutes=int(data.get("duration_minutes", 60)),
        use_voucher=data.get("use_voucher", False),
    )
    return jsonify(resp), code


@booking_bp.route("/api/bookings/walkin", methods=["POST"])
def book_walkin():
    data = request.json or {}
    resp, code = CourtBookingModel.create_walkin_booking(
        court_id=int(data.get("court_id", 1)),
        customer_name=data.get("customer_name", "Khách Walkin Quầy"),
        customer_phone=data.get("customer_phone", "0988777666"),
        start_time=data.get("start_time", datetime.now().strftime("%H:%M")),
        duration_minutes=int(data.get("duration_minutes", 60)),
        payment_method=data.get("payment_method", "CASH"),
    )
    return jsonify(resp), code


@booking_bp.route("/api/bookings/checkin", methods=["POST"])
def checkin():
    data = request.json or {}
    resp, code = CourtBookingModel.checkin_booking(
        booking_id=data.get("booking_id"),
        code=data.get("code"),
    )
    return jsonify(resp), code


@booking_bp.route("/api/bookings/cancel", methods=["POST"])
def cancel_booking():
    data = request.json or {}
    resp, code = CourtBookingModel.cancel_booking(
        booking_id=data.get("booking_id"),
        reason=data.get("reason", "Nhân viên hủy sân theo yêu cầu khách tại quầy"),
    )
    return jsonify(resp), code
