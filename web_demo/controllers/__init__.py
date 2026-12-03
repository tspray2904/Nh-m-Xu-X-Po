"""
Tầng Controller - MVC Architecture
Phân chia theo Mô đun và Thành viên phụ trách (Nhóm Xu Xì Po)
"""
from .mod_booking_Phuc.booking_controller import booking_bp
from .mod_pos_incident_Truc.pos_incident_controller import pos_incident_bp
from .mod_coach_manager_Huyen.coach_manager_controller import coach_manager_bp
from .mod_admin_system_Hoang.admin_system_controller import admin_system_bp

ALL_CONTROLLERS = [
    booking_bp,
    pos_incident_bp,
    coach_manager_bp,
    admin_system_bp,
]
