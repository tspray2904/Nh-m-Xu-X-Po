"""
MODULE MEGA REPORT - SECTION 3: PHÂN TÍCH ĐỐI TƯỢNG (ENTITIES) & PHÂN HỆ (MODULES)
Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du
Chi tiết hóa 38 thực thể dữ liệu nghiệp vụ (ENT-01 đến ENT-38) có 5 cột & Phân hệ
"""

import os
from docx.shared import Inches, Pt, RGBColor
from report_helpers import format_general_table, add_heading_1, add_heading_2, add_heading_3, add_body_p, add_image_with_caption

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"

def build_section_3(doc):
    add_heading_1(doc, "3. PHÂN TÍCH ĐỐI TƯỢNG & NHÓM CHỨC NĂNG (PHÂN HỆ)")
    
    add_heading_2(doc, "3.1. Danh sách Đối tượng (Entities)")
    add_body_p(doc, "Hệ thống bao gồm 38 thực thể dữ liệu nghiệp vụ (Entities) chuẩn hóa, được phân nhóm theo từng phân hệ và vai trò tác nghiệp thực tế. Mỗi thực thể được mô tả đầy đủ 5 thành phần: Mã đối tượng, Tên đối tượng, Mô tả nghiệp vụ, Thuộc tính chính và Quan hệ với đối tượng khác:")

    # 3.1.1 Phân hệ Admin
    add_heading_3(doc, "3.1.1. Đối tượng thuộc Phân hệ Quản trị hệ thống (Admin)")
    ent_admin = [
        ["ENT-01", "CoSo (Cơ sở thể thao)", "Thông tin pháp nhân, địa chỉ, hotline cơ sở sân 50B Nguyễn Du", "MaCoSo, TenCoSo, DiaChi, SoDienThoai, Email, MaSoThue, TrangThai", "1–N SanBong, 1–N TaiKhoanNguoiDung"],
        ["ENT-02", "SanBong (Sân thi đấu)", "Danh mục 4 sân tại 50B Nguyễn Du (kích thước, loại thảm, đèn LED, phân bổ Sân 4 HLV)", "MaSan, TenSan, LoaiSan (STANDARD/COACH_DEDICATED), DonGiaTieuChuan, TrangThai", "N–1 CoSo, 1–N DonDatSan, 1–N SuCoSan, 1–N LichDayHLV"],
        ["ENT-03", "TaiKhoanNguoiDung", "Tài khoản đăng nhập của nhân viên quầy, HLV, Quản lý, Giám đốc, Kế toán và Hội viên", "MaTaiKhoan, TenDangNhap, MatKhauHash, SoDienThoai, Email, MaVaiTro, TrangThai, LanDangNhapCuoi", "N–1 VaiTro, 1–N NhatKyHeThong, 1–1 KhachHang hoặc NhanVien"],
        ["ENT-04", "VaiTro (Role RBAC)", "Danh mục nhóm vai trò chuẩn (ADMIN, DIRECTOR, MANAGER, COACH, STAFF, CASHIER, ACCOUNTANT, MEMBER)", "MaVaiTro, TenVaiTro, MaQuyenHan, MoTa, TrangThai", "1–N TaiKhoanNguoiDung, N–N QuyenHan"],
        ["ENT-05", "QuyenHan (Permission)", "Danh sách quyền hạn chức năng chi tiết trong hệ thống (Xem, Đặt sân, Check-in, Khóa sân, In bill)", "MaQuyen, TenQuyen, MaPhanHe, MaChucNang, LoaiThaoTac", "N–N VaiTro"],
        ["ENT-06", "BanSaoLuu (Backup)", "Bản sao lưu CSDL SQLite/PostgreSQL định kỳ hoặc tức thời kèm mã băm xác thực", "MaBanSaoLuu, TenFile, LoaiSaoLuu, DungLuongMB, MaHashSHA256, NgayTao, NguoiTao, TrangThai", "Không có quan hệ nghiệp vụ trực tiếp"],
        ["ENT-07", "NhatKyHeThong (Audit Log)", "Lưu vết 100% thao tác nhạy cảm: khóa sân khẩn cấp, sửa hóa đơn, đổi giá giờ vàng, đăng nhập thất bại", "MaNhatKy, MaTaiKhoan, LoaiHanhDong, TenBang, DuLieuTruoc, DuLieuSau, DiaChiIP, ThoiGian", "N–1 TaiKhoanNguoiDung"],
        ["ENT-08", "CauHinhBaoMat", "Chính sách mật khẩu, thời gian hết phiên làm việc, ngưỡng khóa tài khoản bất thường", "MaCauHinh, DoDaiMatKhauToiThieu, SessionTimeoutPhut, NguongDangNhapSai, NgayCapNhat", "Áp dụng cho toàn bộ TaiKhoanNguoiDung"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_admin, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.2 Phân hệ Giám đốc
    add_heading_3(doc, "3.1.2. Đối tượng thuộc Phân hệ Chủ sân / Giám đốc")
    ent_gd = [
        ["ENT-09", "KeHoachDoanhThu", "Chỉ tiêu doanh thu tiền sân, F&B, HLV theo kỳ (tháng, quý, năm) của cụm sân 50B Nguyễn Du", "MaKeHoach, MaCoSo, LoaiKy, ThoiGianKy, DoanhThuKeHoach, LoiNhuanKeHoach, TrangThai", "N–1 CoSo"],
        ["ENT-10", "NhatKyBaoCao", "Ghi lại lịch sử tra cứu, xem và xuất tệp báo cáo tài chính (Excel, PDF) của Giám đốc & Kế toán", "MaLog, MaTaiKhoan, LoaiBaoCao, BoLocApDung, DinhDangXuat, ThoiGianXuat", "N–1 TaiKhoanNguoiDung"],
        ["ENT-11", "DeXuatPheDuyet", "Các đề xuất chi ngân sách cần Giám đốc duyệt: thay thảm Silicon PU, thay giàn đèn LED, tăng thù lao HLV", "MaDeXuat, LoaiDeXuat, NguoiDeXuat, NoiDung, DuToanKinhPhi, NgayDeXuat, TrangThaiDuyet, NgayDuyet", "N–1 TaiKhoanNguoiDung"],
        ["ENT-12", "ChiPhiVanHanh", "Các khoản chi tiền điện đèn, nước uống, bảo trì sân bãi, vệ sinh sân và thù lao đào tạo HLV", "MaChiPhi, MaCoSo, LoaiChiPhi, SoTien, NgayChi, NguoiChi, ChungTuDinhKem, TrangThai", "N–1 CoSo, N–1 TaiKhoanNguoiDung"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_gd, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.3 Phân hệ Quản lý cơ sở
    add_heading_3(doc, "3.1.3. Đối tượng thuộc Phân hệ Quản lý cơ sở")
    ent_ql = [
        ["ENT-13", "BangGiaGioVang", "Quy tắc định giá sân động theo từng block 30 phút: giờ thường (150k/h), giờ vàng 17h-21h (250k/h)", "MaBangGia, TenKhungGio, GioBatDau, GioKetThuc, GiaThueMoiGio, GiaThue30Phut, ApDungChoSan", "N–1 SanBong"],
        ["ENT-14", "PhuThuNgayLe", "Tỷ lệ phụ thu giá thuê sân áp dụng tự động cho ngày cuối tuần (Thứ 7, CN) và các ngày lễ Tết", "MaPhuThu, TenNgayLe, NgayBatDau, NgayKetThuc, TyLePhuThuPercent, TrangThai", "Áp dụng kết hợp BangGiaGioVang"],
        ["ENT-15", "KhoHang", "Thông tin kho chứa hàng hóa nước giải khát, bóng Franklin và vợt cho thuê tại quầy tiếp tân", "MaKho, TenKho, MaCoSo, ViTri, MoTa, NguoiQuanLy, TrangThai", "N–1 CoSo, 1–N HangHoaDichVu"],
        ["ENT-16", "PhieuNhapHang", "Ghi nhận thông tin nhập các lô nước uống Lavie, Revive, bóng thi đấu X-40 từ nhà cung cấp", "MaPhieuNhap, MaKho, MaNhaCungCap, NgayNhap, NguoiLap, TongTienNhap, TrangThai", "N–1 KhoHang, N–1 NhaCungCap, 1–N ChiTietNhapHang"],
        ["ENT-17", "ChiTietNhapHang", "Ghi nhận chi tiết từng mặt hàng nhập kho, số lượng, đơn giá vốn và hạn sử dụng", "MaChiTietNhap, MaPhieuNhap, MaHangHoa, SoLuongNhap, DonGiaVon, ThanhTien", "N–1 PhieuNhapHang, N–1 HangHoaDichVu"],
        ["ENT-18", "SuCoSan (Facility Incident)", "Biên bản sự cố kỹ thuật khẩn cấp (rách lưới, ngập nước, chập đèn) kèm ảnh camera hiện trường", "MaSuCo, MaSan, NguoiBaoCao, LoaiSuCo, AnhHienTruongURL, ThoiGianKhoa, TrangThai (LOCKED/RESOLVED)", "N–1 SanBong, N–1 TaiKhoanNguoiDung, 1–1 BienBanNghiemThu"],
        ["ENT-19", "BienBanNghiemThu", "Biên bản nghiệm thu kỹ thuật do Quản lý cơ sở ký duyệt sau khi hoàn thành sửa chữa để mở lại sân", "MaNghiemThu, MaSuCo, NguoiNghiemThu (Manager), NgayNghiemThu, ChiPhiSuaChua, KetQuaKiemTra", "1–1 SuCoSan, N–1 TaiKhoanNguoiDung"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_ql, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.4 Phân hệ Huấn luyện viên
    add_heading_3(doc, "3.1.4. Đối tượng thuộc Phân hệ Huấn luyện viên (Coach Portal)")
    ent_hlv = [
        ["ENT-20", "LopDaoTaoK12", "Thông tin lớp đào tạo bóng Pickleball học sinh K12 do sân 50B Nguyễn Du đứng ra chiêu sinh", "MaLop, TenLop, MaHLV, LichHocCoDinh, HocPhiMoiThang, SoLuongHocVien, TrangThai", "N–1 TaiKhoanNguoiDung (HLV), 1–N LichDayHLV"],
        ["ENT-21", "LichDayHLV", "Lịch phân bổ các ca dạy đứng lớp của HLV cơ hữu tại Sân 4; ghi nhận trạng thái hoàn thành để tính thù lao", "MaLichDay, MaLop, MaHLV, MaSan (Sân 4), NgayDay, GioBatDau, GioKetThuc, TrangThaiHoanThanh", "N–1 LopDaoTaoK12, N–1 SanBong, N–1 TaiKhoanNguoiDung"],
        ["ENT-22", "HopDongB2B", "Hợp đồng thuê định kỳ Sân 4 của các HLV tự do ngoại viện; quy định tiền cọc và hạn báo hủy 24h", "MaHopDong, MaHLV, MaSan, LichThueDinhKy, TienThueMoiThang, TienCoc, HanBaoHuyGio (24h), TrangThai", "N–1 SanBong, N–1 TaiKhoanNguoiDung"],
        ["ENT-23", "BangCongThuLao", "Bảng tổng hợp số giờ đứng lớp thực tế trong tháng của HLV cơ hữu (+300k/ca) và số tiền thuê sân HLV B2B", "MaBangCong, MaHLV, Thang, Nam, TongSoCaDay, TongThuLao, TienPhatHuySan, SoTienThucLinh", "N–1 TaiKhoanNguoiDung"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_hlv, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.5 Phân hệ Lễ tân / Tiếp tân
    add_heading_3(doc, "3.1.5. Đối tượng thuộc Phân hệ Lễ tân / Vận hành quầy")
    ent_lt = [
        ["ENT-24", "CaLamViec (Staff Shift)", "Quản lý ca làm việc của lễ tân/thu ngân tại 50B Nguyễn Du, đối soát số tiền mặt trong két", "MaCa, MaNhanVien, NgayLamViec, LoaiCa, GioMoCa, GioDongCa, TienMatDauCa, TienMatCuoiCa, TrangThai", "N–1 TaiKhoanNguoiDung, 1–N DonDatSan, 1–N HoaDonPOS"],
        ["ENT-25", "DonDatSan (Booking)", "Phiếu đặt chỗ sân thi đấu của khách hàng vãng lai hoặc hội viên; lưu tổng tiền và trạng thái vé", "MaDonDat, MaSan, MaKhachHang, SdtNhanVe, NgayChoi, GioBatDau, GioKetThuc, TongTien, TrangThai", "N–1 SanBong, N–1 KhachHang, 1–N KhungGioDatSan, 1–1 VeDienTuQR"],
        ["ENT-26", "KhungGioDatSan (Booking Slot)", "Lưu chi tiết từng block 30 phút được đặt; có Composite Index (court_id, date, start_time) chống trùng", "MaSlot, MaDonDat, MaSan, NgayChoi, GioBatDau, GioKetThuc, DonGiaSlot, TrangThaiGiuCho", "N–1 DonDatSan, N–1 SanBong"],
        ["ENT-27", "VeDienTuQR", "Vé điện tử chứa chuỗi mã QR 8 ký tự gửi qua Zalo/SMS cho khách check-in mở đèn sân", "MaVeQR, MaDonDat, ChuoiMaHash, LinkXemVe, ThoiGianKichHoat, ThoiGianQuetCheckin, TrangThai", "1–1 DonDatSan"],
        ["ENT-28", "VoucherDenBu", "Mã voucher giảm giá 50.000đ tự động phát hành đền bù cho khách khi sân bị khóa do sự cố khẩn cấp", "MaVoucher, MaKhachHang, SoTienGiam (50.000đ), HanSuDung, MaSuCoLienQuan, TrangThaiSuDung", "N–1 KhachHang, N–1 SuCoSan"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_lt, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.6 Phân hệ Thu ngân / Bán hàng POS
    add_heading_3(doc, "3.1.6. Đối tượng thuộc Phân hệ Thu ngân / Bán hàng POS")
    ent_pos = [
        ["ENT-29", "HangHoaDichVu (Product)", "Danh mục nước giải khát (Lavie, Revive), bóng Franklin X-40, thuê vợt Joola Carbon T700 tại quầy", "MaHangHoa, TenHangHoa, LoaiHang (DRINK/EQUIPMENT/RENTAL), GiaVon, GiaBan, SoLuongTonKho, TrangThai", "N–1 KhoHang, 1–N ChiTietNhapHang, 1–N ChiTietHoaDonPOS"],
        ["ENT-30", "HoaDonPOS (POS Order)", "Hóa đơn bán lẻ hàng hóa dịch vụ phát sinh tại quầy thu ngân trong ca trực", "MaHoaDonPOS, MaCa, MaThuNgan, MaSanLienQuan (nếu có), TongTienHang, PhuongThucThanhToan, TrangThai", "N–1 CaLamViec, N–1 TaiKhoanNguoiDung, 1–N ChiTietHoaDonPOS"],
        ["ENT-31", "ChiTietHoaDonPOS", "Chi tiết danh sách các món nước uống, bóng và số lượng vợt thuê trong một đơn POS", "MaChiTietPOS, MaHoaDonPOS, MaHangHoa, SoLuong, DonGiaBan, ThanhTien", "N–1 HoaDonPOS, N–1 HangHoaDichVu"],
        ["ENT-32", "ChenhLechQuy (Cash Difference)", "Biên bản ghi nhận số tiền mặt thừa hoặc thiếu khi đối chiếu két tiền cuối ca với phần mềm", "MaChenhLech, MaCa, TienMatDuKien, TienMatThucTe, SoTienChenhLech, LyDo, NguoiXacNhan", "1–1 CaLamViec, N–1 TaiKhoanNguoiDung"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_pos, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.7 Phân hệ Khách hàng & Thành viên
    add_heading_3(doc, "3.1.7. Đối tượng thuộc Phân hệ Khách hàng & Thành viên")
    ent_kh = [
        ["ENT-33", "KhachHang (Customer)", "Lưu trữ hồ sơ người chơi thể thao tại sân 50B Nguyễn Du (khách vãng lai xác thực OTP hoặc hội viên)", "MaKhachHang, HoTen, SoDienThoai, Email, LoaiKhach (GUEST/MEMBER), NgayThamGia, TrangThai", "1–1 TaiKhoanNguoiDung, 1–1 TheHoiVien, 1–N DonDatSan"],
        ["ENT-34", "TheHoiVien (Membership Card)", "Thẻ thành viên điện tử quản lý số dư ví trả trước, điểm tích lũy và hạng thẻ (Silver, Gold, Diamond)", "MaThe, MaKhachHang, HangThe, SoDuViNoiBo, DiemTichLuy, TyLeChietKhauPercent, NgayCapNhat", "1–1 KhachHang, 1–N LichSuDiemThuong"],
        ["ENT-35", "LichSuDiemThuong", "Ghi nhận lịch sử cộng điểm sau mỗi trận đấu và cấn trừ điểm đổi voucher giảm giá", "MaGiaoDichDiem, MaKhachHang, MaDonDat, SoDiemBienDong, LoaiGiaoDich (CONG/TRU), ThoiGian", "N–1 TheHoiVien, N–1 DonDatSan"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_kh, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.1.8 Phân hệ Kế toán & Đối tác
    add_heading_3(doc, "3.1.8. Đối tượng thuộc Phân hệ Kế toán & Đối tác")
    ent_kt = [
        ["ENT-36", "NhaCungCap (Supplier)", "Thông tin các đại lý phân phối vợt Joola, bóng Franklin và các công ty nước giải khát đối tác", "MaNhaCungCap, TenNhaCungCap, SoDienThoai, Email, DiaChi, MaSoThue, CongNoHienTai, TrangThai", "1–N PhieuNhapHang, 1–N CongNoDoiTac"],
        ["ENT-37", "CongNoDoiTac", "Theo dõi chi tiết các khoản nợ phải trả nhà cung cấp và nợ tiền sân phải thu của HLV tự do B2B", "MaCongNo, LoaiCongNo (PHAI_THU/PHAI_TRA), DoiTacID, SoTienPhaiTra, DaThanhToan, HanThanhToan, TrangThai", "N–1 NhaCungCap hoặc HLV B2B"],
        ["ENT-38", "GiaoDichNganHang (VietQR Transaction)", "Dữ liệu giao dịch chuyển khoản VietQR từ ngân hàng gửi về qua Webhook để đối soát tự động", "MaGiaoDichNH, MaThamChieuDon, SoTien, NoiDungChuyenKhoan, ThoiGianNhan, TrangThaiKhop", "1–1 DonDatSan khi khớp đơn"]
    ]
    format_general_table(doc, ["Mã đối tượng", "Tên đối tượng (Entity)", "Mô tả nghiệp vụ", "Thuộc tính chính", "Quan hệ với đối tượng khác"], ent_kt, [0.7, 1.4, 2.0, 1.8, 1.3], align_center_cols=[0])

    # 3.2 Phân hệ (Nhóm chức năng)
    add_heading_2(doc, "3.2. Phân hệ (Nhóm chức năng)")
    add_body_p(doc, "Hệ thống được tổ chức thành 8 phân hệ chức năng tương ứng với 5 cổng giao tiếp (Multi-Portal Architecture) và các luồng dịch vụ nền tảng:")

    subsys_headers = ["Mã phân hệ", "Tên phân hệ", "Mục đích nghiệp vụ", "Đối tượng liên quan chính", "Chức năng chính thuộc phân hệ"]
    subsys_data = [
        ["MOD-01", "Phân hệ Khách hàng (Portal A - URL: /)", "Cung cấp trải nghiệm tự phục vụ 24/7 cho người chơi: tra cứu timeline 30p, đặt sân, thanh toán VietQR và vé QR.", "KhachHang, DonDatSan, KhungGioDatSan, VeDienTuQR, TheHoiVien", "Tra cứu timeline 30p, Guest Checkout OTP, Khóa slot 5p, Thanh toán VietQR, Xuất vé QR, Hủy lịch trước 12h, Ví số dư."],
        ["MOD-02", "Phân hệ Vận hành Quầy (Portal B - URL: /staff)", "Hỗ trợ nhân viên trực ca check-in quét QR, mở đèn sân, bán hàng POS giỏ đơn và khóa khẩn cấp 30s khi có sự cố.", "CaLamViec, SanBong, DonDatSan, HangHoaDichVu, HoaDonPOS, SuCoSan", "Mở ca & Khai quỹ, Quét QR check-in, Đặt hộ Walk-in/Hotline, Bán hàng POS, Khóa sân khẩn cấp 30s, Đổi sân, Đóng ca."],
        ["MOD-03", "Phân hệ Huấn luyện viên (Portal C - URL: /coach)", "Quản lý lớp K12 của HLV cơ hữu tại Sân 4 và hợp đồng thuê sân định kỳ tháng của HLV tự do B2B.", "LopDaoTaoK12, LichDayHLV, HopDongB2B, BangCongThuLao, SanBong (Sân 4)", "Xem lịch dạy Sân 4, Điểm danh lớp K12, Xác nhận hoàn thành ca (+300k), Thuê định kỳ B2B, Báo hủy lịch trước 24h."],
        ["MOD-04", "Phân hệ Quản lý cơ sở (Portal D - URL: /manager)", "Thiết lập giá động giờ vàng, duyệt mở lại sân sau sự cố, quản lý kho F&B, đối soát quỹ ca và bảng công HLV.", "BangGiaGioVang, KhoHang, SuCoSan, BienBanNghiemThu, CaLamViec", "Cấu hình bảng giá giờ vàng, Nghiệm thu mở lại sân, Quản lý kho F&B, Đối soát quỹ két tiền mặt, Duyệt bảng công HLV."],
        ["MOD-05", "Phân hệ Giám đốc điều hành", "Cung cấp dashboard báo cáo tài chính chiến lược, tỷ lệ lấp đầy sân và phê duyệt các dự án đầu tư mở rộng cơ sở.", "KeHoachDoanhThu, NhatKyBaoCao, DeXuatPheDuyet, ChiPhiVanHanh", "Báo cáo doanh thu toàn hệ thống, Biểu đồ nhiệt tỷ lệ lấp đầy, Báo cáo lợi nhuận chi phí, Phê duyệt thay thảm/lưới."],
        ["MOD-06", "Phân hệ Kế toán & Tài chính", "Kiểm soát dòng tiền thực tế, đối soát giao dịch VietQR Webhook, quản lý công nợ HLV/nhà cung cấp và khóa kỳ sổ sách.", "CongNoDoiTac, GiaoDichNganHang, DonDatSan, HoaDonPOS, ChiPhiVanHanh", "Theo dõi sổ quỹ thu chi, Đối soát VietQR với sao kê ngân hàng, Quản lý công nợ HLV B2B, Khóa sổ kỳ kế toán."],
        ["MOD-07", "Phân hệ Bán hàng POS & Dịch vụ", "Tích hợp tại quầy thu ngân để phục vụ nước giải khát, bóng thi đấu Franklin và dịch vụ cho thuê vợt Carbon.", "HangHoaDichVu, HoaDonPOS, ChiTietHoaDonPOS, ChenhLechQuy", "Chọn món giỏ hàng POS, In bill nhiệt 80mm tức thì, Đa phương thức thanh toán, Đổi trả hàng lỗi, Kiểm đếm tiền két."],
        ["MOD-08", "Phân hệ Quản trị hệ thống (Portal E - URL: /admin)", "Quản lý an ninh hạ tầng IT, cấp tài khoản phân quyền RBAC Least Privilege, giám sát Audit Logs và sao lưu CSDL.", "TaiKhoanNguoiDung, VaiTro, QuyenHan, BanSaoLuu, NhatKyHeThong, CauHinhBaoMat", "Cấp tài khoản & RBAC, Giám sát Audit Log realtime, Cấu hình API VietQR/Zalo, Sao lưu tức thời & Mã băm SHA-256."]
    ]
    format_general_table(doc, subsys_headers, subsys_data, [0.8, 1.5, 1.8, 1.4, 2.0], align_center_cols=[0])

    add_image_with_caption(doc, os.path.join(OUTPUT_DIR, "diagram_architecture.png"), 
                           "Hình 3.1: Kiến trúc tổng thể 5 Phân hệ (Portals) và luồng kết nối CSDL")

    print("[OK] Hoan thanh Section 3: 38 Thuc the nghiep vu (ENT) & 8 Phan he chuc nang.")
