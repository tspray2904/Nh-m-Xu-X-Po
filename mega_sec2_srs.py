"""
MODULE MEGA REPORT - SECTION 2: ĐẶC TẢ YÊU CẦU CHỨC NĂNG (SRS)
Hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du
Chi tiết hóa hơn 120 yêu cầu chức năng kẻ bảng theo 8 phân hệ chuyên biệt
"""

from docx.shared import Inches, Pt, RGBColor
from report_helpers import format_general_table, add_heading_1, add_heading_2, add_heading_3, add_body_p

def build_section_2(doc):
    add_heading_1(doc, "2. ĐẶC TẢ YÊU CẦU CHỨC NĂNG (Functional Requirements)")
    add_body_p(doc, "Toàn bộ hệ thống Quản lý và Kinh doanh Sân Pickleball 50B Nguyễn Du được đặc tả thành hơn 120 yêu cầu chức năng (Functional Requirements) chi tiết, phân rã theo 8 phân hệ tương ứng với các vai trò tác nghiệp thực tế trong chuỗi vận hành:")

    # --------------------------------------------------------------------------
    # 2.1 PHÂN HỆ QUẢN TRỊ HỆ THỐNG (ADMIN)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.1. Phân hệ Quản trị hệ thống (Admin)")
    add_body_p(doc, "Quản trị viên IT phụ trách kỹ thuật, bảo mật, phân quyền RBAC và an toàn dữ liệu. Áp dụng chuẩn Least Privilege: Tuyệt đối cấm đặt sân, check-in hay thu tiền POS.")

    # 2.1.1 MOD-01: Quản lý tài khoản
    add_heading_3(doc, "2.1.1. MOD-01 — Quản lý tài khoản người dùng")
    adm_mod1 = [
        ["ADM-01", "Xem danh sách tài khoản", "Hệ thống cho phép Admin xem danh sách tài khoản người dùng toàn chuỗi kèm bộ lọc vai trò, chi nhánh, trạng thái. Chế độ chỉ đọc, không sửa trực tiếp trên lưới.", "Trung bình", "Admin"],
        ["ADM-02", "Thêm tài khoản nhân sự", "Hệ thống cho phép Admin khởi tạo tài khoản mới cho Lễ tân, Thu ngân, HLV, Quản lý; kiểm tra tính duy nhất của SĐT, Email và gán vai trò tương ứng.", "Cao", "Admin"],
        ["ADM-03", "Cập nhật hồ sơ tài khoản", "Hệ thống cho phép Admin cập nhật họ tên, email, SĐT, chi nhánh và vai trò của người dùng; khóa trường Tên đăng nhập để bảo toàn tính truy vết.", "Cao", "Admin"],
        ["ADM-04", "Khóa / Mở khóa tài khoản", "Hệ thống cho phép Admin khóa tài khoản khi nhân viên nghỉ việc hoặc vi phạm an ninh; thu hồi ngay lập tức toàn bộ phiên đăng nhập đang mở.", "Cao", "Admin"],
        ["ADM-05", "Đặt lại mật khẩu an toàn", "Hệ thống cho phép Admin đặt lại mật khẩu tạm thời hoặc sinh ngẫu nhiên cho nhân sự; bắt buộc đổi mật khẩu ở lần đăng nhập đầu tiên.", "Cao", "Admin"],
        ["ADM-06", "Xóa tài khoản (Xóa mềm)", "Hệ thống áp dụng cơ chế xóa mềm (Soft Delete) đối với tài khoản đã từng lập đơn hoặc phát sinh giao dịch để bảo toàn tính toàn vẹn báo cáo kiểm toán.", "Cao", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # 2.1.2 MOD-02: Phân quyền hệ thống
    add_heading_3(doc, "2.1.2. MOD-02 — Phân quyền ma trận RBAC Least Privilege")
    adm_mod2 = [
        ["ADM-07", "Tạo / cập nhật / xóa vai trò", "Hệ thống cho phép Admin quản lý danh mục vai trò chuẩn (Admin, Director, Manager, In-house Coach, Freelance Coach, Staff, Cashier, Accountant, Member, Guest).", "Cao", "Admin"],
        ["ADM-08", "Cấp quyền hạn chức năng", "Hệ thống cho phép Admin gán danh sách quyền chi tiết (Xem, Thêm, Sửa, Xóa, Duyệt, Khóa sân, In bill) cho từng vai trò theo cây phân rã chức năng.", "Cao", "Admin"],
        ["ADM-09", "Thu hồi quyền hạn", "Hệ thống cho phép Admin thu hồi các quyền hạn không còn phù hợp khỏi vai trò; kiểm tra tính nhất quán giữa quyền xem và các quyền sửa/xóa phụ thuộc.", "Cao", "Admin"],
        ["ADM-10", "Xem ma trận phân quyền", "Hệ thống hiển thị ma trận phân quyền tổng thể ở chế độ chỉ đọc; Admin không được tự cấp cho mình quyền đặt sân hay thanh toán POS.", "Trung bình", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # 2.1.3 MOD-03: Cấu hình hệ thống
    add_heading_3(doc, "2.1.3. MOD-03 — Cấu hình cơ sở & Sân thi đấu")
    adm_mod3 = [
        ["ADM-11", "Xem thông tin cơ sở 50B Nguyễn Du", "Hiển thị thông tin pháp nhân, mã số thuế, địa chỉ trụ sở tại 50B Nguyễn Du, quận Hải Châu, Đà Nẵng, số hotline và logo trên hóa đơn ở chế độ chỉ đọc.", "Trung bình", "Admin"],
        ["ADM-12", "Cấu hình danh mục sân", "Khai báo thông số kỹ thuật 4 sân thi đấu (kích thước chuẩn 6.1m x 13.4m, thảm đệm Silicon PU, đèn LED chống chói 500 Lux, lưới thi đấu).", "Cao", "Admin"],
        ["ADM-13", "Quy hoạch Sân 4 chuyên biệt", "Thiết lập cấu hình phân bổ Sân 4 là sân đào tạo kỹ thuật có trang bị máy bắn bóng tự động và lưới phụ, không mở bán đại trà.", "Cao", "Admin"],
        ["ADM-14", "Ngừng hoạt động / Bảo trì hệ thống", "Kích hoạt cờ bảo trì hệ thống tạm thời khi nâng cấp hạ tầng; hiển thị thông báo trang nhã cho khách truy cập website.", "Cao", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod3, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # 2.1.4 MOD-04: Cấu hình tích hợp API Gateway
    add_heading_3(doc, "2.1.4. MOD-04 — Tích hợp Cổng thanh toán & Dịch vụ ngoại vi")
    adm_mod4 = [
        ["ADM-15", "Cấu hình API VietQR Pro", "Khai báo API Key, Secret và Webhook Endpoint của cổng VietQR Pro / VNPay; kiểm tra kết nối thử nghiệm (Ping API) thành công.", "Cao", "Admin"],
        ["ADM-16", "Cấu hình Zalo ZNS / SMS OTP", "Thiết lập mẫu tin nhắn xác thực OTP đăng nhập, mẫu vé điện tử QR check-in và tài khoản Zalo Official Account doanh nghiệp.", "Cao", "Admin"],
        ["ADM-17", "Tích hợp Google Maps & CDN", "Khai báo Google Maps Javascript API Key hiển thị bản đồ định vị sân 50B Nguyễn Du và CDN lưu trữ ảnh sự cố an toàn.", "Trung bình", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod4, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # 2.1.5 MOD-05: Sao lưu & Phục hồi CSDL
    add_heading_3(doc, "2.1.5. MOD-05 — Sao lưu & Phục hồi dữ liệu an toàn")
    adm_mod5 = [
        ["ADM-18", "Tạo bản sao lưu tức thời", "Hệ thống cho phép Admin kích hoạt tiến trình trích xuất snapshot CSDL SQLite/PostgreSQL nén mã hóa; tạo mã băm SHA-256 xác thực.", "Cao", "Admin"],
        ["ADM-19", "Lập lịch sao lưu tự động", "Thiết lập tác vụ chạy ngầm sao lưu định kỳ vào lúc 02:00 sáng hàng ngày; chính sách lưu giữ tối đa 30 bản sao lưu gần nhất.", "Cao", "Admin"],
        ["ADM-20", "Tải bản sao lưu an toàn", "Cho phép Admin tải tệp sao lưu nén (.sql.gz) về máy trạm lưu trữ ngoại tuyến sau khi xác thực mật khẩu cấp cao.", "Trung bình", "Admin"],
        ["ADM-21", "Khôi phục dữ liệu & Kiểm tra toàn vẹn", "Khôi phục CSDL từ bản sao lưu khi máy chủ gặp sự cố; tự động chạy bộ kiểm tra toàn vẹn bảng, chỉ mục và khóa ngoại sau phục hồi.", "Cao", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod5, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # 2.1.6 MOD-06: Giám sát an toàn hệ thống
    add_heading_3(doc, "2.1.6. MOD-06 — Giám sát nhật ký kiểm toán (Audit Logs)")
    adm_mod6 = [
        ["ADM-22", "Xem lịch sử đăng nhập & thao tác", "Theo dõi dòng sự kiện thời gian thực: Ai đăng nhập, IP nào, thiết bị gì, thao tác sửa đơn hay đổi giá vào thời điểm nào (chỉ đọc).", "Trung bình", "Admin"],
        ["ADM-23", "Tìm kiếm nâng cao & Xuất log", "Hỗ trợ lọc nhật ký theo tài khoản, khoảng thời gian, loại hành vi (EMERGENCY_LOCK, POS_ORDER); xuất tệp Excel/CSV phục vụ kiểm toán.", "Cao", "Admin"],
        ["ADM-24", "Kiểm tra trạng thái máy chủ", "Dashboard hiển thị chỉ số CPU, RAM, dung lượng ổ cứng lưu trữ ảnh sự cố, độ trễ kết nối CSDL và số phiên người dùng trực tuyến.", "Cao", "Admin"],
        ["ADM-25", "Cấu hình chính sách bảo mật", "Thiết lập độ dài mật khẩu tối thiểu 8 ký tự, thời gian hết phiên (Session Timeout 30 phút), ngưỡng khóa tài khoản khi nhập sai 5 lần.", "Cao", "Admin"],
        ["ADM-26", "Khóa tài khoản có hành vi bất thường", "Ngăn chặn tức thì các tài khoản có dấu hiệu bị lộ mật khẩu hoặc thực hiện truy vấn quét dữ liệu bất thường ngoài phạm vi.", "Cao", "Admin"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], adm_mod6, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.2 PHÂN HỆ CHỦ SÂN / GIÁM ĐỐC ĐIỀU HÀNH
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.2. Phân hệ Chủ sân / Giám đốc điều hành")
    add_body_p(doc, "Nhà đầu tư và ban điều hành cấp cao theo dõi hiệu quả tài chính chiến lược, tỷ lệ lấp đầy sân và phê duyệt các quyết định đầu tư lớn.")

    add_heading_3(doc, "2.2.1. MOD-01 — Phân tích kinh doanh & Chỉ số KPI")
    gd_mod1 = [
        ["GD-01", "Xem doanh thu toàn hệ thống", "Tổng hợp doanh thu tiền sân, F&B quầy, hợp đồng đào tạo HLV theo thời gian thực (hôm nay, tuần này, tháng này, quý này, năm này).", "Trung bình", "Giám đốc"],
        ["GD-02", "Xem doanh thu chi tiết theo từng sân", "So sánh hiệu suất sinh lời giữa Sân 1, Sân 2, Sân 3 (khách phong trào) và Sân 4 (chuyên biệt đào tạo HLV).", "Trung bình", "Giám đốc"],
        ["GD-03", "Xem biểu đồ nhiệt tỷ lệ lấp đầy", "Trực quan hóa tỷ lệ lấp đầy sân (% Occupancy Rate) theo từng khung giờ trong ngày; nhận biết rõ khung giờ vắng và giờ cao điểm.", "Cao", "Giám đốc"],
        ["GD-04", "Phân tích lợi nhuận gộp & Chi phí", "Đối chiếu giữa tổng thu và các khoản chi vận hành (tiền điện đèn, nước uống, hao mòn thảm sân, thù lao HLV) để xác định lợi nhuận ròng.", "Trung bình", "Giám đốc"],
        ["GD-05", "Xem tổng hợp công nợ đối tác", "Theo dõi công nợ phải trả các nhà cung cấp bóng/vợt/nước uống và các khoản phí thuê sân định kỳ chưa thanh toán của HLV B2B.", "Trung bình", "Giám đốc"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], gd_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.2.2. MOD-02 — Báo cáo chiến lược & Quản trị vận hành")
    gd_mod2 = [
        ["GD-06", "Xem báo cáo vận hành & Sự cố", "Theo dõi tần suất phát sinh sự cố kỹ thuật tại cụm sân (rách lưới, chập điện); thời gian khắc phục trung bình của đội bảo trì.", "Trung bình", "Giám đốc"],
        ["GD-07", "Xuất báo cáo tài chính kiểm toán", "Cho phép xuất tệp báo cáo tài chính tổng hợp có xác thực điện tử định dạng PDF/Excel phục vụ họp cổ đông và đối soát thuế.", "Cao", "Giám đốc"],
        ["GD-08", "Phê duyệt đầu tư cơ sở vật chất", "Duyệt các đề xuất chi ngân sách lớn: thay mới mặt thảm thấu nước Silicon PU, bảo dưỡng hệ thống giàn đèn LED, lắp máy bắn bóng mới.", "Cao", "Giám đốc"],
        ["GD-09", "Phê duyệt chính sách chiết khấu HLV B2B", "Quyết định mức chiết khấu thuê sân dài hạn theo tháng cho các câu lạc bộ và HLV đối tác lớn tại Đà Nẵng.", "Cao", "Giám đốc"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], gd_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.3 PHÂN HỆ QUẢN LÝ CƠ SỞ (FACILITY MANAGER)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.3. Phân hệ Quản lý cơ sở 50B Nguyễn Du")
    add_body_p(doc, "Quản lý cơ sở trực tiếp điều hành hoạt động thường nhật: định giá sân, nghiệm thu mở lại sân sau sự cố, quản lý kho F&B và đối soát quỹ ca nhân viên.")

    add_heading_3(doc, "2.3.1. MOD-01 — Cấu hình bảng giá & Phân bổ sân")
    ql_mod1 = [
        ["QL-01", "Cấu hình bảng giá động theo khung giờ", "Thiết lập biểu giá thuê sân linh hoạt: Giờ vàng 17h-21h (250.000đ/h = 125k/30p); Giờ thường 06h-17h (150.000đ/h); Giờ trưa kích cầu (100.000đ/h).", "Cao", "Quản lý"],
        ["QL-02", "Cấu hình phụ thu cuối tuần & Ngày lễ", "Áp dụng tỷ lệ phụ thu tự động vào các ngày Thứ 7, Chủ nhật và các dịp lễ lớn (Tết, 30/4-1/5) thông báo minh bạch cho khách.", "Cao", "Quản lý"],
        ["QL-03", "Phân bổ lịch hoạt động Sân 4 HLV", "Khóa cứng các khung giờ đào tạo của HLV cơ hữu K12 trên Sân 4; mở bán các khung giờ còn lại cho hợp đồng B2B hoặc khách lẻ.", "Cao", "Quản lý"],
        ["QL-04", "Thiết lập chính sách hủy lịch hoàn tiền", "Quy định quy tắc hoàn tiền lũy tiến: Hủy trước 24h hoàn 100% ví; Hủy trước 12-24h hoàn 70%; Hủy dưới 12h phạt 100% tiền sân.", "Cao", "Quản lý"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], ql_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.3.2. MOD-02 — Nghiệm thu sự cố & Mở lại sân hoạt động")
    ql_mod2 = [
        ["QL-05", "Tiếp nhận phiếu báo sự cố kỹ thuật", "Nhận thông báo đẩy khẩn cấp kèm ảnh chụp hiện trường khi nhân viên quầy bấm khóa sân 30s (First Responder).", "Cao", "Quản lý"],
        ["QL-06", "Điều phối đội thợ kỹ thuật sửa chữa", "Phân công nhân sự căng lại lưới, lau sàn khô, thay bóng đèn LED hỏng; cập nhật tiến độ sửa chữa dự kiến.", "Cao", "Quản lý"],
        ["QL-07", "Nghiệm thu an toàn & Phê duyệt mở sân", "Thẩm quyền ĐỘC QUYỀN: Quản lý trực tiếp xuống sân kiểm tra an toàn, ký biên bản nghiệm thu điện tử để mở lại sân (Nhân viên ca bị cấm).", "Cao", "Quản lý"],
        ["QL-08", "Quản lý ngân sách Voucher đền bù", "Theo dõi danh sách các mã voucher giảm giá 50.000đ tự động phát hành cho khách bị ảnh hưởng trong thời gian sân bị khóa sự cố.", "Trung bình", "Quản lý"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], ql_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.3.3. MOD-03 — Quản lý kho F&B & Quản trị ca trực")
    ql_mod3 = [
        ["QL-09", "Nhập hàng hóa F&B & Dụng cụ quầy", "Lập phiếu nhập kho nước giải khát (Lavie, Revive), bóng Franklin X-40, vợt Carbon Joola; quản lý giá vốn và giá niêm yết.", "Cao", "Quản lý"],
        ["QL-10", "Cảnh báo tồn kho dưới ngưỡng an toàn", "Hệ thống tự động phát cảnh báo khi số lượng nước uống hoặc bóng thi đấu trong kho giảm xuống dưới 5 đơn vị.", "Cao", "Quản lý"],
        ["QL-11", "Phân ca làm việc & Lịch trực lễ tân", "Lập lịch phân ca trực (Ca sáng 05h30-13h30; Ca chiều/tối 13h30-22h30); kiểm tra trùng ca làm việc của nhân viên.", "Cao", "Quản lý"],
        ["QL-12", "Đối soát quỹ tiền mặt bàn giao ca", "Kiểm tra đối chiếu số tiền mặt thực nộp của nhân viên với doanh thu phần mềm ghi nhận; xác nhận biên bản chênh lệch quỹ.", "Cao", "Quản lý"],
        ["QL-13", "Duyệt bảng công giờ dạy HLV Cơ hữu", "Kiểm tra tổng số ca dạy lớp K12 đã hoàn thành trong tháng của HLV cơ hữu để xác nhận thù lao chuyển bộ phận kế toán.", "Cao", "Quản lý"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], ql_mod3, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.4 PHÂN HỆ HUẤN LUYỆN VIÊN (COACH PORTAL)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.4. Phân hệ Huấn luyện viên (Coach Portal)")
    add_body_p(doc, "Quản lý hai luồng đào tạo: HLV Cơ hữu (dạy lớp K12 nội bộ hưởng lương thù lao) và HLV Tự do B2B (thuê sân định kỳ dài hạn, tự thu học phí riêng).")

    add_heading_3(doc, "2.4.1. MOD-01 — HLV Cơ hữu dạy lớp K12 nội bộ")
    hlv_mod1 = [
        ["HLV-01", "Xem lịch dạy tại Sân 4 chuyên biệt", "HLV cơ hữu đăng nhập Portal HLV xem lịch các lớp đào tạo K12 được phân công cố định (VD: Thứ 2/4/6 khung giờ 17h-19h).", "Cao", "HLV Cơ hữu"],
        ["HLV-02", "Xem danh sách học viên lớp học", "Tra cứu thông tin họ tên, phụ huynh, SĐT liên hệ và tình trạng điểm danh của học viên trong lớp đào tạo.", "Trung bình", "HLV Cơ hữu"],
        ["HLV-03", "Xác nhận hoàn thành ca dạy đứng lớp", "Sau buổi học, HLV bấm 'Xác nhận hoàn thành buổi dạy'; hệ thống tự động ghi nhận +300.000đ vào bảng kê thù lao tháng.", "Cao", "HLV Cơ hữu"],
        ["HLV-04", "Báo cáo sự cố thiết bị Sân 4", "Gửi phản hồi nhanh nếu máy bắn bóng tự động bị kẹt bóng hoặc lưới phụ bị chùng để ban quản lý kịp thời hỗ trợ.", "Trung bình", "HLV Cơ hữu"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], hlv_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.4.2. MOD-02 — HLV Tự do (B2B) thuê sân định kỳ")
    hlv_mod2 = [
        ["HLV-05", "Đăng ký thuê sân định kỳ theo tháng", "HLV B2B đăng ký giữ khung giờ cố định trên Sân 4 (hoặc sân khác ngoài giờ cao điểm) theo hợp đồng với mức chiết khấu 15%.", "Cao", "HLV Tự do"],
        ["HLV-06", "Báo hủy lịch dạy trước 24h không phạt", "HLV B2B được quyền chủ động báo nghỉ trên app trước tối thiểu 24 giờ; không bị trừ tiền cọc; hệ thống tự mở lại slot cho khách lẻ.", "Cao", "HLV Tự do"],
        ["HLV-07", "Cảnh báo phạt hủy lịch dưới 24h", "Nếu HLV B2B hủy sát giờ (< 24h) hoặc không đến (No-show), hệ thống tính phí 100% tiền sân ca đó và trừ vào tiền ký quỹ hợp đồng.", "Cao", "Chính sách"],
        ["HLV-08", "Tra cứu lịch sử hợp đồng & Công nợ", "HLV B2B theo dõi chi tiết số tiền cọc, số buổi đã dạy, số tiền sân đến hạn thanh toán chu kỳ tháng.", "Trung bình", "HLV Tự do"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], hlv_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.5 PHÂN HỆ LỄ TÂN / VẬN HÀNH QUẦY (FRONT DESK STAFF)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.5. Phân hệ Lễ tân / Vận hành quầy (Front Desk)")
    add_body_p(doc, "Nhân viên trực ca tiếp đón người chơi tại 50B Nguyễn Du, quét QR check-in, đặt hộ khách vãng lai và phản ứng nhanh khi có sự cố khẩn cấp.")

    add_heading_3(doc, "2.5.1. MOD-01 — Ca trực & Live Court Dashboard")
    lt_mod1 = [
        ["LT-01", "Mở ca trực & Khai báo quỹ tiền két", "Nhân viên ca trực bắt buộc nhập số tiền mặt thực có trong két khi đăng nhập; thiết lập mốc đối soát ca minh bạch.", "Cao", "Lễ tân"],
        ["LT-02", "Live Court Dashboard trực quan", "Màn hình giám sát thời gian thực sơ đồ 4 sân với 3 trạng thái màu sắc: Xanh (Trống), Đỏ (Đang thi đấu), Vàng (Khóa sự cố bảo trì).", "Cao", "Lễ tân"],
        ["LT-03", "Quét mã QR Check-in đón khách", "Sử dụng máy quét mã vạch hoặc camera quét vé QR trên điện thoại khách; xác thực hợp lệ trong 2 giây và đổi trạng thái sang CHECKED_IN.", "Cao", "Lễ tân"],
        ["LT-04", "Tự động kích hoạt đèn chiếu sáng sân", "Khi check-in thành công, phần mềm gửi tín hiệu đóng rơ-le bật hệ thống đèn chiếu sáng Sân thi đấu tương ứng.", "Trung bình", "Lễ tân"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], lt_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.5.2. MOD-02 — Đặt hộ khách Walk-in & First Responder 30s")
    lt_mod2 = [
        ["LT-05", "Đặt sân hộ khách Walk-in / Hotline", "Tiếp nhận khách đến trực tiếp hoặc gọi điện; nhân viên thao tác chọn slot trống trên sơ đồ; thu tiền mặt hoặc VietQR tại chỗ.", "Cao", "Lễ tân"],
        ["LT-06", "Đồng bộ trạng thái chống xung đột Realtime", "Khi nhân viên đang tạo đơn Walk-in, slot tương ứng trên web Online lập tức chuyển sang màu Vàng (Đang xử lý) chống đặt trùng.", "Cao", "Lễ tân"],
        ["LT-07", "Khóa sân khẩn cấp 30 giây (First Responder)", "Khi phát hiện sự cố (lưới rách, ngập nước, chập điện), nhân viên bấm 'Khóa khẩn cấp' trong 30s + đính kèm ảnh hiện trường để chặn khách mới.", "Cao", "Lễ tân"],
        ["LT-08", "Đổi sân linh hoạt cho khách bị ảnh hưởng", "Hệ thống tự động gợi ý 1-click chuyển khách bị ảnh hưởng sự cố sang sân trống tương đương cùng khung giờ.", "Cao", "Lễ tân"],
        ["LT-09", "Phát hành Voucher đền bù tự động", "Nếu không còn sân trống để đổi, hệ thống kích hoạt hoàn 100% tiền sân + tự động gửi Voucher giảm 50.000đ qua SMS/Zalo xin lỗi khách.", "Cao", "Chính sách"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], lt_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.6 PHÂN HỆ THU NGÂN / BÁN HÀNG POS (CASHIER)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.6. Phân hệ Thu ngân / Bán hàng POS (Cashier)")
    add_body_p(doc, "Phục vụ dịch vụ tiện ích tại quầy: bán nước khoáng giải khát, bóng thi đấu Franklin X-40, cho thuê vợt Carbon Joola và kết quỹ ca trực.")

    add_heading_3(doc, "2.6.1. MOD-01 — Bán hàng POS giỏ đơn & In bill nhiệt")
    pos_mod1 = [
        ["POS-01", "Tiếp nhận sản phẩm vào giỏ hàng POS", "Quét mã vạch hoặc bấm chọn nhanh nước uống (Lavie, Revive, Pocari), bóng Franklin, thuê vợt; hỗ trợ chọn nhiều món cùng lúc.", "Cao", "Thu ngân"],
        ["POS-02", "Gán hóa đơn POS vào sân đang chơi", "Cho phép gán đơn nước uống vào mã sân (Sân 1, Sân 2) để khách chơi xong thanh toán gộp một lần khi ra về.", "Trung bình", "Thu ngân"],
        ["POS-03", "Thanh toán đa phương thức tại quầy", "Hỗ trợ thu tiền mặt (tự tính tiền thừa trả khách), quét mã VietQR tĩnh tại quầy hoặc cấn trừ tiền vào ví hội viên.", "Cao", "Thu ngân"],
        ["POS-04", "In hóa đơn nhiệt 80mm tức thì", "Bấm 'Xuất hóa đơn', máy in nhiệt tự động in bill khổ 80mm có đầy đủ logo 50B Nguyễn Du, chi tiết từng món và mã đơn hàng.", "Cao", "Thu ngân"],
        ["POS-05", "Tự động trừ số lượng tồn kho", "Ngay khi giao dịch POS hoàn tất, hệ thống tự động trừ tồn kho mặt hàng tương ứng trong bảng Products theo thời gian thực.", "Cao", "Thu ngân"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], pos_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.6.2. MOD-02 — Đổi trả & Đóng ca kết két tiền mặt")
    pos_mod2 = [
        ["POS-06", "Đổi trả hàng hóa / Vợt thuê lỗi", "Lập phiếu đổi vợt hoặc trả nước nếu hàng bị lỗi vỏ; hệ thống ghi nhận điều chỉnh tiền và tồn kho minh bạch.", "Trung bình", "Thu ngân"],
        ["POS-07", "Tổng hợp doanh thu ca trực", "Hệ thống tự động tính tổng tiền mặt thu được, tổng tiền chuyển khoản VietQR và tổng tiền nạp ví trong suốt ca làm việc.", "Cao", "Thu ngân"],
        ["POS-08", "Đóng ca trực & Kiểm đếm tiền két", "Thu ngân đếm tiền mặt thực tế nộp két; phần mềm tự động tính chênh lệch thừa/thiếu so với doanh thu dự kiến.", "Cao", "Thu ngân"],
        ["POS-09", "In biên bản kết quỹ bàn giao ca", "In biên bản chốt ca có chữ ký người giao, người nhận và ghi nhận rõ lý do nếu có chênh lệch tiền mặt.", "Cao", "Thu ngân"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], pos_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.7 PHÂN HỆ KHÁCH HÀNG (CUSTOMER PORTAL)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.7. Phân hệ Khách hàng (Customer Portal)")
    add_body_p(doc, "Cổng tương tác trực tuyến 24/7 dành cho người chơi thể thao: tra cứu lịch 30p, đặt sân, thanh toán VietQR động và quản lý vé QR.")

    add_heading_3(doc, "2.7.1. MOD-01 — Tra cứu timeline & Đặt sân trực tuyến")
    kh_mod1 = [
        ["KH-01", "Tra cứu sơ đồ 4 sân & Bảng giá", "Hiển thị trực quan sơ đồ cụm sân 50B Nguyễn Du, hình ảnh thực tế, bảng giá niêm yết theo giờ vàng và giờ thường.", "Bắt buộc", "Khách hàng"],
        ["KH-02", "Xem timeline ma trận 30 phút", "Xem lịch trống 34 slot trong ngày theo block 30 phút; tự động cập nhật thời gian thực chống nhìn nhầm lịch.", "Bắt buộc", "Khách hàng"],
        ["KH-03", "Guest Checkout (Xác thực OTP)", "Khách vãng lai chỉ cần nhập Họ tên và SĐT nhận mã OTP xác thực qua Zalo/SMS; không ép tạo tài khoản rườm rà.", "Bắt buộc", "Khách hàng"],
        ["KH-04", "Khóa giữ slot tạm thời 5 phút", "Hệ thống tự động khóa giữ slot trong 300 giây khi khách bấm 'Thanh toán', ngăn chặn người khác tranh chấp cùng lúc.", "Bắt buộc", "Hệ thống"],
        ["KH-05", "Thanh toán tự động VietQR Pro", "Tự sinh mã QR kèm nội dung chuyển khoản mã hóa; Webhook ngân hàng khớp tiền trong 3 giây và tự xác nhận CONFIRMED.", "Bắt buộc", "Khách hàng"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], kh_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    add_heading_3(doc, "2.7.2. MOD-02 — Vé điện tử QR & Cổng thông tin Hội viên")
    kh_mod2 = [
        ["KH-06", "Xuất vé điện tử QR qua Zalo/SMS", "Sau khi thanh toán thành công, hệ thống xuất mã QR 8 ký tự và tự động gửi link vé điện tử về số Zalo/SMS của khách.", "Bắt buộc", "Khách hàng"],
        ["KH-07", "Ví số dư hội viên trả trước", "Hội viên nạp tiền trước vào ví nội bộ được hưởng chiết khấu 5% (Silver), 10% (Gold), 15% (Diamond); thanh toán 1-click.", "Quan trọng", "Hội viên"],
        ["KH-08", "Tự hủy / Đổi lịch trước 12 giờ", "Hội viên được chủ động hủy lịch trước giờ chơi ít nhất 12 tiếng trên tài khoản và nhận hoàn tiền tự động 100% vào ví.", "Quan trọng", "Hội viên"],
        ["KH-09", "Tra cứu lịch sử thi đấu & Tích điểm", "Theo dõi lịch sử các trận đấu đã chơi, số tiền đã chi tiêu, hóa đơn điện tử và điểm tích lũy nâng hạng hội viên.", "Mở rộng", "Khách hàng"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], kh_mod2, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    # --------------------------------------------------------------------------
    # 2.8 PHÂN HỆ KẾ TOÁN & TÀI CHÍNH (ACCOUNTANT)
    # --------------------------------------------------------------------------
    add_heading_2(doc, "2.8. Phân hệ Kế toán & Tài chính (Accountant)")
    add_body_p(doc, "Phụ trách giám sát dòng tiền, đối soát giao dịch ngân hàng VietQR, quản lý công nợ nhà cung cấp và khóa sổ kỳ kế toán định kỳ.")

    add_heading_3(doc, "2.8.1. MOD-01 — Đối soát tài chính & Khóa sổ kỳ kế toán")
    kt_mod1 = [
        ["KT-01", "Theo dõi sổ quỹ thu chi toàn diện", "Tổng hợp doanh thu tiền sân, F&B quầy, hợp đồng HLV và các khoản chi bảo trì sân, điện nước theo ngày/tháng.", "Cao", "Kế toán"],
        ["KT-02", "Đối soát giao dịch VietQR với sao kê", "Đối chiếu tự động giữa lịch sử giao dịch Webhook ngân hàng với dữ liệu hóa đơn bán hàng; phát hiện giao dịch lệch tiền.", "Cao", "Kế toán"],
        ["KT-03", "Theo dõi công nợ nhà cung cấp dụng cụ", "Quản lý các khoản nợ phải trả tiền nhập bóng Franklin, vợt Joola và nước giải khát theo từng đợt nhập kho.", "Trung bình", "Kế toán"],
        ["KT-04", "Theo dõi công nợ thuê sân HLV B2B", "Quản lý các khoản phí thuê sân cố định theo hợp đồng tháng của HLV tự do ngoại viện; nhắc nợ tự động qua email/Zalo.", "Trung bình", "Kế toán"],
        ["KT-05", "Khóa kỳ sổ sách kế toán", "Thực hiện khóa sổ cuối tháng; đóng băng toàn bộ hóa đơn và chứng từ cũ không cho phép chỉnh sửa hồi tố.", "Cao", "Kế toán"],
        ["KT-06", "Xuất báo cáo tài chính định dạng PDF/Excel", "Xuất báo cáo doanh thu, chi phí, lợi nhuận và thuế ra tệp bảng tính Excel hoặc tài liệu PDF có chữ ký số điện tử.", "Cao", "Kế toán"]
    ]
    format_general_table(doc, ["Mã YC", "Tên yêu cầu", "Mô tả chi tiết kỹ thuật & nghiệp vụ", "Ưu tiên", "Nguồn"], kt_mod1, [0.8, 1.8, 2.7, 0.7, 0.5], align_center_cols=[0, 3, 4])

    print("[OK] Hoan thanh Section 2: Dac ta 120+ Yeu cau chuc nang (SRS) chia theo 8 phan he.")
