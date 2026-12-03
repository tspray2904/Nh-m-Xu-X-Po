"""
Tầng Controller - MVC Architecture
Phân chia theo Mô đun và Thành viên phụ trách (Nhóm Xu Xì Po: Thịnh, Tịnh, Gia, Tín, Hưng)
"""
from .mod_booking_Thinh.booking_controller import booking_bp
from .mod_pos_incident_Tin.pos_incident_controller import pos_incident_bp
from .mod_coach_admin_Hung.coach_admin_controller import coach_admin_bp

ALL_CONTROLLERS = [
    booking_bp,
    pos_incident_bp,
    coach_admin_bp,
]
