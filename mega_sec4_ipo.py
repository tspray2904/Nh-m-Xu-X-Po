"""
MODULE MEGA REPORT - SECTION 4: PHÂN TÍCH CHỨC NĂNG ĐẾN TẬN CÙNG (IPO MODULES)
Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du
Cây phân rã chức năng toàn diện & Hơn 50 bảng IPO chi tiết chuẩn mực theo 8 phân hệ
"""

import os
from docx.shared import Inches, Pt, RGBColor
from report_helpers import (
    format_ipo_table, add_heading_1, add_heading_2, 
    add_heading_3, add_body_p, add_callout, add_image_with_caption
)

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"

def build_section_4(doc):
    add_heading_1(doc, "4. PHÂN TÍCH CHỨC NĂNG ĐẾN TẬN CÙNG (Chức năng con → Module)")
    
    # 4.1 Cấu trúc phân rã chức năng
    add_heading_2(doc, "4.1. Cấu trúc phân rã chức năng (Functional Decomposition Tree)")
    add_body_p(doc, "Toàn bộ kiến trúc chức năng của Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du được phân rã thành cây phân cấp đa tầng từ Phân hệ → Nhóm chức năng cấp 1 → Chức năng con (Module thực thi):")

    tree_text = (
        "HỆ THỐNG QUẢN LÝ VÀ KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU\n"
        "│\n"
        "├── 1. PHÂN HỆ QUẢN TRỊ HỆ THỐNG (ADMIN)\n"
        "│   ├── 1.1 Quản lý tài khoản người dùng\n"
        "│   │   ├── ADM-01: Xem danh sách tài khoản (chỉ đọc)\n"
        "│   │   ├── ADM-02: Thêm mới tài khoản nhân sự (Lễ tân, HLV, QL, Kế toán)\n"
        "│   │   ├── ADM-03: Cập nhật thông tin hồ sơ tài khoản\n"
        "│   │   ├── ADM-04: Khóa / Mở khóa tài khoản nhân sự\n"
        "│   │   ├── ADM-05: Đặt lại mật khẩu tạm thời\n"
        "│   │   └── ADM-06: Xóa tài khoản (Cơ chế xóa mềm bảo toàn dữ liệu)\n"
        "│   ├── 1.2 Phân quyền ma trận RBAC Least Privilege\n"
        "│   │   ├── ADM-07: Tạo / cập nhật / xóa nhóm vai trò\n"
        "│   │   ├── ADM-08: Cấp quyền hạn chức năng chi tiết cho vai trò\n"
        "│   │   ├── ADM-09: Thu hồi quyền hạn khỏi vai trò\n"
        "│   │   └── ADM-10: Xem ma trận phân quyền tổng thể\n"
        "│   ├── 1.3 Cấu hình cơ sở & Sân thi đấu\n"
        "│   │   ├── ADM-11: Xem thông tin cơ sở 50B Nguyễn Du\n"
        "│   │   ├── ADM-12: Cấu hình thông số kỹ thuật 4 sân thi đấu\n"
        "│   │   ├── ADM-13: Quy hoạch Sân 4 chuyên biệt đào tạo HLV\n"
        "│   │   └── ADM-14: Bật / tắt cờ bảo trì hệ thống\n"
        "│   ├── 1.4 Tích hợp Cổng thanh toán & API ngoại vi\n"
        "│   │   ├── ADM-15: Cấu hình API VietQR Pro / VNPay Webhook\n"
        "│   │   ├── ADM-16: Cấu hình SMS Brandname & Zalo ZNS OTP\n"
        "│   │   └── ADM-17: Cấu hình Google Maps định vị sân 50B Nguyễn Du\n"
        "│   ├── 1.5 Sao lưu & Phục hồi cơ sở dữ liệu\n"
        "│   │   ├── ADM-18: Tạo bản sao lưu CSDL tức thời (Snapshot)\n"
        "│   │   ├── ADM-19: Lập lịch sao lưu tự động định kỳ 02:00 sáng\n"
        "│   │   ├── ADM-20: Tải tệp sao lưu nén (.sql.gz) về máy trạm\n"
        "│   │   └── ADM-21: Khôi phục dữ liệu & Kiểm tra mã băm SHA-256\n"
        "│   └── 1.6 Giám sát an toàn & Kiểm toán\n"
        "│       ├── ADM-22: Xem nhật ký đăng nhập và thao tác người dùng\n"
        "│       ├── ADM-23: Tìm kiếm nâng cao và xuất file Audit Logs\n"
        "│       ├── ADM-24: Kiểm tra trạng thái máy chủ & Kết nối CSDL\n"
        "│       ├── ADM-25: Cấu hình chính sách mật khẩu & Session Timeout\n"
        "│       └── ADM-26: Khóa tài khoản có hành vi truy cập bất thường\n"
        "│\n"
        "├── 2. PHÂN HỆ CHỦ SÂN / GIÁM ĐỐC ĐIỀU HÀNH\n"
        "│   ├── 2.1 Phân tích kinh doanh & Chỉ số KPI\n"
        "│   │   ├── GD-01: Xem tổng hợp doanh thu toàn hệ thống\n"
        "│   │   ├── GD-02: Xem doanh thu chi tiết theo từng sân (Sân 1-4)\n"
        "│   │   ├── GD-03: Xem biểu đồ nhiệt tỷ lệ lấp đầy sân (% Occupancy)\n"
        "│   │   ├── GD-04: Phân tích lợi nhuận gộp và chi phí vận hành\n"
        "│   │   └── GD-05: Xem tổng hợp công nợ đối tác & HLV B2B\n"
        "│   ├── 2.2 Báo cáo chiến lược\n"
        "│   │   ├── GD-06: Xem báo cáo tần suất phát sinh sự cố kỹ thuật\n"
        "│   │   └── GD-07: Xuất báo cáo tài chính kiểm toán (Excel/PDF)\n"
        "│   └── 2.3 Quản trị vận hành & Phê duyệt cấp cao\n"
        "│       ├── GD-08: Phê duyệt đề xuất thay thảm / bảo dưỡng giàn đèn\n"
        "│       └── GD-09: Phê duyệt chính sách chiết khấu hợp đồng HLV B2B\n"
        "│\n"
        "├── 3. PHÂN HỆ QUẢN LÝ CƠ SỞ 50B NGUYỄN DU\n"
        "│   ├── 3.1 Cấu hình bảng giá & Phân bổ sân\n"
        "│   │   ├── QL-01: Thiết lập bảng giá động theo khung giờ (Giờ vàng 17-21h)\n"
        "│   │   ├── QL-02: Thiết lập tỷ lệ phụ thu cuối tuần và ngày lễ\n"
        "│   │   ├── QL-03: Phân bổ lịch hoạt động Sân 4 cho HLV và khách lẻ\n"
        "│   │   └── QL-04: Thiết lập chính sách hoàn tiền khi hủy lịch\n"
        "│   ├── 3.2 Nghiệm thu sự cố & Mở lại sân hoạt động\n"
        "│   │   ├── QL-05: Tiếp nhận phiếu báo sự cố khẩn cấp (First Responder)\n"
        "│   │   ├── QL-06: Điều phối kỹ thuật sửa chữa thảm, lưới, đèn\n"
        "│   │   ├── QL-07: Trực tiếp nghiệm thu an toàn & Duyệt mở lại sân\n"
        "│   │   └── QL-08: Giám sát phát hành mã Voucher đền bù sự cố\n"
        "│   └── 3.3 Quản lý kho F&B & Quản trị nhân sự\n"
        "│       ├── QL-09: Lập phiếu nhập kho nước uống, bóng, vợt\n"
        "│       ├── QL-10: Theo dõi cảnh báo tồn kho dưới ngưỡng tối thiểu\n"
        "│       ├── QL-11: Phân ca làm việc và kiểm tra trùng ca lễ tân\n"
        "│       ├── QL-12: Đối soát két tiền mặt bàn giao ca cuối ngày\n"
        "│       └── QL-13: Duyệt bảng công giờ đứng lớp HLV cơ hữu\n"
        "│\n"
        "├── 4. PHÂN HỆ HUẤN LUYỆN VIÊN (COACH PORTAL)\n"
        "│   ├── 4.1 HLV Cơ hữu dạy lớp K12 nội bộ\n"
        "│   │   ├── HLV-01: Xem lịch đào tạo cố định tại Sân 4\n"
        "│   │   ├── HLV-02: Xem danh sách học viên lớp K12\n"
        "│   │   ├── HLV-03: Điểm danh học viên buổi học\n"
        "│   │   └── HLV-04: Bấm xác nhận hoàn thành ca dạy (+300.000đ)\n"
        "│   └── 4.2 HLV Tự do (B2B) thuê sân định kỳ\n"
        "│       ├── HLV-05: Đăng ký hợp đồng thuê Sân 4 theo tháng (chiết khấu 15%)\n"
        "│       ├── HLV-06: Báo hủy lịch dạy trước 24 giờ không phạt cọc\n"
        "│       ├── HLV-07: Cảnh báo phạt 100% khi hủy lịch sát giờ < 24h\n"
        "│       └── HLV-08: Tra cứu lịch sử hợp đồng và công nợ tiền sân\n"
        "│\n"
        "├── 5. PHÂN HỆ LỄ TÂN / VẬN HÀNH QUẦY\n"
        "│   ├── 5.1 Quản lý ca trực & Live Court Dashboard\n"
        "│   │   ├── LT-01: Mở ca trực và khai báo số tiền quỹ đầu ca\n"
        "│   │   ├── LT-02: Giám sát sơ đồ 4 sân thời gian thực (Xanh/Đỏ/Vàng)\n"
        "│   │   ├── LT-03: Quét mã QR check-in đón khách trong 2 giây\n"
        "│   │   └── LT-04: Kích hoạt tín hiệu rơ-le bật đèn chiếu sáng sân\n"
        "│   └── 5.2 Đặt hộ Walk-in & First Responder 30 giây\n"
        "│       ├── LT-05: Đặt sân hộ khách vãng lai (Walk-in / Hotline)\n"
        "│       ├── LT-06: Khóa sân khẩn cấp 30 giây khi phát hiện sự cố\n"
        "│       ├── LT-07: 1-click đổi khách sang sân trống tương đương\n"
        "│       └── LT-08: Tự động cấp Voucher giảm 50k xin lỗi khách\n"
        "│\n"
        "├── 6. PHÂN HỆ THU NGÂN / BÁN HÀNG POS\n"
        "│   ├── 6.1 Bán hàng POS theo giỏ đơn\n"
        "│   │   ├── POS-01: Quét mã / chọn nước giải khát, bóng Franklin, thuê vợt Joola\n"
        "│   │   ├── POS-02: Gán đơn POS vào mã sân đang thi đấu\n"
        "│   │   ├── POS-03: Thanh toán đa kênh (Tiền mặt, VietQR tĩnh, Ví hội viên)\n"
        "│   │   ├── POS-04: In hóa đơn nhiệt khổ 80mm tức thì\n"
        "│   │   └── POS-05: Tự động trừ tồn kho hàng hóa thời gian thực\n"
        "│   └── 6.2 Đổi trả & Đóng ca kết két tiền\n"
        "│       ├── POS-06: Lập phiếu đổi trả hàng hóa lỗi\n"
        "│       ├── POS-07: Đóng ca trực và kiểm đếm tiền mặt thực nộp két\n"
        "│       └── POS-08: In biên bản kết quỹ ca đối soát chênh lệch thừa/thiếu\n"
        "│\n"
        "├── 7. PHÂN HỆ KHÁCH HÀNG (CUSTOMER PORTAL)\n"
        "│   ├── 7.1 Tra cứu timeline & Đặt sân trực tuyến\n"
        "│   │   ├── KH-01: Xem sơ đồ 4 sân và bảng giá động realtime\n"
        "│   │   ├── KH-02: Xem timeline ma trận 30 phút thời gian thực\n"
        "│   │   ├── KH-03: Đặt sân nhanh qua Guest Checkout (OTP Zalo/SMS)\n"
        "│   │   ├── KH-04: Khóa giữ slot tạm thời 5 phút (Redis Lock)\n"
        "│   │   └── KH-05: Thanh toán tự động qua mã VietQR Pro Webhook\n"
        "│   └── 7.2 Vé điện tử QR & Cổng thông tin Hội viên\n"
        "│       ├── KH-06: Xuất vé điện tử QR gửi tin nhắn OTT Zalo ZNS\n"
        "│       ├── KH-07: Nạp tiền ví số dư trả trước (Chiết khấu 5-15%)\n"
        "│       ├── KH-08: Tự hủy / Đổi lịch trước 12 giờ nhận hoàn tiền ví\n"
        "│       └── KH-09: Tra cứu lịch sử thi đấu và điểm tích lũy thăng hạng\n"
        "│\n"
        "└── 8. PHÂN HỆ KẾ TOÁN & TÀI CHÍNH\n"
        "    ├── 8.1 Đối soát tài chính\n"
        "    │   ├── KT-01: Theo dõi sổ quỹ thu chi toàn diện\n"
        "    │   ├── KT-02: Đối soát giao dịch VietQR Webhook với sao kê ngân hàng\n"
        "    │   ├── KT-03: Theo dõi công nợ nhà cung cấp bóng / vợt / nước\n"
        "    │   └── KT-04: Theo dõi công nợ tiền thuê sân HLV B2B\n"
        "    └── 8.2 Báo cáo & Khóa sổ kỳ kế toán\n"
        "        ├── KT-05: Khóa kỳ sổ sách kế toán tháng\n"
        "        └── KT-06: Xuất báo cáo tài chính tổng hợp có chữ ký số (PDF/Excel)"
    )
    add_callout(doc, tree_text, title="CÂY PHÂN RÃ CHỨC NĂNG HỆ THỐNG TOÀN DIỆN (DECOMPOSITION TREE):", hex_bg="F8FAFC", hex_border="0F172A")

    add_image_with_caption(doc, os.path.join(OUTPUT_DIR, "diagram_functional_decomposition_summary.png"), 
                           "Hình 4.0: Sơ đồ ma trận tổng hợp các chức năng con hiện có và giải trình tác dụng nghiệp vụ theo 5 phân hệ")

    # 4.2 Đặc tả chi tiết từng Module theo chuẩn IPO
    add_heading_2(doc, "4.2. Mô tả Module chi tiết (IPO – Input / Process / Output)")
    add_body_p(doc, "Dưới đây là tập hợp đầy đủ các bảng đặc tả chi tiết Input / Process / Output (IPO) cho các Module nghiệp vụ trọng tâm trong hệ thống. Mỗi module được phân tích toàn diện theo 7 tiêu chuẩn khoa học:")

    # -------------------------------------------------------------
    # HELPER GENERATOR FOR DETAILED IPO
    # -------------------------------------------------------------
    def add_standard_ipo(code, name, subsys, priority, actor, perm, input_desc, steps, rules, validates, exceptions, out_desc, db_update, logs, dataflow, entities, notes):
        process_text = (
            f"1. Các bước xử lý chi tiết:\n{steps}\n\n"
            f"2. Quy tắc nghiệp vụ bắt buộc:\n{rules}\n\n"
            f"3. Kiểm tra tính hợp lệ (Validation):\n{validates}\n\n"
            f"4. Xử lý ngoại lệ (Exception Handling):\n{exceptions}"
        )
        ipo_rows = [
            ("Tác nhân (Actor)", actor),
            ("Quyền hạn (Permission)", perm),
            ("Đầu vào (Input)", input_desc),
            ("Quy trình xử lý (Process)", process_text),
            ("Đầu ra (Output)", out_desc),
            ("Dữ liệu cập nhật", db_update),
            ("Thông báo / Nhật ký (Logs)", logs),
            ("Luồng dữ liệu liên quan", dataflow),
            ("Đối tượng bị đọc / ghi / cập nhật", entities),
            ("Ghi chú & Ràng buộc", notes)
        ]
        format_ipo_table(doc, code, name, subsys, priority, ipo_rows)

    # =============================================================
    # 4.2.1 PHÂN HỆ ADMIN
    # =============================================================
    add_heading_3(doc, "4.2.1. Phân hệ Quản trị hệ thống (Admin)")

    add_standard_ipo(
        "MOD-01-01", "Xem danh sách tài khoản người dùng", "Phân hệ Admin", "Trung bình",
        "Quản trị viên hệ thống (Admin)", "Chỉ xem trong phạm vi phân quyền ADMIN; không chỉnh sửa trực tiếp trên danh sách.",
        "Bộ lọc tra cứu: Tên đăng nhập, họ tên nhân viên, số điện thoại, vai trò (ROLE_STAFF, ROLE_COACH, ROLE_MANAGER), chi nhánh 50B Nguyễn Du, trạng thái hoạt động.",
        "1. Admin truy cập màn hình Quản lý tài khoản trên thanh điều hướng.\n2. Hệ thống kiểm tra quyền truy cập và hiển thị danh sách tài khoản theo trang mặc định (20 tài khoản/trang).\n3. Admin nhập từ khóa tìm kiếm hoặc chọn bộ lọc vai trò.\n4. Hệ thống thực hiện truy vấn cơ sở dữ liệu và trả về kết quả khớp điều kiện.",
        "1. Dữ liệu nhạy cảm như chuỗi băm mật khẩu (Password Hash) tuyệt đối không được hiển thị lên màn hình.\n2. Admin chỉ có quyền xem và tra cứu, không được sửa trực tiếp trên lưới hiển thị.",
        "1. Kiểm tra tính hợp lệ của Token xác thực phiên đăng nhập.\n2. Chuẩn hóa chuỗi tìm kiếm, lọc các ký tự đặc biệt chống SQL Injection.",
        "1. Không tìm thấy tài khoản phù hợp: Hiển thị thông báo 'Không tìm thấy kết quả phù hợp' và nút đặt lại bộ lọc.\n2. Lỗi kết nối CSDL: Thông báo lỗi hệ thống và cho phép thử lại.",
        "Bảng danh sách tài khoản kèm phân trang và tổng số lượng bản ghi.", "Không cập nhật dữ liệu nghiệp vụ gốc.",
        "Ghi nhật ký tra cứu danh sách tài khoản vào bảng NhatKyHeThong.",
        "Admin gửi yêu cầu lọc → Kiểm tra quyền ADMIN → Truy vấn TaiKhoanNguoiDung kết hợp VaiTro → Loại bỏ trường nhạy cảm → Trả danh sách hiển thị.",
        "Đọc: TaiKhoanNguoiDung, VaiTro. Ghi: NhatKyHeThong. Cập nhật: Không.",
        "Thời gian phản hồi truy vấn danh sách phải đạt dưới 1.5 giây."
    )

    add_standard_ipo(
        "MOD-01-02", "Thêm mới tài khoản nhân sự", "Phân hệ Admin", "Cao",
        "Quản trị viên hệ thống (Admin)", "Toàn quyền tạo mới tài khoản theo phân quyền ADMIN.",
        "Họ và tên nhân sự, Số điện thoại (chính chủ), Email nhận thông báo, Tên đăng nhập, Mật khẩu khởi tạo, Vai trò gán (Lễ tân / Thu ngân / HLV Cơ hữu / Quản lý cơ sở).",
        "1. Admin nhấn nút 'Thêm tài khoản' tại màn hình Quản lý người dùng.\n2. Hệ thống hiển thị biểu mẫu khai báo thông tin kèm danh mục vai trò đang hoạt động.\n3. Admin điền đầy đủ các trường thông tin bắt buộc và nhấn 'Lưu'.\n4. Hệ thống kiểm tra trùng lặp SĐT, Email và đối chiếu chính sách mật khẩu.\n5. Mã hóa mật khẩu bằng thuật toán Bcrypt (Salt 12 vòng), ghi bản ghi mới vào CSDL.\n6. Tự động bật cờ 'Bắt buộc đổi mật khẩu ở lần đăng nhập đầu tiên'.",
        "1. Số điện thoại và Email phải là duy nhất trên toàn hệ thống.\n2. Mỗi tài khoản nhân sự bắt buộc gắn với một vai trò hợp lệ.\n3. Admin tuyệt đối không được tự gán cho tài khoản quyền đặt sân hoặc thu tiền POS.",
        "1. Kiểm tra định dạng số điện thoại Việt Nam (10 chữ số hợp lệ).\n2. Kiểm tra độ dài mật khẩu tối thiểu 8 ký tự, có chữ hoa, chữ thường và chữ số.",
        "1. Trùng lặp SĐT/Email: Từ chối lưu, hiển thị thông báo lỗi cụ thể tại trường vi phạm.\n2. Lỗi kết nối CSDL: Rollback giao dịch và hiển thị thông báo thất bại.",
        "Tài khoản nhân sự mới được kích hoạt, xuất hiện trong danh sách tài khoản.",
        "Thêm mới 01 bản ghi vào bảng TaiKhoanNguoiDung.",
        "Ghi log tạo mới tài khoản vào NhatKyHeThong (Admin thực hiện, ID tài khoản mới, thời gian).",
        "Admin nhập biểu mẫu → Validate dữ liệu & chính sách bảo mật → Băm Bcrypt → INSERT TaiKhoanNguoiDung → Ghi log → Thông báo kết quả.",
        "Đọc: TaiKhoanNguoiDung, VaiTro, CauHinhBaoMat. Ghi: TaiKhoanNguoiDung, NhatKyHeThong. Cập nhật: Không.",
        "Mật khẩu phải được băm an toàn trước khi lưu, tuyệt đối không lưu văn bản thuần."
    )

    add_standard_ipo(
        "MOD-01-04", "Khóa / Mở khóa tài khoản nhân sự", "Phân hệ Admin", "Cao",
        "Quản trị viên hệ thống (Admin)", "Quyền khóa và mở khóa tài khoản nhân sự trên toàn hệ thống.",
        "Mã tài khoản (MaTaiKhoan), Hành động (Khóa / Mở khóa), Lý do thực hiện khóa tài khoản.",
        "1. Admin chọn tài khoản cần xử lý trên danh sách và nhấn 'Khóa' hoặc 'Mở khóa'.\n2. Hệ thống hiển thị hộp thoại xác nhận và yêu cầu nhập lý do thực hiện.\n3. Admin xác nhận thao tác.\n4. Hệ thống kiểm tra quy tắc an toàn (không tự khóa chính mình).\n5. Cập nhật trạng thái tài khoản trong CSDL; nếu là khóa thì thu hồi ngay lập tức toàn bộ phiên làm việc của tài khoản đó.",
        "1. Tài khoản ở trạng thái 'Đã khóa' bị từ chối đăng nhập vào toàn bộ hệ thống.\n2. Khi tài khoản bị khóa, mọi phiên đăng nhập đang hoạt động phải bị ngắt kết nối tức thời.\n3. Khi mở khóa, hệ thống tự động đặt lại bộ đếm số lần đăng nhập sai về 0.",
        "1. Kiểm tra MaTaiKhoan khác với tài khoản Admin đang thực hiện.\n2. Kiểm tra trạng thái hiện tại phải tương thích với hành động (Đang hoạt động → Khóa, Đã khóa → Mở).",
        "1. Admin cố tình khóa tài khoản của chính mình: Chặn thao tác và cảnh báo bảo vệ an toàn.\n2. Lỗi cập nhật CSDL: Giữ nguyên trạng thái cũ và báo lỗi.",
        "Trạng thái tài khoản được cập nhật; thông báo thành công hiển thị trên màn hình.",
        "Cập nhật trường TrangThai, LyDoKhoa, SoLanDangNhapSai trong bảng TaiKhoanNguoiDung.",
        "Ghi nhận sự kiện khóa/mở khóa tài khoản vào NhatKyHeThong.",
        "Admin xác nhận khóa → Kiểm tra an toàn → Cập nhật TaiKhoanNguoiDung → Hủy phiên truy cập → Ghi log → Thông báo.",
        "Đọc: TaiKhoanNguoiDung. Ghi: NhatKyHeThong. Cập nhật: TaiKhoanNguoiDung, PhienDangNhap.",
        "Thời gian vô hiệu hóa phiên truy cập khi khóa tài khoản phải đạt dưới 1 giây."
    )

    add_standard_ipo(
        "MOD-02-02", "Cấp quyền ma trận RBAC Least Privilege", "Phân hệ Admin", "Cao",
        "Quản trị viên hệ thống (Admin)", "Toàn quyền cấu hình và gán quyền hạn cho các vai trò trong hệ thống.",
        "Mã vai trò (MaVaiTro), Danh sách các mã quyền hạn được chọn cấp (MaQuyen).",
        "1. Admin chọn một vai trò cần cấu hình trên ma trận phân quyền.\n2. Hệ thống hiển thị cây danh mục toàn bộ các quyền hạn theo từng phân hệ.\n3. Admin tích chọn bổ sung các quyền hạn cần cấp và nhấn 'Lưu'.\n4. Hệ thống kiểm tra tính hợp lệ và quy tắc đặc quyền tối thiểu (Least Privilege).\n5. Cập nhật bảng liên kết phân quyền và làm mới bộ nhớ đệm (cache) quyền truy cập.",
        "1. Nghiêm cấm cấp quyền đặt sân, check-in hoặc bán hàng POS cho vai trò ADMIN.\n2. Tuân thủ tính phụ thuộc: Khi cấp quyền sửa/xóa thì vai trò phải có quyền xem của module đó.\n3. Việc cấp quyền có hiệu lực ngay lập tức cho các tài khoản trực thuộc vai trò.",
        "1. Kiểm tra tính hợp lệ của mã vai trò và danh sách mã quyền.\n2. Kiểm tra quyền phụ thuộc trước khi ghi dữ liệu.",
        "1. Vi phạm quy tắc Least Privilege của Admin: Hệ thống từ chối lưu và cảnh báo vi phạm bảo mật.\n2. Lỗi ghi dữ liệu: Rollback giao dịch và báo lỗi.",
        "Ma trận phân quyền được cập nhật; quyền mới có hiệu lực ngay ở lần gọi API kế tiếp.",
        "Thêm mới các bản ghi trong bảng liên kết VaiTro_QuyenHan.",
        "Ghi log chi tiết danh sách quyền vừa được cấp vào NhatKyHeThong.",
        "Admin chọn vai trò & tích quyền → Validate Least Privilege → Ghi bảng liên kết → Làm mới cache quyền → Ghi log → Thông báo.",
        "Đọc: VaiTro, QuyenHan. Ghi: VaiTro_QuyenHan, NhatKyHeThong. Cập nhật: Cache phân quyền.",
        "Đảm bảo phân quyền chặt chẽ giữa bộ phận quản trị IT và bộ phận vận hành kinh doanh."
    )

    add_standard_ipo(
        "MOD-05-01", "Tạo bản sao lưu CSDL tức thời", "Phân hệ Admin", "Cao",
        "Quản trị viên hệ thống (Admin)", "Quyền kích hoạt tạo bản sao lưu dữ liệu hệ thống thủ công.",
        "Tên bản sao lưu (mặc định sinh theo chuẩn BACKUP_50BNGUYENDU_YYYYMMDD_HHMMSS), Ghi chú mục đích sao lưu.",
        "1. Admin truy cập module Sao lưu & Phục hồi CSDL và nhấn 'Tạo bản sao lưu'.\n2. Admin nhập ghi chú và xác nhận thực hiện.\n3. Hệ thống kiểm tra dung lượng ổ đĩa lưu trữ an toàn còn trống.\n4. Kích hoạt tiến trình trích xuất snapshot CSDL nhất quán, nén tệp (.sql.gz) và tính toán mã băm SHA-256 Checksum.\n5. Ghi nhận thông tin bản sao lưu vào bảng BanSaoLuu.",
        "1. Tiến trình sao lưu chạy nền (background) không làm gián đoạn các giao dịch đặt sân và POS đang diễn ra.\n2. Mọi bản sao lưu thành công bắt buộc phải có mã băm SHA-256 đi kèm để kiểm chứng tính toàn vẹn.",
        "1. Kiểm tra dung lượng ổ cứng lưu trữ trống phải lớn hơn tối thiểu 2 lần kích thước CSDL hiện tại.\n2. Kiểm tra không có tiến trình sao lưu nào khác đang chạy đồng thời.",
        "1. Không đủ dung lượng ổ đĩa: Dừng tiến trình, thông báo thất bại và đề xuất dọn dẹp bản cũ.\n2. Lỗi nén dữ liệu: Xóa tệp tạm lỗi và cập nhật trạng thái thất bại.",
        "Tệp sao lưu mới xuất hiện trong danh sách lịch sử kèm dung lượng và mã hash SHA-256.",
        "Thêm 01 bản ghi mới vào bảng BanSaoLuu; tạo tệp sao lưu vật lý trên ổ đĩa.",
        "Ghi log tạo bản sao lưu CSDL vào NhatKyHeThong.",
        "Admin kích hoạt sao lưu → Kiểm tra dung lượng → Dump CSDL & Nén → Tính mã SHA-256 → Lưu Storage & BanSaoLuu → Ghi log → Thông báo.",
        "Đọc: Toàn bộ CSDL hệ thống. Ghi: BanSaoLuu, NhatKyHeThong, Tệp vật lý Storage. Cập nhật: Không.",
        "Tệp sao lưu được lưu trữ tại thư mục an toàn và mã hóa mật khẩu bảo vệ."
    )

    add_standard_ipo(
        "MOD-05-04", "Khôi phục dữ liệu & Kiểm tra mã băm SHA-256", "Phân hệ Admin", "Cực cao",
        "Quản trị viên hệ thống (Admin)", "Quyền khôi phục dữ liệu hệ thống khi gặp sự cố thảm họa.",
        "Mã bản sao lưu được chọn (MaBanSaoLuu), Xác thực mật khẩu cấp cao của Admin hoặc mã OTP.",
        "1. Admin chọn bản sao lưu mong muốn và nhấn 'Khôi phục dữ liệu'.\n2. Hệ thống cảnh báo mức độ nghiêm trọng (dữ liệu sau thời điểm sao lưu sẽ bị ghi đè) và yêu cầu nhập mật khẩu xác thực 2 bước.\n3. Sau khi xác thực thành công, hệ thống tạm đóng các kết nối ghi từ Web và quầy POS.\n4. Tự động tạo bản snapshot dự phòng hiện tại (Pre-restore Snapshot).\n5. Giải nén, nạp dữ liệu từ bản sao lưu vào CSDL và đối chiếu mã hash SHA-256.\n6. Tự động chạy bộ kiểm tra toàn vẹn bảng, chỉ mục và khóa ngoại sau phục hồi.",
        "1. Bắt buộc tạo Pre-restore Snapshot trước khi ghi đè dữ liệu để có thể hoàn tác (rollback) nếu lỗi.\n2. Sau khi khôi phục bắt buộc phải thực hiện kiểm tra tính toàn vẹn CSDL trước khi mở lại cho người dùng.",
        "1. Xác thực đúng mật khẩu cấp cao của Admin.\n2. Kiểm tra mã băm SHA-256 của tệp sao lưu khớp 100% với mã lưu trữ ban đầu.",
        "1. Mã băm SHA-256 sai lệch (tệp bị hỏng hoặc bị can thiệp): Dừng ngay lập tức và cảnh báo tệp không toàn vẹn.\n2. Lỗi giữa quá trình nạp: Tự động hoàn tác về bản Pre-restore Snapshot và thông báo lỗi.",
        "Hệ thống CSDL được khôi phục về trạng thái an toàn; báo cáo kiểm tra toàn vẹn hiển thị thành công.",
        "Ghi đè dữ liệu các bảng nghiệp vụ về mốc thời điểm sao lưu; cập nhật bảng BanSaoLuu.",
        "Ghi nhận sự kiện khôi phục CSDL nghiêm trọng vào NhatKyHeThong.",
        "Admin chọn bản sao lưu & xác thực 2 bước → Tạo Pre-restore Snapshot → Kiểm tra SHA-256 → Nạp dữ liệu → Kiểm tra toàn vẹn → Mở lại hệ thống → Ghi log.",
        "Đọc: Tệp sao lưu vật lý, BanSaoLuu. Ghi: NhatKyHeThong. Cập nhật: Toàn bộ CSDL hệ thống.",
        "Thao tác khôi phục chỉ được thực hiện trong tình huống sự cố nghiêm trọng có sự đồng thuận của Ban Giám đốc."
    )

    # =============================================================
    # 4.2.2 PHÂN HỆ GIÁM ĐỐC / CHỦ SÂN
    # =============================================================
    add_heading_3(doc, "4.2.2. Phân hệ Chủ sân / Giám đốc điều hành")

    add_standard_ipo(
        "MOD-02-01", "Xem tổng hợp doanh thu toàn hệ thống", "Phân hệ Giám đốc", "Trung bình",
        "Chủ sân / Giám đốc điều hành", "Chỉ xem và tra cứu trong phạm vi phân quyền GIÁM ĐỐC; không sửa đổi số liệu gốc.",
        "Bộ lọc thời gian: Hôm nay, Tuần này, Tháng này, Quý này, Năm này hoặc khoảng ngày tùy chọn; Phân loại nguồn thu: Tiền sân, F&B quầy POS, Hợp đồng đào tạo HLV.",
        "1. Giám đốc đăng nhập Portal Quản trị cấp cao và chọn chức năng Báo cáo doanh thu.\n2. Hệ thống kiểm tra quyền truy cập và tải số liệu tổng hợp mặc định của tháng hiện tại.\n3. Giám đốc lựa chọn khoảng thời gian và phân loại nguồn thu cần phân tích.\n4. Hệ thống thực hiện truy vấn tổng hợp từ các bảng DonDatSan, HoaDonPOS và BangCongThuLao.\n5. Hiển thị bảng tổng hợp doanh thu, biểu đồ cột so sánh và các chỉ số tăng trưởng.",
        "1. Dữ liệu báo cáo tài chính là dữ liệu chỉ đọc, phản ánh chính xác số liệu giao dịch đã chốt sổ.\n2. Doanh thu tiền sân chỉ tính các đơn có trạng thái CONFIRMED hoặc COMPLETED (loại bỏ đơn hủy hoặc đơn chờ giữ chỗ).",
        "1. Kiểm tra khoảng thời gian bắt đầu phải nhỏ hơn hoặc bằng thời gian kết thúc.\n2. Kiểm tra quyền giám đốc hợp lệ.",
        "1. Khoảng thời gian không có giao dịch: Hiển thị biểu đồ rỗng kèm thông báo 'Không phát sinh doanh thu trong kỳ'.\n2. Lỗi truy vấn: Hiển thị nút tải lại dữ liệu.",
        "Bảng tổng hợp doanh thu chi tiết, biểu đồ trực quan hóa dòng tiền và tỷ trọng từng nguồn thu.",
        "Không cập nhật dữ liệu nghiệp vụ gốc.",
        "Ghi nhận nhật ký tra cứu báo cáo doanh thu vào NhatKyBaoCao.",
        "Giám đốc chọn bộ lọc → Truy vấn DonDatSan, HoaDonPOS, BangCongThuLao → Tổng hợp số liệu → Hiển thị Dashboard → Ghi log.",
        "Đọc: DonDatSan, HoaDonPOS, BangCongThuLao, ChiPhiVanHanh. Ghi: NhatKyBaoCao. Cập nhật: Không.",
        "Dữ liệu được cập nhật tức thời (Near real-time) với độ trễ không quá 5 giây sau mỗi giao dịch thanh toán."
    )

    add_standard_ipo(
        "MOD-02-03", "Xem biểu đồ nhiệt tỷ lệ lấp đầy sân (Occupancy Heatmap)", "Phân hệ Giám đốc", "Cao",
        "Chủ sân / Giám đốc điều hành", "Quyền xem báo cáo hiệu suất sử dụng sân bãi của Giám đốc.",
        "Khoảng thời gian phân tích (theo tuần hoặc theo tháng); Chọn cụm sân (Sân 1, Sân 2, Sân 3, Sân 4 hoặc toàn bộ 4 sân).",
        "1. Giám đốc mở chức năng Biểu đồ nhiệt tỷ lệ lấp đầy sân.\n2. Hệ thống tổng hợp toàn bộ các khung giờ 30 phút đã được đặt thi đấu thành công trong kỳ.\n3. Tính toán công thức: Tỷ lệ lấp đầy = (Tổng số slot đã đặt / Tổng số slot khả dụng) x 100% cho từng mốc giờ từ 06:00 đến 23:00.\n4. Hiển thị ma trận nhiệt với dải màu trực quan: Đỏ thẫm (> 90% - Giờ cao điểm quá tải), Vàng (50-80% - Bình thường), Xanh nhạt (< 30% - Giờ thấp điểm vắng khách).",
        "1. Số liệu lấp đầy là cơ sở khoa học để ban điều hành điều chỉnh bảng giá động và tung các mã voucher kích cầu giờ trưa vắng khách.\n2. Phân định rõ tỷ lệ lấp đầy giữa sân phong trào (Sân 1-3) và sân chuyên biệt đào tạo (Sân 4).",
        "1. Kiểm tra tính hợp lệ của kỳ báo cáo.\n2. Loại trừ các khung giờ sân bị khóa do sự cố bảo trì khỏi mẫu số slot khả dụng.",
        "1. Không có dữ liệu: Hiển thị thông báo hướng dẫn chọn kỳ báo cáo khác.",
        "Ma trận nhiệt tỷ lệ lấp đầy trực quan 34 khung giờ trong ngày của từng sân.",
        "Không cập nhật dữ liệu nghiệp vụ.",
        "Ghi log xem báo cáo hiệu suất lấp đầy vào NhatKyBaoCao.",
        "Giám đốc chọn kỳ → Truy vấn KhungGioDatSan, DonDatSan, SanBong → Tính toán tỷ lệ phần trăm → Render Heatmap trực quan.",
        "Đọc: KhungGioDatSan, DonDatSan, SanBong, SuCoSan. Ghi: NhatKyBaoCao. Cập nhật: Không.",
        "Biểu đồ nhiệt giúp ban lãnh đạo tối ưu hóa tối đa doanh thu trên từng mét vuông sân bãi."
    )

    add_standard_ipo(
        "MOD-02-15", "Phê duyệt đề xuất đầu tư thay thảm / bảo dưỡng sân", "Phân hệ Giám đốc", "Cao",
        "Chủ sân / Giám đốc điều hành", "Toàn quyền phê duyệt chi ngân sách đầu tư cơ sở vật chất.",
        "Mã đề xuất (MaDeXuat), Quyết định phê duyệt (Chấp thuận / Từ chối / Yêu cầu giải trình thêm), Dự toán kinh phí phê duyệt, Ý kiến chỉ đạo.",
        "1. Giám đốc mở danh sách các đề xuất đầu tư cơ sở vật chất do Quản lý cơ sở gửi lên.\n2. Xem chi tiết nội dung: Hạng mục cần thay thế (thay thảm Silicon PU Sân 2, thay bóng đèn LED Sân 1), báo giá nhà thầu, dự toán kinh phí.\n3. Giám đốc chọn quyết định 'Phê duyệt' hoặc 'Từ chối'.\n4. Nếu từ chối, bắt buộc nhập lý do; nếu duyệt, hệ thống cập nhật trạng thái phiếu và ghi nhận hạn mức chi vào sổ quỹ dự toán.\n5. Thông báo kết quả tức thời tới tài khoản của Quản lý cơ sở.",
        "1. Các khoản chi đầu tư vượt định mức 10.000.000đ bắt buộc phải có sự phê duyệt của Giám đốc điều hành.\n2. Đề xuất đã duyệt thành công không được phép chỉnh sửa số tiền dự toán.",
        "1. Kiểm tra MaDeXuat đang ở trạng thái 'Chờ duyệt'.\n2. Bắt buộc nhập ý kiến chỉ đạo nếu từ chối đề xuất.",
        "1. Đề xuất đã bị hủy hoặc đã xử lý trước đó: Cảnh báo trạng thái hiện tại và ngăn thao tác trùng lặp.",
        "Phiếu đề xuất chuyển trạng thái 'Đã duyệt'; thông báo kết quả gửi tới Quản lý cơ sở.",
        "Cập nhật trường TrangThaiDuyet, NguoiDuyet, NgayDuyet, YKienChiDao trong bảng DeXuatPheDuyet.",
        "Ghi nhận log phê duyệt ngân sách đầu tư vào NhatKyHeThong.",
        "Giám đốc xem đề xuất → Nhập ý kiến & Quyết định → Cập nhật DeXuatPheDuyet → Ghi nhận sổ quỹ dự toán → Gửi thông báo Quản lý cơ sở.",
        "Đọc: DeXuatPheDuyet, SanBong. Ghi: NhatKyHeThong. Cập nhật: DeXuatPheDuyet.",
        "Đảm bảo kiểm soát chặt chẽ ngân sách tái đầu tư nâng cấp cơ sở vật chất sân thể thao."
    )

    # =============================================================
    # 4.2.3 PHÂN HỆ QUẢN LÝ CƠ SỞ 50B NGUYỄN DU
    # =============================================================
    add_heading_3(doc, "4.2.3. Phân hệ Quản lý cơ sở 50B Nguyễn Du")

    add_standard_ipo(
        "MOD-04-01", "Cấu hình bảng giá động theo khung giờ vàng", "Phân hệ Quản lý", "Cao",
        "Quản lý cơ sở (Facility Manager)", "Quyền thiết lập biểu giá thuê sân và chính sách kinh doanh.",
        "Mã khung giờ, Tên khung giờ (Giờ sáng sớm, Giờ trưa kích cầu, Giờ vàng cao điểm, Giờ đêm muộn), Giờ bắt đầu, Giờ kết thúc, Giá thuê mỗi giờ, Sân áp dụng (Sân 1, Sân 2, Sân 3).",
        "1. Quản lý cơ sở truy cập mục Cấu hình giá thuê sân.\n2. Hệ thống tải bảng giá hiện hành của 4 sân.\n3. Quản lý điều chỉnh mức giá cho khung giờ vàng 17h-21h (250.000đ/h = 125k/30p) hoặc giờ thường (150.000đ/h = 75k/30p).\n4. Thiết lập ngày bắt đầu có hiệu lực và nhấn 'Lưu cấu hình'.\n5. Hệ thống kiểm tra tính hợp lệ và cập nhật bảng giá động trên toàn hệ thống đặt sân trực tuyến.",
        "1. Bảng giá mới áp dụng ngay lập tức cho các đơn đặt sân mới phát sinh; các đơn đã đặt và thanh toán trước đó được giữ nguyên giá cũ.\n2. Không được để trống khoảng thời gian giữa các khung giờ trong ngày (đảm bảo phủ kín từ 06:00 đến 23:00).",
        "1. Kiểm tra Giờ bắt đầu phải nhỏ hơn Giờ kết thúc.\n2. Kiểm tra giá thuê phải là số dương lớn hơn 0.",
        "1. Thiết lập khung giờ bị chồng lấn nhau: Hệ thống báo lỗi xung đột thời gian và chỉ rõ vị trí giờ bị trùng lặp.\n2. Lỗi lưu CSDL: Giữ nguyên bảng giá cũ và thông báo lỗi.",
        "Bảng giá động mới được kích hoạt, đồng bộ ngay lập tức lên giao diện khách đặt sân và màn hình quầy tiếp tân.",
        "Cập nhật các bản ghi trong bảng BangGiaGioVang.",
        "Ghi log thay đổi bảng giá sân vào NhatKyHeThong (Quản lý thực hiện, giá cũ, giá mới, thời gian).",
        "Quản lý nhập biểu giá mới → Validate tính liên tục & không chồng lấn → UPDATE BangGiaGioVang → Đồng bộ timeline đặt sân → Ghi log.",
        "Đọc: BangGiaGioVang, SanBong. Ghi: NhatKyHeThong. Cập nhật: BangGiaGioVang.",
        "Giúp cơ sở 50B Nguyễn Du linh hoạt tối ưu doanh thu theo quy luật cung cầu thị trường thể thao."
    )

    add_standard_ipo(
        "MOD-04-07", "Nghiệm thu sự cố & Phê duyệt mở lại sân hoạt động", "Phân hệ Quản lý", "Cực cao",
        "Quản lý cơ sở (Facility Manager)", "Thẩm quyền ĐỘC QUYỀN của Quản lý cơ sở; Nhân viên quầy bị cấm tuyệt đối chức năng này.",
        "Mã sự cố kỹ thuật (MaSuCo), Biên bản nghiệm thu kỹ thuật (đèn đã sáng, thảm đã khô, lưới đã căng chuẩn 0.914m), Chi phí sửa chữa thực tế, Quyết định mở lại sân.",
        "1. Sau khi đội thợ hoàn tất khắc phục sự cố tại sân, Quản lý cơ sở trực tiếp xuống sân kiểm tra an toàn kỹ thuật hiện trường.\n2. Quản lý đăng nhập Portal Quản lý, mở danh sách phiếu sự cố đang ở trạng thái 'EMERGENCY_LOCKED'.\n3. Nhập ghi chú kết quả nghiệm thu, chi phí sửa chữa (nếu có) và nhấn 'Phê duyệt hoàn tất sửa chữa & Mở lại sân'.\n4. Hệ thống chuyển trạng thái sự cố sang 'RESOLVED' và cập nhật trạng thái Sân thi đấu từ 'MAINTENANCE' sang 'ACTIVE'.\n5. Sân được mở lại trên sơ đồ đặt chỗ; hệ thống sẵn sàng tiếp nhận các lượt đặt sân mới.",
        "1. Nhân viên ca trực TUYỆT ĐỐI BỊ CẤM quyền này. Chỉ có tài khoản Quản lý mới được phê duyệt mở lại sân nhằm chống hành vi gian lận khóa sân ảo để trục lợi.\n2. Phải hoàn tất việc sửa chữa và xác nhận an toàn kỹ thuật trước khi bấm mở lại sân.",
        "1. Xác thực đúng quyền hạn của tài khoản Quản lý cơ sở.\n2. Kiểm tra phiếu sự cố đang ở trạng thái bị khóa khẩn cấp.",
        "1. Tài khoản nhân viên lễ tân cố tình gọi API mở sân: Hệ thống chặn đứng và trả mã lỗi 403 Forbidden.\n2. Lỗi cập nhật CSDL: Giữ nguyên trạng thái khóa để bảo đảm an toàn.",
        "Sân thi đấu chuyển sang màu Xanh (Hoạt động bình thường) trên sơ đồ Live Court Dashboard và web khách hàng.",
        "Cập nhật trạng thái trong bảng SuCoSan (TrangThai = 'RESOLVED') và bảng SanBong (TrangThai = 'ACTIVE').",
        "Ghi nhận nhật ký nghiệm thu mở lại sân vào NhatKyHeThong.",
        "Quản lý nghiệm thu hiện trường → Nhập kết quả → UPDATE SuCoSan & SanBong → Đồng bộ WebSocket trạng thái sân → Ghi log.",
        "Đọc: SuCoSan, SanBong. Ghi: BienBanNghiemThu, NhatKyHeThong. Cập nhật: SuCoSan, SanBong.",
        "Quy trình kiểm soát 2 vòng: Nhân viên khóa khẩn cấp 30s (First Responder) - Quản lý nghiệm thu mở lại sân."
    )

    add_standard_ipo(
        "MOD-04-12", "Đối soát két tiền mặt bàn giao ca trực cuối ngày", "Phân hệ Quản lý", "Cao",
        "Quản lý cơ sở (Facility Manager)", "Quyền đối soát tài chính ca trực và duyệt bàn giao két tiền mặt.",
        "Mã ca làm việc (MaCa), Tiền mặt đầu ca, Tiền mặt thu bán đơn trong ca, Tiền mặt thực nộp kiểm đếm, Biên bản bàn giao của thu ngân.",
        "1. Khi hết ca trực, Quản lý cơ sở cùng nhân viên thu ngân mở két tiền mặt tại quầy để kiểm đếm trực tiếp.\n2. Quản lý mở màn hình Đối soát ca trên phần mềm.\n3. Phần mềm tự động tổng hợp số tiền bán hàng ghi nhận trong ca: Tiền mặt dự kiến = Tiền đầu ca + Doanh thu tiền mặt trong ca - Tiền chi hoàn trả.\n4. Đối chiếu với số tiền mặt kiểm đếm thực tế; nếu khớp (Chênh lệch = 0), Quản lý bấm 'Xác nhận đối soát thành công'.\n5. Nếu có chênh lệch thừa hoặc thiếu, yêu cầu thu ngân nhập lý do giải trình và ký biên bản điện tử.",
        "1. Mọi khoản chênh lệch tiền mặt vượt quá 50.000đ bắt buộc phải lập biên bản giải trình nguyên nhân.\n2. Ca trực chỉ được chuyển trạng thái 'ĐÃ ĐÓNG' sau khi có xác nhận của Quản lý cơ sở.",
        "1. Kiểm tra số tiền mặt thực tế không được để trống.\n2. Kiểm tra tính hợp lệ của biên bản đối soát.",
        "1. Phát hiện thất thoát tiền mặt nghiêm trọng: Tạm đình chỉ ca và trích xuất camera an ninh đối chiếu với Audit Log hóa đơn POS.",
        "Biên bản đối soát ca được xác nhận thành công; ca trực chính thức đóng và chuyển tiền vào két an toàn.",
        "Cập nhật trường TrangThai = 'CLOSED', TienMatThucTe, ChenhLech, NguoiXacNhan trong bảng CaLamViec.",
        "Ghi log chốt quỹ bàn giao ca vào NhatKyHeThong.",
        "Quản lý & Thu ngân kiểm đếm tiền → Nhập tiền thực tế → Hệ thống so sánh đối soát → Ký duyệt biên bản → Cập nhật CaLamViec → Ghi log.",
        "Đọc: CaLamViec, HoaDonPOS, DonDatSan. Ghi: ChenhLechQuy, NhatKyHeThong. Cập nhật: CaLamViec.",
        "Triệt tiêu 100% tình trạng thất thoát tiền mặt và tranh chấp trách nhiệm giữa các ca trực tại 50B Nguyễn Du."
    )

    # =============================================================
    # 4.2.4 PHÂN HỆ HUẤN LUYỆN VIÊN (COACH PORTAL)
    # =============================================================
    add_heading_3(doc, "4.2.4. Phân hệ Huấn luyện viên (Coach Portal)")

    add_standard_ipo(
        "MOD-03-03", "Xác nhận hoàn thành ca dạy đứng lớp (HLV Cơ hữu)", "Phân hệ HLV", "Cao",
        "Huấn luyện viên Cơ hữu (In-house Coach)", "Quyền xác nhận hoàn thành buổi học đào tạo lớp K12 tại Sân 4.",
        "Mã lịch dạy (MaLichDay), Mã lớp đào tạo K12, Số lượng học viên có mặt thực tế, Đánh giá chuyên môn buổi học.",
        "1. HLV cơ hữu đăng nhập Portal HLV trên điện thoại sau khi kết thúc buổi dạy tại Sân 4.\n2. Chọn buổi dạy tương ứng trong ngày trên lịch biểu đào tạo.\n3. Nhập số lượng học viên tham gia và bấm nút 'Xác nhận hoàn thành buổi dạy'.\n4. Hệ thống kiểm tra thời gian thực tế (chỉ cho phép xác nhận sau khi giờ kết thúc buổi dạy đã trôi qua).\n5. Tự động ghi nhận +300.000đ thù lao đứng lớp vào bảng công tháng của HLV.",
        "1. HLV chỉ được phép xác nhận hoàn thành trong vòng 12 giờ sau khi buổi dạy kết thúc.\n2. Không được xác nhận trước giờ buổi dạy diễn ra (chống gian lận chấm công).",
        "1. Kiểm tra thời điểm hiện tại >= Giờ kết thúc buổi dạy.\n2. Kiểm tra trạng thái buổi dạy chưa từng được xác nhận trước đó.",
        "1. HLV cố tình bấm xác nhận trước giờ học: Hệ thống chặn và báo lỗi 'Buổi học chưa kết thúc'.\n2. Quá hạn 12 giờ xác nhận: HLV phải liên hệ Quản lý cơ sở để giải trình và xác nhận thủ công.",
        "Buổi dạy chuyển trạng thái 'ĐÃ HOÀN THÀNH'; số tiền thù lao +300.000đ được cộng vào bảng công tháng.",
        "Cập nhật trường TrangThaiHoanThanh = TRUE, ThoiGianXacNhan trong bảng LichDayHLV và bảng BangCongThuLao.",
        "Ghi log xác nhận ca dạy HLV vào NhatKyHeThong.",
        "HLV kết thúc ca dạy → Bấm xác nhận trên app → Kiểm tra điều kiện thời gian → Cập nhật LichDayHLV & BangCongThuLao → Ghi log → Thông báo.",
        "Đọc: LichDayHLV, LopDaoTaoK12. Ghi: NhatKyHeThong. Cập nhật: LichDayHLV, BangCongThuLao.",
        "Đảm bảo minh bạch và tự động hóa 100% công tác tính thù lao giảng dạy cho huấn luyện viên."
    )

    add_standard_ipo(
        "MOD-03-06", "Báo hủy lịch dạy trước 24 giờ không phạt (HLV B2B)", "Phân hệ HLV", "Cao",
        "Huấn luyện viên Tự do B2B (Freelance Coach)", "Quyền báo hủy lịch thuê sân cố định theo hợp đồng định kỳ.",
        "Mã hợp đồng B2B (MaHopDong), Mã slot thuê cần hủy trên Sân 4, Ngày hủy, Giờ bắt đầu, Lý do hủy buổi dạy.",
        "1. HLV B2B đăng nhập Portal HLV, chọn khung giờ định kỳ muốn báo nghỉ.\n2. Bấm 'Yêu cầu hủy lịch ca dạy' và chọn lý do (học viên bận, thời tiết, việc cá nhân).\n3. Hệ thống tính toán khoảng cách thời gian giữa thời điểm hiện tại và giờ bắt đầu ca dạy (delta_hours).\n4. Nếu delta_hours >= 24 giờ, hệ thống chấp thuận hủy hợp lệ: không phạt tiền cọc, tự động hoàn trả tiền giờ thuê vào hạn mức hợp đồng.\n5. Tự động chuyển trạng thái slot tương ứng trên Sân 4 thành 'RẢNH' và đưa lên hệ thống Online để mở bán lại cho khách vãng lai.",
        "1. Thời gian báo hủy phải trước giờ bắt đầu thi đấu tối thiểu 24 giờ để đủ điều kiện không phạt.\n2. Slot sân sau khi hủy phải lập tức được giải phóng để tối ưu công suất khai thác của cơ sở.",
        "1. Kiểm tra delta_hours >= 24.0 giờ chính xác theo đồng hồ máy chủ.\n2. Kiểm tra slot thuê thuộc quyền sở hữu của HLV đang thao tác.",
        "1. HLV báo hủy khi thời gian còn lại < 24 giờ: Hệ thống cảnh báo chính sách phạt 100% tiền sân ca đó và trừ vào tiền cọc hợp đồng nếu vẫn tiếp tục hủy.",
        "Lịch thuê được hủy thành công; slot Sân 4 chuyển sang màu Xanh (Trống) trên sơ đồ trực tuyến.",
        "Cập nhật trạng thái slot trong bảng KhungGioDatSan; cập nhật hạn mức trong HopDongB2B.",
        "Ghi log HLV B2B hủy lịch dạy trước 24h vào NhatKyHeThong.",
        "HLV gửi yêu cầu hủy → Kiểm tra điều kiện >= 24h → Cập nhật HopDongB2B → Giải phóng slot Sân 4 → Mở bán Online → Ghi log.",
        "Đọc: HopDongB2B, KhungGioDatSan. Ghi: NhatKyHeThong. Cập nhật: KhungGioDatSan, HopDongB2B.",
        "Giải quyết triệt để tình trạng lãng phí sân bãi khi HLV đối tác bận việc đột xuất."
    )

    # =============================================================
    # 4.2.5 PHÂN HỆ LỄ TÂN / TIẾP TÂN QUẦY
    # =============================================================
    add_heading_3(doc, "4.2.5. Phân hệ Lễ tân / Vận hành quầy")

    add_standard_ipo(
        "MOD-05-03", "Quét mã QR Check-in đón khách vào sân", "Phân hệ Tiếp tân", "Cao",
        "Nhân viên lễ tân trực ca (Front Desk Staff)", "Tài khoản nhân viên đang trong ca làm việc hợp lệ.",
        "Chuỗi mã vé điện tử qr_checkin_code (8 ký tự ngẫu nhiên mã hóa) quét từ đầu đọc mã vạch hoặc camera quầy.",
        "1. Khách hàng đưa mã QR trên vé điện tử (nhận qua tin nhắn Zalo/SMS).\n2. Nhân viên hướng mã QR vào đầu đọc mã vạch tại quầy tiếp tân.\n3. Hệ thống tiếp nhận chuỗi ký tự và tìm kiếm đơn đặt trong bảng DonDatSan.\n4. Kiểm tra tính hợp lệ: Trạng thái đơn phải là 'CONFIRMED' và khung giờ chơi phải trùng khớp với thời điểm hiện tại (cho phép check-in sớm tối đa 15 phút).\n5. Cập nhật trạng thái đơn sang 'CHECKED_IN' và tự động gửi tín hiệu đóng rơ-le bật đèn chiếu sáng sân.",
        "1. Mỗi mã QR vé điện tử chỉ được quét check-in hợp lệ đúng 01 lần duy nhất để chống gian lận chia sẻ vé.\n2. Tự động từ chối check-in nếu vé đã hết hạn hoặc sai ngày thi đấu.",
        "1. Kiểm tra mã QR tồn tại trong hệ thống.\n2. Kiểm tra trạng thái đơn đặt bằng 'CONFIRMED'.",
        "1. Quét vé sai giờ hoặc sai ngày: Hệ thống cảnh báo âm thanh bíp dài và hiển thị thông báo 'Vé chưa đến giờ chơi' hoặc 'Vé đã quá hạn'.\n2. Vé đã check-in trước đó: Cảnh báo 'Vé đã được sử dụng lúc HH:MM'.",
        "Màn hình quầy hiển thị 'Check-in thành công: Sân X - Khách: Nguyễn Văn A'; hệ thống đèn sân bật sáng.",
        "Cập nhật trường TrangThai = 'CHECKED_IN', ThoiGianCheckIn = NOW() trong bảng DonDatSan và bảng SanBong.",
        "Ghi log check-in vé QR thành công vào NhatKyHeThong.",
        "Máy quét đọc QR → Tìm kiếm DonDatSan → Kiểm tra hợp lệ khung giờ → Cập nhật CHECKED_IN → Đóng rơ-le đèn sân → Ghi log.",
        "Đọc: DonDatSan, SanBong. Ghi: NhatKyHeThong. Cập nhật: DonDatSan, SanBong.",
        "Tốc độ xác thực check-in dưới 2 giây giúp giải tỏa ùn tắc khách tại quầy lễ tân giờ cao điểm."
    )

    add_standard_ipo(
        "MOD-05-06", "Khóa sân khẩn cấp 30 giây (First Responder)", "Phân hệ Tiếp tân", "Cực cao",
        "Nhân viên lễ tân / Trực ca", "Nhân viên ca trực có ca làm việc đang mở.",
        "Mã sân gặp sự cố (Sân 1, 2, 3 hoặc 4), Loại sự cố (Rách lưới thi đấu, Ngập nước mưa dột, Chập hệ thống đèn LED, Hỏng thảm mặt sân), Ảnh chụp hiện trường bắt buộc.",
        "1. Khi phát hiện sự cố đe dọa an toàn người chơi, nhân viên bấm nút 'KHÓA SÂN KHẨN CẤP' trên Live Court Dashboard.\n2. Hệ thống bật camera thiết bị/điện thoại yêu cầu chụp ảnh hiện trường trực tiếp (không cho chọn ảnh cũ trong thư viện).\n3. Nhân viên chọn loại sự cố và nhấn 'Xác nhận khóa sân tức thời'.\n4. Trong vòng dưới 30 giây, hệ thống chuyển trạng thái Sân sang 'EMERGENCY_LOCKED', lập tức khóa toàn bộ các slot trống của sân trên web Online.\n5. Tự động gửi thông báo đẩy khẩn cấp kèm ảnh hiện trường tới điện thoại của Quản lý cơ sở.\n6. Kích hoạt kịch bản điều phối khách bị ảnh hưởng (chuyển sang Bước đổi sân hoặc đền bù voucher).",
        "1. Nhân viên ca trực chỉ có quyền khóa sân khẩn cấp tạm thời (tối đa 2 giờ), TUYỆT ĐỐI KHÔNG CÓ QUYỀN tự ý mở lại sân (chống lạm quyền khóa sân ảo).\n2. Bắt buộc phải có ảnh chụp hiện trường để phục vụ kiểm toán chéo qua hệ thống camera an ninh.",
        "1. Kiểm tra ảnh chụp hiện trường không được để trống.\n2. Kiểm tra sân đang ở trạng thái hoạt động bình thường trước khi khóa.",
        "1. Cố tình gửi lệnh khóa mà không có ảnh hiện trường: Hệ thống từ chối thực thi và yêu cầu chụp ảnh.\n2. Lỗi mạng: Lưu lệnh khóa cục bộ và đồng bộ ngay khi có kết nối.",
        "Sân lập tức chuyển sang màu Vàng (Bảo trì) trên toàn bộ hệ thống; thông báo khẩn gửi tới Quản lý cơ sở.",
        "Tạo bản ghi mới trong bảng SuCoSan; cập nhật trường TrangThai = 'MAINTENANCE' trong bảng SanBong.",
        "Ghi log khóa sân khẩn cấp First Responder vào NhatKyHeThong.",
        "Nhân viên bấm khóa 30s + chụp ảnh → INSERT SuCoSan → UPDATE SanBong = 'MAINTENANCE' → Đồng bộ WebSocket chặn đặt mới → Gửi Notification Quản lý.",
        "Đọc: SanBong. Ghi: SuCoSan, NhatKyHeThong. Cập nhật: SanBong.",
        "Cơ chế First Responder độc bản bảo vệ an toàn tính mạng và trải nghiệm của người chơi thể thao."
    )

    # =============================================================
    # 4.2.6 PHÂN HỆ THU NGÂN / BÁN HÀNG POS
    # =============================================================
    add_heading_3(doc, "4.2.6. Phân hệ Thu ngân / Bán hàng POS")

    add_standard_ipo(
        "MOD-07-01", "Bán hàng POS theo giỏ đơn & In bill nhiệt 80mm", "Phân hệ Thu ngân", "Cao",
        "Nhân viên thu ngân trực ca (Cashier)", "Tài khoản thu ngân có ca làm việc đang mở.",
        "Danh sách sản phẩm chọn vào giỏ: Nước khoáng Lavie, nước điện giải Revive/Pocari, bóng Franklin X-40, thuê vợt Carbon Joola T700; Số lượng từng món; Phương thức thanh toán (Tiền mặt / Quét VietQR / Ví hội viên).",
        "1. Thu ngân bấm chọn các mặt hàng hoặc quét mã vạch sản phẩm trên màn hình cảm ứng POS.\n2. Hệ thống thêm các món vào giỏ hàng, tự động tính tổng tiền hàng dựa trên giá niêm yết trong bảng HangHoaDichVu.\n3. Nếu khách có thẻ hội viên, áp dụng mức chiết khấu giảm giá theo hạng thẻ.\n4. Thu ngân chọn phương thức thanh toán và bấm 'Thanh toán & In hóa đơn'.\n5. Hệ thống ghi nhận đơn bán hàng, gửi lệnh in tới máy in nhiệt khổ 80mm và tự động trừ số lượng tồn kho.",
        "1. Không cho phép bán vượt quá số lượng hàng thực tế còn tồn trong kho (tránh âm kho).\n2. Mọi hóa đơn in ra phải có mã đơn hàng duy nhất và thời gian in chính xác đến từng giây.",
        "1. Kiểm tra tồn kho khả dụng của từng sản phẩm trong giỏ hàng >= số lượng khách mua.\n2. Kiểm tra tổng số tiền thanh toán không được âm.",
        "1. Mặt hàng đã hết tồn kho: Hệ thống cảnh báo pop-up 'Sản phẩm X đã hết hàng' và ngăn thanh toán dòng đó.\n2. Máy in nhiệt kẹt giấy/mất kết nối: Cho phép in lại hóa đơn từ lịch sử sau khi khắc phục.",
        "Hóa đơn nhiệt 80mm được in ra bàn giao cho khách; số lượng tồn kho của các mặt hàng được trừ tự động.",
        "Thêm bản ghi vào HoaDonPOS, ChiTietHoaDonPOS; cập nhật giảm trường SoLuongTonKho trong HangHoaDichVu.",
        "Ghi log giao dịch bán lẻ POS vào NhatKyHeThong.",
        "Thu ngân chọn món → Kiểm tra tồn kho → Tính tiền → Thu tiền → Ghi HoaDonPOS → Trừ kho HangHoaDichVu → In bill nhiệt → Ghi log.",
        "Đọc: HangHoaDichVu, TheHoiVien. Ghi: HoaDonPOS, ChiTietHoaDonPOS, NhatKyHeThong. Cập nhật: HangHoaDichVu.",
        "Tích hợp bán hàng tiện ích ngay tại sân giúp gia tăng 25% doanh thu dịch vụ cho cơ sở 50B Nguyễn Du."
    )

    add_standard_ipo(
        "MOD-07-07", "Đóng ca trực & Kiểm đếm tiền két bàn giao", "Phân hệ Thu ngân", "Cao",
        "Nhân viên thu ngân trực ca (Cashier)", "Thu ngân chuẩn bị kết thúc ca làm việc được phân công.",
        "Mã ca trực (MaCa), Số tiền mặt kiểm đếm thực tế có trong két tại thời điểm đóng ca, Ghi chú giải trình chênh lệch (nếu có).",
        "1. Khi hết giờ ca trực, thu ngân dừng tiếp nhận đơn mới và mở chức năng 'Đóng ca trực'.\n2. Hệ thống tự động tổng kết toàn bộ doanh thu phát sinh trong ca: Doanh thu tiền mặt, Doanh thu chuyển khoản VietQR, Doanh thu nạp ví.\n3. Tính toán số tiền mặt dự kiến phải có trong két = Tiền mặt đầu ca + Tiền mặt thu trong ca - Tiền chi hoàn trả.\n4. Thu ngân đếm số tiền mặt thực tế trong két và nhập vào hệ thống.\n5. Hệ thống tự động tính chênh lệch: ChenhLech = TienMatThucTe - TienMatDuKien; hiển thị kết quả đối soát và in biên bản bàn giao ca.",
        "1. Số tiền mặt thực nộp bắt buộc phải được kiểm đếm chính xác từng mệnh giá tiền.\n2. Thu ngân phải giải trình rõ ràng nếu có phát sinh chênh lệch thừa hoặc thiếu tiền két.",
        "1. Kiểm tra tiền mặt thực tế nhập vào phải là số dương lớn hơn hoặc bằng 0.\n2. Kiểm tra tất cả hóa đơn tạm trong ca đã được thanh toán hoặc hủy trước khi đóng ca.",
        "1. Vẫn còn hóa đơn đang mở chưa thanh toán: Hệ thống yêu cầu xử lý dứt điểm đơn hàng trước khi cho phép đóng ca.",
        "Biên bản bàn giao ca trực được in ra có đầy đủ số liệu tài chính; ca làm việc chuyển sang trạng thái chờ Quản lý duyệt.",
        "Cập nhật trường TienMatCuoiCa, TienMatDuKien, ChenhLech, GioDongCa, TrangThai = 'CHO_DUYET' trong bảng CaLamViec.",
        "Ghi log đóng ca và kết quỹ tiền mặt vào NhatKyHeThong.",
        "Thu ngân đếm tiền két → Nhập tiền thực tế → Hệ thống đối chiếu doanh thu ca → Tính chênh lệch → In biên bản bàn giao → Ghi log.",
        "Đọc: CaLamViec, HoaDonPOS, DonDatSan. Ghi: ChenhLechQuy, NhatKyHeThong. Cập nhật: CaLamViec.",
        "Minh bạch hóa dòng tiền mặt tại quầy, triệt tiêu nguy cơ thất thoát doanh thu giữa các ca trực."
    )

    # =============================================================
    # 4.2.7 PHÂN HỆ KHÁCH HÀNG (CUSTOMER PORTAL)
    # =============================================================
    add_heading_3(doc, "4.2.7. Phân hệ Khách hàng (Customer Portal)")

    add_standard_ipo(
        "MOD-01-03", "Đặt sân nhanh vãng lai (Guest Checkout OTP)", "Phân hệ Khách hàng", "Bắt buộc",
        "Khách hàng vãng lai (Guest)", "Mọi người dùng truy cập website không cần đăng nhập tài khoản.",
        "Mã sân chọn (Sân 1, Sân 2, Sân 3), Ngày thi đấu, Khung giờ chơi (block 30p-2h), Họ tên người đặt, Số điện thoại nhận vé.",
        "1. Khách hàng truy cập trang chủ, xem timeline ma trận 30 phút và chọn các slot trống mong muốn.\n2. Khách nhập Họ tên và Số điện thoại cá nhân tại biểu mẫu đặt nhanh.\n3. Khách nhấn 'Nhận mã xác thực OTP', hệ thống tự động gửi mã OTP 4 số ngẫu nhiên qua tin nhắn Zalo ZNS / SMS.\n4. Khách nhập đúng mã OTP, hệ thống xác thực số điện thoại chính chủ thành công.\n5. Chuyển sang bước Khóa giữ slot tạm thời 5 phút và xuất mã VietQR thanh toán.",
        "1. Không bắt buộc khách hàng tạo tài khoản mật khẩu rườm rà nhằm tối ưu hóa tối đa tỷ lệ chuyển đổi đơn hàng.\n2. Số điện thoại bắt buộc phải được xác thực qua mã OTP để ngăn chặn hành vi spam đặt chỗ ảo phá hoại sân.",
        "1. Kiểm tra tính hợp lệ của định dạng số điện thoại Việt Nam.\n2. Kiểm tra mã OTP nhập vào phải khớp và còn trong thời hạn hiệu lực 2 phút.",
        "1. Khách nhập sai mã OTP quá 3 lần: Vô hiệu hóa phiên đặt và yêu cầu đợi 5 phút sau mới được gửi lại mã mới.\n2. Khung giờ vừa chọn đã bị người khác đặt trước: Cảnh báo slot không còn trống và đề xuất khung giờ gần nhất.",
        "Xác thực thông tin khách thành công; chuyển sang giao diện thanh toán đơn hàng VietQR.",
        "Tạo bản ghi khách hàng tạm thời trong bảng KhachHang (LoaiKhach = 'GUEST').",
        "Ghi log gửi và xác thực mã OTP vào NhatKyHeThong.",
        "Khách chọn slot & nhập SĐT → Gửi OTP Zalo ZNS → Khách nhập OTP → Hệ thống verify → Khởi tạo phiên thanh toán → Ghi log.",
        "Đọc: KhachHang, SanBong, KhungGioDatSan. Ghi: KhachHang, NhatKyHeThong. Cập nhật: Không.",
        "Tính năng đột phá giúp sân 50B Nguyễn Du tăng trưởng 35% lượng đặt sân từ khách chơi phong trào mới."
    )

    add_standard_ipo(
        "MOD-01-04", "Khóa giữ slot tạm thời 5 phút (Redis Lock)", "Phân hệ Khách hàng", "Bắt buộc",
        "Hệ thống tự động điều phối", "Khách hàng hoàn tất bước xác thực thông tin và bấm tiến hành thanh toán.",
        "Mã sân (MaSan), Ngày chơi, Giờ bắt đầu, Giờ kết thúc, Mã khách hàng.",
        "1. Khi khách bấm nút 'Thanh toán đơn hàng', hệ thống kiểm tra tính khả dụng của các slot đã chọn trong CSDL.\n2. Nếu các slot vẫn trống, hệ thống kích hoạt cơ chế khóa phân tán Redis Lock / Database Transaction Lock trong 300 giây (5 phút).\n3. Tạo bản ghi đơn đặt trong bảng DonDatSan với trạng thái TrangThai = 'HOLDING'.\n4. Lập tức đổi màu các slot tương ứng trên sơ đồ timeline thành màu Vàng (Đang giữ chỗ) đối với toàn bộ người dùng khác.\n5. Kích hoạt đồng hồ đếm ngược 300 giây trên màn hình khách hàng.\n6. Nếu sau 5 phút khách không hoàn tất thanh toán, hệ thống tự động giải phóng khóa và trả slot về trạng thái RẢNH.",
        "1. Khóa tạm thời có thời hạn tối đa đúng 300 giây để đảm bảo công bằng cho những người chơi khác đang chờ đặt sân.\n2. Áp dụng ràng buộc Composite Index (MaSan, NgayChoi, GioBatDau) tầng CSDL để triệt tiêu 100% tình trạng Race Condition.",
        "1. Kiểm tra trạng thái hiện tại của slot phải là 'TRỐNG' trước khi cấp quyền giữ chỗ.\n2. Kiểm tra tính toàn vẹn của giao dịch đồng thời.",
        "1. Có 2 khách cùng bấm thanh toán 1 slot trong cùng một phần trăm giây: Người gửi lệnh tới trước mili-giây được giữ chỗ; người đến sau nhận thông báo 'Khung giờ vừa được người khác giữ chỗ, vui lòng chọn giờ khác'.",
        "Đơn đặt sân được khởi tạo ở trạng thái 'HOLDING'; màn hình hiển thị đồng hồ đếm ngược 300s và mã VietQR.",
        "Thêm mới bản ghi vào bảng DonDatSan (TrangThai = 'HOLDING') và KhungGioDatSan.",
        "Ghi log kích hoạt khóa giữ slot tạm thời vào NhatKyHeThong.",
        "Khách bấm thanh toán → Kiểm tra slot rảnh → Khởi tạo Redis Lock 300s → INSERT DonDatSan (HOLDING) → Đồng bộ WebSocket đổi màu slot → Render mã VietQR.",
        "Đọc: SanBong, KhungGioDatSan. Ghi: DonDatSan, KhungGioDatSan, NhatKyHeThong. Cập nhật: KhungGioDatSan.",
        "Cơ chế chống nghẽn và chống tranh chấp sân cốt lõi, bảo vệ uy tín vận hành của cơ sở 50B Nguyễn Du."
    )

    add_standard_ipo(
        "MOD-01-05", "Thanh toán tự động VietQR Pro Webhook (Khớp tiền 3s)", "Phân hệ Khách hàng", "Bắt buộc",
        "Khách hàng & Cổng thanh toán VietQR Pro", "Đơn đặt sân đang trong trạng thái khóa giữ chỗ 'HOLDING' còn hiệu lực thời gian.",
        "Mã đơn hàng (MaDonDat), Số tiền thanh toán (TongTien), Dữ liệu Webhook IPN từ ngân hàng (Mã giao dịch, Số tiền thực nhận, Nội dung chuyển khoản).",
        "1. Hệ thống tạo mã QR động theo chuẩn VietQR NAPAS có gắn sẵn số tài khoản ngân hàng cơ sở 50B Nguyễn Du, số tiền chính xác và nội dung chuyển khoản mã hóa.\n2. Khách mở ứng dụng ngân hàng bất kỳ (Vietcombank, MB, Techcombank) quét mã QR và xác nhận chuyển tiền.\n3. Ngân hàng xử lý biến động số dư và bắn tín hiệu Webhook (IPN) tự động tới máy chủ hệ thống trong vòng dưới 3 giây.\n4. Hệ thống kiểm tra chữ ký số HMAC-SHA256 của Webhook để xác thực nguồn tin cậy.\n5. Trích xuất mã đơn hàng trong nội dung chuyển tiền, đối chiếu số tiền nhận được >= TongTien.\n6. Cập nhật trạng thái đơn sang 'CONFIRMED', tự động sinh mã vé QR 8 ký tự và kích hoạt vé điện tử.",
        "1. Nội dung chuyển khoản phải chứa chính xác mã đơn hàng để thuật toán tự động khớp tiền không nhầm lẫn.\n2. Webhook phải được xác thực chữ ký bảo mật HMAC chống giả mạo thông báo thanh toán.",
        "1. Kiểm tra số tiền ngân hàng báo về phải lớn hơn hoặc bằng tổng tiền đơn hàng.\n2. Kiểm tra đơn hàng vẫn đang trong thời hạn giữ chỗ 300s.",
        "1. Khách chuyển thiếu tiền: Hệ thống ghi nhận trạng thái thanh toán một phần và gửi cảnh báo chuyển nốt phần còn lại.\n2. Khách chuyển tiền khi slot đã hết hạn 5 phút: Hệ thống tự động chuyển số tiền vào số dư ví của khách hoặc thông báo nhân viên quầy xử lý hoàn tiền.",
        "Đơn đặt sân chuyển sang trạng thái 'CONFIRMED' (ĐÃ XÁC NHẬN); vé điện tử QR được kích hoạt thành công.",
        "Cập nhật trường TrangThai = 'CONFIRMED', MaGiaoDichNH trong bảng DonDatSan và VeDienTuQR.",
        "Ghi log xác nhận thanh toán tự động VietQR Webhook thành công vào NhatKyHeThong.",
        "Khách quét VietQR → Ngân hàng xử lý → Bắn Webhook IPN → Verify chữ ký HMAC → Khớp mã đơn → UPDATE DonDatSan = CONFIRMED → Kích hoạt vé QR → Ghi log.",
        "Đọc: DonDatSan. Ghi: GiaoDichNganHang, VeDienTuQR, NhatKyHeThong. Cập nhật: DonDatSan, KhungGioDatSan.",
        "Tự động hóa hoàn toàn 100% dòng tiền thanh toán trực tuyến, vận hành 24/7 không cần nhân viên kế toán túc trực."
    )

    add_standard_ipo(
        "MOD-01-08", "Tự hủy / Đổi lịch trước 12 giờ hoàn tiền ví (Member)", "Phân hệ Khách hàng", "Quan trọng",
        "Khách hàng thành viên (Member)", "Tài khoản thành viên đã đăng nhập và sở hữu đơn đặt sân ở trạng thái 'CONFIRMED'.",
        "Mã đơn đặt sân (MaDonDat), Lý do hủy hoặc Khung giờ mới muốn đổi sang, Xác nhận từ khách hàng.",
        "1. Khách thành viên truy cập mục Lịch sử đặt sân trên trang cá nhân.\n2. Chọn đơn đặt sân muốn hủy/đổi và bấm 'Yêu cầu hủy / Đổi lịch'.\n3. Hệ thống tính toán khoảng cách thời gian giữa thời điểm hiện tại và giờ bắt đầu trận đấu (delta_hours).\n4. Nếu delta_hours >= 12 giờ, hệ thống chấp thuận yêu cầu hợp lệ theo chính sách: Hủy lịch hoàn 100% số tiền vào số dư ví nội bộ (TheHoiVien); Hủy từ 12-24h hoàn 70% ví.\n5. Cập nhật trạng thái đơn sang 'CANCELLED' và giải phóng ngay lập tức các slot trên sân để mở bán lại.",
        "1. Khách hàng chỉ được tự hủy lịch trước giờ thi đấu tối thiểu 12 tiếng để đảm bảo cơ sở có thời gian mở bán lại cho người khác.\n2. Tiền hoàn được cộng trực tiếp vào ví số dư nội bộ để sử dụng cho các lần đặt sân tiếp theo, không rút về tiền mặt.",
        "1. Kiểm tra delta_hours >= 12.0 giờ.\n2. Kiểm tra tài khoản đang thao tác đúng là chủ sở hữu của đơn đặt sân.",
        "1. Khách hủy sát giờ (< 12 giờ): Hệ thống cảnh báo chính sách phạt 100% tiền sân (No-show), không hoàn lại tiền.",
        "Đơn đặt sân được hủy thành công; số tiền hoàn được cộng ngay lập tức vào số dư ví hội viên.",
        "Cập nhật trường TrangThai = 'CANCELLED' trong bảng DonDatSan; cập nhật tăng trường SoDuViNoiBo trong TheHoiVien.",
        "Ghi log khách tự hủy lịch thi đấu hoàn tiền ví vào NhatKyHeThong.",
        "Khách gửi yêu cầu hủy → Kiểm tra điều kiện >= 12h → UPDATE DonDatSan = CANCELLED → Cộng tiền ví TheHoiVien → Giải phóng slot sân → Ghi log.",
        "Đọc: DonDatSan, TheHoiVien. Ghi: NhatKyHeThong. Cập nhật: DonDatSan, TheHoiVien, KhungGioDatSan.",
        "Chính sách nhân văn và linh hoạt giúp gia tăng sự gắn kết và lòng trung thành của cộng đồng người chơi Pickleball."
    )

    # =============================================================
    # 4.2.8 PHÂN HỆ KẾ TOÁN & TÀI CHÍNH
    # =============================================================
    add_heading_3(doc, "4.2.8. Phân hệ Kế toán & Tài chính")

    add_standard_ipo(
        "MOD-08-02", "Đối soát giao dịch VietQR Webhook với sao kê ngân hàng", "Phân hệ Kế toán", "Cao",
        "Kế toán cơ sở (Accountant)", "Quyền kế toán đối soát tài chính và giao dịch ngân hàng.",
        "Khoảng ngày đối soát, Tệp sao kê ngân hàng (Excel/CSV xuất từ Internet Banking Vietcombank/MB), Danh sách giao dịch VietQR Webhook trên hệ thống.",
        "1. Kế toán tải tệp sao kê ngân hàng chính thức lên hệ thống đối soát.\n2. Hệ thống tự động trích xuất các dòng giao dịch tiền vào, nhận diện mã tham chiếu và số tiền.\n3. Chạy thuật toán đối soát tự động 3 chiều: So khớp Mã giao dịch ngân hàng, Số tiền và Thời gian giữa tệp sao kê và bảng GiaoDichNganHang.\n4. Đánh dấu các giao dịch khớp hoàn toàn (Màu Xanh - 100% Matched).\n5. Liệt kê các giao dịch sai lệch hoặc có trong sao kê nhưng chưa có trong hệ thống (Màu Đỏ - Unmatched) để kế toán xử lý thủ công.",
        "1. Mọi sai lệch tài chính giữa ngân hàng và phần mềm phải được xác minh và xử lý dứt điểm trước khi chốt sổ kỳ kế toán.\n2. Nghiêm cấm xóa hoặc sửa đổi lịch sử giao dịch gốc đã ghi nhận từ Webhook.",
        "1. Kiểm tra định dạng tệp sao kê ngân hàng hợp lệ.\n2. Kiểm tra tổng số tiền trên tệp sao kê khớp với tổng phát sinh có trên tài khoản.",
        "1. Giao dịch bị lệch tiền (khách chuyển thiếu hoặc thừa): Hệ thống gắn cờ 'Cần xử lý chênh lệch' để kế toán liên hệ khách.",
        "Báo cáo đối soát giao dịch ngân hàng hiển thị chi tiết tỷ lệ khớp lệnh (thường đạt 99.8%) và danh sách lệch.",
        "Cập nhật trường TrangThaiKhop = TRUE trong bảng GiaoDichNganHang.",
        "Ghi log thực hiện đối soát giao dịch ngân hàng vào NhatKyHeThong.",
        "Kế toán tải sao kê → Hệ thống đối chiếu tự động 3 chiều → Đánh dấu khớp lệnh → Xuất báo cáo chênh lệch → Ghi log.",
        "Đọc: GiaoDichNganHang, DonDatSan, HoaDonPOS. Ghi: NhatKyHeThong. Cập nhật: GiaoDichNganHang.",
        "Đảm bảo an toàn tài chính tuyệt đối, chống thất thoát doanh thu từ các cổng thanh toán trực tuyến."
    )

    # Chèn các hình ảnh sơ đồ quy trình con
    add_image_with_caption(doc, os.path.join(OUTPUT_DIR, "diagram_workflow_booking.png"), 
                           "Hình 4.1: Luồng xử lý chi tiết quy trình Đặt sân và Thanh toán VietQR động")

    add_image_with_caption(doc, os.path.join(OUTPUT_DIR, "diagram_workflow_incident.png"), 
                           "Hình 4.2: Quy trình xử lý sự cố sân khẩn cấp và cơ chế tự động bồi thường Voucher")

    add_image_with_caption(doc, os.path.join(OUTPUT_DIR, "diagram_workflow_pos_coach.png"), 
                           "Hình 4.3: Luồng bán hàng POS tại quầy và quy trình điều phối Huấn luyện viên Sân 4")

    print("[OK] Hoan thanh Section 4: Cay phan ra chuc nang & Tap hop cac Bang dac ta IPO chi tiet.")
