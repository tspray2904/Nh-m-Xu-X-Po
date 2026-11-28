import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
DOCX_PATH = os.path.join(OUTPUT_DIR, "Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx")

def set_cell_background(cell, hex_color):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_callout(doc, text_content, title="LƯU Ý NGHIỆP VỤ:", hex_bg="F1F5F9", hex_border="0284C7"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, hex_bg)
    set_cell_margins(cell, 140, 140, 180, 180)

    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="none"/><w:left w:val="single" w:sz="24" w:space="0" w:color="{hex_border}"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>')
    cell._tc.get_or_add_tcPr().append(borders)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    r_title = p.add_run(f"★ {title}\n")
    r_title.bold = True
    r_title.font.name = "Arial"
    r_title.font.size = Pt(10)
    r_title.font.color.rgb = RGBColor(15, 23, 42)

    r_text = p.add_run(text_content)
    r_text.font.name = "Arial"
    r_text.font.size = Pt(9.5)
    r_text.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(3)

def format_srs_table(doc, headers, data, col_widths=[0.45, 1.25, 1.5, 1.8, 1.5]):
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_background(hdr_cells[i], "0F172A")
        set_cell_margins(hdr_cells[i], 120, 120, 100, 100)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title)
        r.bold = True
        r.font.name = "Arial"
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255)

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], 90, 90, 100, 100)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(str(val))
            r.font.name = "Arial"
            r.font.size = Pt(8.5)
            if c_idx <= 1:
                r.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)
            else:
                r.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_general_table(doc, headers, data, col_widths, align_center_cols=[]):
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_background(hdr_cells[i], "0F172A")
        set_cell_margins(hdr_cells[i], 120, 120, 100, 100)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in align_center_cols else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title)
        r.bold = True
        r.font.name = "Arial"
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], 90, 90, 100, 100)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in align_center_cols else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(str(val))
            r.font.name = "Arial"
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)
            else:
                r.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_heading_1(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(18)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(14)
    r.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)
    return h

def add_heading_2(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(13)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(11.5)
    r.bold = True
    r.font.color.rgb = RGBColor(2, 132, 199)
    return h

def add_heading_3(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(9)
    h.paragraph_format.space_after = Pt(2)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(10.5)
    r.bold = True
    r.font.color.rgb = RGBColor(51, 65, 85)
    return h

def add_body_p(doc, text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Arial"
        r_pre.font.size = Pt(9.5)
        r_pre.bold = True
        r_pre.font.color.rgb = RGBColor(15, 23, 42)
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r.italic = italic
    r.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_image_with_caption(doc, img_path, caption_text, width_inches=6.2):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(3)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(9)
        r_cap.italic = True
        r_cap.font.color.rgb = RGBColor(100, 116, 139)
    else:
        add_body_p(doc, f"[Không tìm thấy hình ảnh tại: {img_path}]", italic=True)

# ==============================================================================
# MAIN GENERATOR
# ==============================================================================
def generate_docx():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # --------------------------------------------------------------------------
    # HEADER TITLE
    # --------------------------------------------------------------------------
    p_badge = doc.add_paragraph()
    p_badge.paragraph_format.space_after = Pt(4)
    r_b = p_badge.add_run("TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS) • ĐỒ ÁN MÔN HỌC")
    r_b.font.name = "Arial"
    r_b.font.size = Pt(9.5)
    r_b.bold = True
    r_b.font.color.rgb = RGBColor(2, 132, 199)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(6)
    r_t = p_title.add_run("PHÂN TÍCH CHỨC NĂNG HỆ THỐNG QUẢN LÝ &\nKINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU")
    r_t.font.name = "Arial"
    r_t.font.size = Pt(20)
    r_t.bold = True
    r_t.font.color.rgb = RGBColor(15, 23, 42)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(14)
    r_s = p_sub.add_run("Báo Cáo Nghiên Cứu Benchmarking 5 Website, Hệ CSDL 14 Bảng 3NF, Sơ Đồ Luồng Công Việc (Workflow) Ánh Xạ CSDL & Đặc Tả 5 Phân Hệ Đối Tượng")
    r_s.font.name = "Arial"
    r_s.font.size = Pt(11)
    r_s.font.color.rgb = RGBColor(100, 116, 139)

    add_callout(
        doc,
        "• Địa điểm triển khai: Cơ sở Sân Pickleball 50B Nguyễn Du, Phường Bến Nghé, Quận 1, TP.HCM\n"
        "• Phân tích Benchmark: Khảo sát 5 website thể thao/pickleball hàng đầu thế giới và Việt Nam.\n"
        "• Hệ CSDL 14 bảng quan hệ 3NF: Tối ưu cho cơ chế giá động, phân lập Sân 4 HLV chuyên biệt và nhật ký kiểm toán.\n"
        "• Luồng công việc (Workflow): Sơ đồ liên hoàn nối các chức năng, chỉ rõ Mô đun tham gia và Bảng DL truy vấn.\n"
        "• Tiêu chuẩn phân quyền: RBAC (Role-Based Access Control) & Nguyên tắc Least Privilege (Admin cấm đặt sân/POS).",
        title="THÔNG TIN HỒ SƠ DỰ ÁN HOÀN THIỆN",
        hex_bg="F8FAFC",
        hex_border="0284C7"
    )

    # --------------------------------------------------------------------------
    # PHẦN I: TỔNG QUAN KIẾN TRÚC & PHÂN ĐỊNH 5 PHÂN HỆ
    # --------------------------------------------------------------------------
    add_heading_1(doc, "PHẦN I: TỔNG QUAN KIẾN TRÚC & PHÂN ĐỊNH 5 PHÂN HỆ ĐỐI TƯỢNG")
    add_body_p(doc, 
        "Nhằm giải quyết triệt để vấn đề chồng chéo chức năng giữa các vai trò theo nhận xét của Giảng viên, toàn bộ hệ thống được phân rã thành 5 phân hệ độc lập tương ứng với 5 nhóm tác nhân người dùng trực tiếp, vận hành trên một cơ sở dữ liệu dùng chung và kết nối với 3 dịch vụ ngoại vi.",
        bold_prefix="1.1 Nguyên tắc phân định: "
    )

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_architecture.png"),
        "Hình 1: Sơ đồ Kiến trúc Phân tầng & 4 Cổng truy cập của Hệ thống Pickleball 50B Nguyễn Du"
    )

    # --------------------------------------------------------------------------
    # PHẦN II: KHẢO SÁT & PHÂN TÍCH BENCHMARKING 5 WEBSITE ĐẸP NHẤT
    # --------------------------------------------------------------------------
    add_heading_1(doc, "PHẦN II: KHẢO SÁT & PHÂN TÍCH BENCHMARK 5 WEBSITE ĐẸP NHẤT LIÊN QUAN ĐẾN ĐỀ TÀI")
    add_body_p(doc,
        "Để xây dựng một hệ thống đặt sân thể thao hiện đại, tối ưu trải nghiệm người dùng và đạt hiệu quả kinh doanh cao nhất tại cơ sở 50B Nguyễn Du, nhóm đã tiến hành khảo sát và phân tích chuyên sâu 5 website/nền tảng đặt sân pickleball và thể thao tiêu biểu nhất trên thế giới và tại Việt Nam.",
        bold_prefix="Mục tiêu khảo sát: "
    )

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_benchmark_5_websites.png"),
        "Hình 2: Sơ đồ Phân tích Benchmark 5 Website Thể thao & Pickleball Hàng đầu"
    )

    tbl_bench_headers = ["STT", "Website Tham Chiếu", "Phân Loại & Thị Trường", "Ưu Điểm UI/UX & Tính Năng Nổi Bật", "Bài Học Kế Thừa Cho Sân 50B Nguyễn Du"]
    data_bench = [
        [
            "1",
            "CourtReserve\n(courtreserve.com)",
            "SaaS Quản lý CLB Pickleball #1 Thế giới (Mỹ)",
            "• Giao diện Live Court Matrix dạng lưới 30 phút cực kỳ trực quan.\n• Phân loại màu sắc rõ ràng (Trống / Đã đặt / Khóa bảo trì / HLV dạy).\n• Tích hợp phân hệ lớp học Clinic với HLV và POS bán lẻ Pro-Shop.",
            "★ Chuẩn hóa Lưới Timeline Matrix 34 slot 30 phút (06:00 - 23:00).\n★ Tách riêng Sân 4 dành riêng cho Huấn luyện viên đào tạo học viên."
        ],
        [
            "2",
            "Playbypoint\n(playbypoint.com)",
            "Nền tảng Booking Thể thao Siêu tốc (Mỹ / Châu Âu)",
            "• Thiết kế Mobile-first hiện đại, quy trình đặt sân 3 bước siêu tốc.\n• Minh bạch biểu giá giờ cao điểm và tự động chia tiền nhóm (Open Play).\n• Giao diện tối giản, tối ưu tốc độ tải trang dưới 1.5 giây.",
            "★ Áp dụng quy trình Đặt sân nhanh (Guest Checkout) chỉ cần SĐT + OTP.\n★ Cơ chế tính giá động lũy tiến theo khoảng thời gian linh hoạt (30p, 1h, 1h30p, 2h)."
        ],
        [
            "3",
            "The Picklr\n(thepicklr.com)",
            "Chuỗi CLB Pickleball Nhượng quyền Đẳng cấp (Bắc Mỹ)",
            "• Phong cách Dark Mode thể thao, sang trọng, nhận diện thương hiệu mạnh.\n• Gói hội viên VIP không giới hạn giờ chơi, tích hợp ví nạp tiền trước.\n• Pro Shop trực tuyến bán trang phục, bóng và dịch vụ thuê vợt cao cấp.",
            "★ Xây dựng hệ sinh thái Hội viên Member VIP (Ví trả trước + Tích điểm).\n★ Xây dựng Module Bán hàng POS tại quầy theo giỏ đơn hàng (Nước + Thuê vợt Joola)."
        ],
        [
            "4",
            "Sporta / Datsan247\n(sporta.vn & datsan247.com)",
            "Nền tảng Đặt sân Thể thao Thông minh #1 Việt Nam",
            "• Giao diện tiếng Việt thân thiện, thấu hiểu thói quen người Việt.\n• Tìm kiếm sân thông minh qua bản đồ Google Maps và định vị GPS.\n• Thanh toán tự động qua mã VietQR Pro (xác nhận giao dịch trong 3 giây).\n• Vé điện tử gửi tự động qua Zalo ZNS / SMS Brandname.",
            "★ Tích hợp Cổng thanh toán VietQR Pro tự động đối soát giao dịch ngân hàng.\n★ Gửi vé điện tử QR Code qua Zalo ZNS và bản đồ chỉ đường tới 50B Nguyễn Du."
        ],
        [
            "5",
            "Reclub & Match!\n(reclub.co & matchpickleball.com)",
            "Mạng xã hội & Ghép trận Pickleball Quốc tế",
            "• Tính năng ghép cặp đấu giao lưu (Matchmaking lobby) theo trình độ DUPR.\n• Quản lý lịch dạy riêng 1-kèm-1 của Huấn luyện viên có chứng chỉ IPTP/PTR.\n• Tổ chức giải đấu mini và phân nhánh thi đấu chuyên nghiệp.",
            "★ Đề xuất tính năng Đột phá: Mở cửa ghép giao lưu (Open Match) cho khách lẻ.\n★ Thiết lập quy chế Hợp đồng B2B thuê sân cố định theo tháng cho HLV tự do."
        ]
    ]
    format_general_table(doc, tbl_bench_headers, data_bench, [0.4, 1.3, 1.2, 2.0, 1.6], align_center_cols=[0])

    # --------------------------------------------------------------------------
    # PHẦN III: HỆ THỐNG CƠ SỞ DỮ LIỆU & SƠ ĐỒ ERD CHUẨN 3NF
    # --------------------------------------------------------------------------
    add_heading_1(doc, "PHẦN III: HỆ THỐNG CƠ SỞ DỮ LIỆU & SƠ ĐỒ ERD CHUẨN 3NF")
    add_body_p(doc,
        "Hệ thống Cơ sở Dữ liệu của Sân Pickleball 50B Nguyễn Du được thiết kế chuẩn mực ở dạng chuẩn 3 (3NF), bao gồm 14 bảng quan hệ chặt chẽ. CSDL được phân bổ thành 5 nhóm thực thể chính: Nhóm Người dùng & Phân quyền, Nhóm Vận hành Sân & Giá động, Nhóm Bán hàng POS & Kho, Nhóm Huấn luyện viên, và Nhóm Sự cố & Kiểm toán.",
        bold_prefix="Cấu trúc CSDL: "
    )

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "erd_diagram.png"),
        "Hình 3: Sơ đồ Quan hệ Thực thể (Database ERD) — 14 Bảng Chuẩn 3NF Sân 50B Nguyễn Du"
    )

    # --------------------------------------------------------------------------
    # PHẦN IV: XÁC ĐỊNH LUỒNG CÔNG VIỆC (WORKFLOW) NỐI CÁC CHỨC NĂNG & ÁNH XẠ CSDL
    # --------------------------------------------------------------------------
    add_heading_1(doc, "PHẦN IV: XÁC ĐỊNH LUỒNG CÔNG VIỆC (WORKFLOW) NỐI CHỨC NĂNG & ÁNH XẠ CSDL")
    add_body_p(doc,
        "Theo yêu cầu của Giảng viên, luồng công việc của hệ thống được xây dựng dưới dạng chuỗi các chức năng liên kết tuần hoàn khép kín (End-to-End Workflow). Đặc biệt, mỗi bước trong chuỗi đều chỉ rõ Mô đun tham gia thực hiện và Bảng Cơ sở Dữ liệu được truy vấn (SELECT / INSERT / UPDATE).",
        bold_prefix="Đặc tả Workflow: "
    )

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_workflow_function_database.png"),
        "Hình 4: Sơ đồ Luồng Công Việc Kết Nối Chức Năng và Ánh Xạ Truy Vấn Cơ Sở Dữ Liệu"
    )

    add_heading_2(doc, "Bảng Ma Trận Ánh Xạ Luồng Công Việc Vào Cơ Sở Dữ Liệu (Workflow Tracing Matrix)")
    tbl_wf_headers = ["STT", "Chức Năng Nghiệp Vụ", "Luồng Kết Nối", "Mô Đun Tham Gia", "Bảng CSDL Truy Vấn", "Hành Động CRUD & Nghiệp Vụ Cụ Thể"]
    data_wf_trace = [
        [
            "1",
            "Cấu hình Sân & Bảng giá",
            "Bắt đầu -> Bước 2",
            "Quản lý cơ sở (Portal D)",
            "courts, price_rules",
            "INSERT/UPDATE: Cấu hình 4 sân (Sân 4 là HLV chuyên biệt), thiết lập khung giờ vàng 17h-22h (250.000đ/h, 125.000đ/30p)."
        ],
        [
            "2",
            "Cấp tài khoản & Phân quyền",
            "Từ Bước 1 -> Bước 3, 4",
            "Quản trị Admin (Portal D)",
            "users, roles, user_roles",
            "INSERT: Khởi tạo tài khoản Lễ tân, Thu ngân, HLV. Áp dụng chuẩn Least Privilege: Cấm Admin tự đặt sân hoặc thu tiền POS."
        ],
        [
            "3",
            "Khóa lịch Đào tạo Sân 4",
            "Từ Bước 2 -> Bước 5",
            "Huấn luyện viên (Portal C)",
            "coach_schedules, coach_contracts",
            "INSERT/SELECT: HLV cơ hữu đăng ký lịch lớp K12; HLV tự do kích hoạt hợp đồng B2B định kỳ. Hệ thống tự động khóa slot Sân 4."
        ],
        [
            "4",
            "Mở ca trực & Tiền đầu ca",
            "Từ Bước 2 -> Bước 5",
            "Nhân viên quầy (Portal B)",
            "shifts, bookings",
            "INSERT shifts (starting_cash, status='OPEN'); SELECT danh sách đặt sân trong ngày để chuẩn bị tiếp đón khách."
        ],
        [
            "5",
            "Tra cứu & Đặt sân linh hoạt",
            "Từ Bước 3, 4 -> Bước 6",
            "Khách hàng / Quầy (Portal A/B)",
            "courts, bookings, booking_slots, price_rules",
            "SELECT kiểm tra slot trống; INSERT bookings (status='HOLDING') khóa tạm 5 phút tránh xung đột; tính giá lũy tiến 30p-2h."
        ],
        [
            "6",
            "Thanh toán & Xuất mã QR",
            "Từ Bước 5 -> Bước 7",
            "Cổng thanh toán / System",
            "bookings, audit_logs",
            "Nhận IPN Webhook VietQR Pro; UPDATE bookings (status='CONFIRMED', qr_checkin_code='PK-XXXX'); Trừ số dư ví nếu là Member VIP."
        ],
        [
            "7",
            "Gửi vé QR qua Zalo/SMS",
            "Từ Bước 6 -> Bước 8",
            "Dịch vụ ZNS / Notification",
            "bookings, users",
            "SELECT thông tin đặt sân; bắn tin nhắn Zalo ZNS / SMS chứa link vé điện tử QR Check-in và hướng dẫn đường đi 50B Nguyễn Du."
        ],
        [
            "8",
            "Quét mã QR Check-in vào sân",
            "Từ Bước 7 -> Bước 9 (hoặc 10)",
            "Nhân viên quầy (Portal B)",
            "bookings, courts",
            "Quét camera QR tại quầy; đối chiếu mã đơn; UPDATE bookings (status='CHECKED_IN', check_in_at=NOW()); Bật đèn sân tự động."
        ],
        [
            "9",
            "Bán hàng POS theo giỏ đơn",
            "Từ Bước 8 -> Bước 13",
            "Thu ngân quầy (Portal B)",
            "pos_orders, pos_order_items, products",
            "INSERT pos_orders + items (giỏ nước uống, thuê vợt Joola); UPDATE products (stock_quantity = stock - qty); in hóa đơn nhiệt."
        ],
        [
            "10",
            "Khóa sân khẩn cấp (Sự cố)",
            "Nhánh sự cố từ Bước 8 -> 11",
            "Nhân viên trực ca (First Responder)",
            "incidents, courts",
            "Sự cố rách lưới/mất điện; INSERT incidents (proof_image_url); UPDATE courts (status='MAINTENANCE'); Khóa sân tức thời trong 30s."
        ],
        [
            "11",
            "Đổi sân / Bồi thường Voucher",
            "Từ Bước 10 -> Bước 12",
            "Quầy & Quản lý cơ sở",
            "bookings, vouchers",
            "1-click chuyển khách sang sân trống tương đương; nếu hết sân: UPDATE hoàn 100% tiền và INSERT vouchers đền bù 50.000đ."
        ],
        [
            "12",
            "Nghiệm thu & Mở lại sân",
            "Từ Bước 11 -> Bước 5 (Loopback)",
            "Quản lý cơ sở (Portal D)",
            "incidents, courts",
            "Kỹ thuật sửa xong; Quản lý kiểm tra thực địa; UPDATE incidents (status='RESOLVED'), UPDATE courts (status='ACTIVE'). Nhân viên CẤM tự mở."
        ],
        [
            "13",
            "Đóng ca & Kết quỹ tiền mặt",
            "Từ Bước 9, 12 -> Bước 14",
            "Thu ngân quầy (Portal B)",
            "shifts",
            "Đếm tiền mặt thực tế trong két đối soát với doanh thu POS phần mềm; UPDATE shifts (ending_cash, diff, closed_at, status='CLOSED')."
        ],
        [
            "14",
            "Báo cáo Doanh thu & Tỉ lệ lấp đầy",
            "Từ Bước 13 -> Bước 15",
            "Quản lý cơ sở (Portal D)",
            "bookings, pos_orders, shifts",
            "SELECT thống kê doanh thu tiền sân, F&B, thù lao HLV; biểu đồ nhiệt tỷ lệ lấp đầy khung giờ vàng 17h-22h tại 50B Nguyễn Du."
        ],
        [
            "15",
            "Kiểm toán hệ thống & Lưu vết",
            "Kết thúc chu trình",
            "Quản trị Admin (Portal D)",
            "audit_logs, system_backups",
            "SELECT tra cứu nhật ký thao tác toàn hệ thống; kiểm tra các thao tác nhạy cảm (khóa sân, giảm giá, đổi sân); kích hoạt sao lưu CSDL."
        ]
    ]
    format_general_table(doc, tbl_wf_headers, data_wf_trace, [0.4, 1.4, 1.0, 1.1, 1.3, 1.3], align_center_cols=[0])

    # --------------------------------------------------------------------------
    # PHẦN V: ĐẶC TẢ CHI TIẾT 29 CHỨC NĂNG THEO BẢNG CHUẨN HÓA 5 PHÂN HỆ
    # --------------------------------------------------------------------------
    add_heading_1(doc, "PHẦN V: ĐẶC TẢ CHI TIẾT 5 PHÂN HỆ ĐỐI TƯỢNG (ACTOR-CENTRIC SRS)")
    add_body_p(doc, "Mỗi phân hệ được bóc tách chi tiết thành bảng chuẩn hóa 5 cột: | STT | Chức năng nhỏ | Đầu vào (Input) | Xử lý | Đầu ra (Output) | theo đúng mô hình đặc tả hệ thống chuẩn mực.")

    # 1. Phân hệ Khách hàng
    add_heading_2(doc, "1. Phân hệ Khách hàng (Customer)")
    add_body_p(doc, "Bao gồm hai nhóm đối tượng: Khách vãng lai (Guest) và Khách quen có tài khoản (Member VIP).")

    add_heading_3(doc, "1.1. Quản lý tài khoản & Hội viên")
    srs_headers = ["STT", "Chức năng nhỏ", "Đầu vào (Input)", "Xử lý", "Đầu ra (Output)"]
    data_cust_1 = [
        [
            "1",
            "Đăng ký tài khoản Thành viên (xác thực OTP)",
            "• Số điện thoại: 10 chữ số, không trùng\n• Mã OTP: 6 số gửi qua SMS/Zalo, hạn 5p\n• Mật khẩu: từ 8 ký tự, có chữ và số\n• Nhập lại mật khẩu: phải khớp\n• Họ và tên: bắt buộc",
            "Kiểm tra định dạng và tính duy nhất của SĐT; gửi OTP qua Zalo ZNS/SMS; đối chiếu OTP (nhập sai quá 5 lần thì hủy mã); chỉ khi số điện thoại đã xác thực mới băm mật khẩu (bcrypt) và tạo tài khoản Role = Member, Status = Active; tự động khởi tạo bản ghi trong Memberships với ví = 0đ, điểm = 0, hạng STANDARD.",
            "• Thành công: Tạo tài khoản thành viên mới (lưu vào Users, đánh dấu Phone_Verified), tặng Voucher 50.000đ chào mừng cho lần đặt đầu tiên, chuyển sang trang đăng nhập.\n• Thất bại: Báo lỗi cụ thể (SĐT đã tồn tại, OTP sai hoặc hết hạn, mật khẩu không khớp)."
        ],
        [
            "2",
            "Đăng nhập hệ thống (dùng chung)",
            "• Số điện thoại hoặc Email\n• Mật khẩu",
            "Đối chiếu mật khẩu băm; kiểm tra Status (Locked thì từ chối); tạo phiên làm việc JWT/Session; phân quyền truy cập Cổng Khách hàng (/).",
            "• Đăng nhập thành công: Trả về Access Token, hiển thị tên và số dư ví trên thanh Menu.\n• Đăng nhập thất bại: Báo sai thông tin (khóa tạm 15 phút nếu sai quá 5 lần liên tiếp)."
        ],
        [
            "3",
            "Đăng nhập nhanh qua Google OAuth",
            "• Tài khoản Google (OpenID Connect)",
            "Nhận OAuth Token từ Google; kiểm tra Email trong hệ thống; nếu chưa có thì tự động tạo tài khoản Member mới với Email đó.",
            "• Đăng nhập tức thì 1 chạm không cần nhớ mật khẩu."
        ],
        [
            "4",
            "Quản lý hồ sơ & Đổi mật khẩu",
            "• Họ tên, Email, Avatar\n• Mật khẩu hiện tại, Mật khẩu mới",
            "Cập nhật thông tin cá nhân; nếu đổi mật khẩu: bắt buộc nhập đúng mật khẩu cũ rồi mới cập nhật mật khẩu mới đã băm.",
            "• Thông báo cập nhật hồ sơ / mật khẩu thành công."
        ],
        [
            "5",
            "Nạp tiền Ví nội bộ & Quản lý điểm thưởng",
            "• Số tiền cần nạp (tối thiểu 100.000đ)\n• Phương thức: Chuyển khoản VietQR Pro / VNPay",
            "Tạo mã giao dịch VietQR động kèm cú pháp; lắng nghe Webhook IPN từ ngân hàng; khi tiền vào tài khoản: tự động cộng số dư ví tương ứng và tích lũy điểm VIP (+1% giá trị nạp).",
            "• Số dư ví nhảy tức thì trong 3 giây; gửi thông báo biến động số dư qua SMS/Zalo; nâng hạng thẻ nếu đủ điểm (Silver/Gold/Diamond)."
        ],
        [
            "6",
            "Tra cứu đơn hàng & Lịch sử thi đấu",
            "• SĐT + Mã đơn đặt sân (đối với Khách vãng lai)\n• Bộ lọc ngày tháng (đối với Khách hội viên)",
            "Truy vấn bảng Bookings và Booking_Slots; hiển thị trạng thái đơn (Holding, Confirmed, Checked-in, Cancelled) kèm mã QR check-in.",
            "• Hiển thị chi tiết đơn đặt sân, hóa đơn tiền cọc và lịch thi đấu sắp tới."
        ]
    ]
    format_srs_table(doc, srs_headers, data_cust_1)

    add_heading_3(doc, "1.2. Tra cứu & Đặt sân trực tuyến")
    data_cust_2 = [
        [
            "7",
            "Xem sơ đồ sân & Lịch biểu Timeline trực quan",
            "• Ngày muốn chơi\n• Khung giờ dự kiến",
            "Quét bảng Booking_Slots và Court_Schedules; hiển thị ma trận 4 sân theo từng slot 30 phút từ 06:00 đến 23:00; phân biệt màu sắc rõ ràng (Xanh: Trống, Đỏ: Đã đặt, Tím: HLV dạy, Vàng: Khóa bảo trì).",
            "• Lưới thời gian trực quan giúp khách hàng chọn sân nhanh chóng trong 1 màn hình."
        ],
        [
            "8",
            "Đặt sân nhanh cho Khách vãng lai (Guest Checkout)",
            "• Chọn sân (Sân 1, 2, 3), Chọn khung giờ (tùy biến 30p, 1h, 1h30p, 2h...)\n• Họ tên, Số điện thoại người chơi\n• Mã xác thực OTP qua Zalo/SMS",
            "Hệ thống khóa tạm slot (Holding) trong 5 phút; kiểm tra không trùng lịch; tính tổng tiền theo biểu giá động; sinh mã VietQR chuyển khoản chính xác từng đồng kèm mã đặt sân.",
            "• Mã QR VietQR Pro hiển thị trên màn hình; sau khi quét, hệ thống tự động xác nhận trong 3 giây và gửi vé QR check-in về Zalo."
        ],
        [
            "9",
            "Đặt sân bằng Ví hội viên & Áp mã giảm giá (Member VIP)",
            "• Khung giờ chọn chơi, Sân chọn\n• Mã Voucher giảm giá (nếu có)",
            "Kiểm tra số dư ví; áp dụng chiết khấu hạng thẻ (Gold -10%, Diamond -15%) và voucher; trừ trực tiếp số dư ví nội bộ; lập tức tạo vé đặt sân thành công không cần chờ cổng thanh toán.",
            "• Đặt sân thành công ngay lập tức; vé điện tử lưu trong mục 'Vé của tôi'."
        ],
        [
            "10",
            "Chủ động Hủy / Đổi lịch đặt sân (Theo chính sách)",
            "• Mã đơn đặt sân cần hủy/đổi\n• Giờ chơi mới muốn chuyển sang",
            "Kiểm tra thời gian cách giờ chơi: Nếu trước >= 24h: hoàn 100% tiền vào Ví hội viên; Nếu trước 12h-24h: hoàn 70%; Nếu sát giờ < 12h: không hoàn tiền (chống bùng sân giờ cao điểm).",
            "• Cập nhật trạng thái slot sang CANCELLED; hoàn tiền tương ứng vào ví; giải phóng slot để người khác đặt."
        ],
        [
            "11",
            "Mua sắm dụng cụ & Thuê vợt thi đấu (F&B / Pro Shop)",
            "• Chọn sản phẩm: Vợt Pickleball Joola, bóng Franklin, nước khoáng Lavie\n• Số lượng từng món",
            "Tính tổng tiền hàng kèm theo đơn đặt sân; kiểm tra số lượng tồn kho khả dụng trong bảng Products.",
            "• Thêm dịch vụ vào đơn đặt sân; đồ thuê sẽ được nhân viên chuẩn bị sẵn tại quầy khi khách check-in."
        ]
    ]
    format_srs_table(doc, srs_headers, data_cust_2)

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_workflow_booking.png"),
        "Hình 5: Quy trình Đặt sân tùy chỉnh thời gian (30p/1h/1h30m) & Phân nhánh Thanh toán Khách vãng lai vs Hội viên"
    )

    # 2. Phân hệ Nhân viên trực ca
    add_heading_1(doc, "2. Phân hệ Nhân viên trực ca (Staff)")
    add_body_p(doc, "Tài khoản do Quản lý cấp, phục vụ vận hành quầy lễ tân tại sân 50B Nguyễn Du. Tuyệt đối không có quyền xem báo cáo lợi nhuận tổng hay cấu hình giá.")

    add_heading_2(doc, "2.1. Vận hành quầy & Ca trực")
    data_staff_1 = [
        [
            "12",
            "Mở ca trực & Bàn giao quỹ tiền mặt đầu ca",
            "• Mã nhân viên, Mật khẩu\n• Số tiền mặt thực tế nhận bàn giao trong két",
            "Kiểm tra tài khoản Role = Staff; tạo bản ghi ca trực mới trong Staff_Shifts (Status = OPEN, Starting_Cash); khóa không cho nhân viên khác mở ca trùng máy.",
            "• Mở giao diện Cổng Vận Hành (/staff); ghi nhận thời điểm mở ca vào hệ thống."
        ],
        [
            "13",
            "Tiếp nhận khách Walk-in / Đặt hộ qua Hotline",
            "• Sân muốn chơi, Khung giờ chơi\n• Họ tên, SĐT khách\n• Hình thức thu: Tiền mặt hoặc Quét mã VietQR tại quầy",
            "Khóa slot trên Live Court Dashboard; phát sinh bản ghi Booking loại OFFLINE_WALKIN; in phiếu thu tiền mặt hoặc mở QR thu ngân.",
            "• Tạo đơn thành công; xuất hóa đơn nhiệt cho khách; sơ đồ sân lập tức chuyển sang màu Đỏ."
        ],
        [
            "14",
            "Quét mã QR Check-in đón khách vào sân",
            "• Mã QR trên điện thoại khách (quét bằng webcam hoặc máy quét 2D)",
            "Giải mã chuỗi QR; đối chiếu booking_id trong CSDL; kiểm tra giờ chơi (cho phép check-in trước tối đa 15 phút); đổi trạng thái sân sang IN_USE; kích hoạt bật đèn sân tự động.",
            "• Màn hình quầy hiện 'Check-in thành công: Sân 2 - Khách: Nguyễn Văn A'; thông báo trên hệ thống loa/màn hình sảnh đón tiếp."
        ],
        [
            "15",
            "Đóng ca trực & Kết quỹ tiền mặt cuối ca",
            "• Số tiền mặt đếm được trong két cuối ca",
            "Tính toán tổng doanh thu tiền mặt thu được trong ca từ POS và đặt sân; so sánh với Starting_Cash; phát hiện chênh lệch (Thừa/Thiếu tiền); ghi nhận Ending_Cash và đóng ca trực.",
            "• In biên bản bàn giao ca trực; gửi thông báo đối soát tự động tới Telegram/Zalo của Quản lý cơ sở."
        ]
    ]
    format_srs_table(doc, srs_headers, data_staff_1)

    add_heading_2(doc, "2.2. Bán hàng POS theo đơn & Xử lý sự cố (First Responder)")
    data_staff_2 = [
        [
            "16",
            "Bán hàng POS theo giỏ đơn hàng (Nước uống, Thuê vợt, Phụ kiện)",
            "• Chọn danh sách món vào giỏ hàng: Nước Pocari, Vợt Joola, Quấn cán\n• Tùy chỉnh số lượng (+ / -)\n• Phương thức thanh toán (Tiền mặt / VietQR quầy / Trừ ví Member)",
            "Tự động tính tổng tiền giỏ hàng; áp dụng giảm giá nếu có; trừ trực tiếp số lượng tồn kho trong bảng Products; tạo hóa đơn Pos_Orders và Pos_Order_Items.",
            "• In hóa đơn nhiệt mini tức thì tại quầy đưa khách; số lượng kho tự động giảm; tiền cộng vào doanh thu ca trực hiện tại."
        ],
        [
            "17",
            "Xử lý sự cố sân khẩn cấp (Khóa sân 30s & Đổi sân 1-click)",
            "• Sân gặp sự cố (ví dụ Sân 3 bị rách lưới, mất điện)\n• Lý do sự cố, Ảnh chụp hiện trường qua camera quầy\n• Phương án xử lý: Đổi sang sân trống khác hoặc Bồi hoàn Voucher 50k",
            "Nhân viên đóng vai trò First Responder: Bấm khóa khẩn cấp trong 30 giây -> Sân lập tức chuyển sang màu Vàng (Bảo trì) trên toàn hệ thống; chọn booking bị ảnh hưởng để đổi sang sân trống cùng khung giờ chỉ với 1 cú nhấp chuột; tự động cấp Voucher đền bù nếu phải hủy lịch.",
            "• Sân gặp sự cố bị chặn đặt mới; khách hàng nhận được thông báo đổi sân hoặc voucher qua Zalo; tạo phiếu sự cố gửi lên Quản lý nghiệm thu."
        ]
    ]
    format_srs_table(doc, srs_headers, data_staff_2)

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_workflow_incident.png"),
        "Hình 6: Quy trình Xử lý sự cố cơ sở vật chất khẩn cấp & Cơ chế chống nhân viên lạm quyền"
    )

    # 3. Phân hệ Huấn luyện viên
    add_heading_1(doc, "3. Phân hệ Huấn luyện viên (Coach)")
    add_body_p(doc, "Tập trung điều phối Sân 4 — Sân dành riêng đào tạo. Tuyệt đối không kiêm nhiệm thu ngân POS hay quản lý giá.")

    add_heading_2(doc, "3.1. Quản lý lịch dạy & Sân đào tạo chuyên biệt (Sân 4)")
    data_coach = [
        [
            "18",
            "Xem lịch đào tạo cá nhân trên Sân 4",
            "• Ngày xem lịch",
            "Truy vấn bảng Coach_Schedules theo Coach_ID đăng nhập; hiển thị các ca dạy cố định trên Sân 4 (ví dụ: Lớp Cơ bản K12: 07:00 - 09:00 Thứ 2-4-6).",
            "• Lịch dạy chi tiết theo tuần, hiển thị tên học viên và nội dung giáo trình buổi tập."
        ],
        [
            "19",
            "Xác nhận hoàn thành buổi dạy (Ghi nhận giờ công)",
            "• Mã ca dạy trên Sân 4\n• Đánh giá chất lượng buổi học & Ghi chú kỹ thuật",
            "Kiểm tra đúng khung giờ kết thúc buổi tập; đổi trạng thái ca dạy sang COMPLETED; tự động tính thù lao theo giờ đứng lớp (ví dụ: 150.000đ/giờ) cộng dồn vào bảng công tháng của HLV.",
            "• Ca dạy được ghi nhận hoàn tất; học viên nhận được thông báo buổi học đã kết thúc."
        ],
        [
            "20",
            "Quản lý hợp đồng thuê sân định kỳ B2B (HLV Tự do)",
            "• Mã hợp đồng HLV tự do\n• Lịch thuê cố định theo tuần trên Sân 4 (hoặc giờ thấp điểm)",
            "Truy vấn bảng Freelance_Coach_Contracts; kiểm tra số tiền cọc hợp đồng; kiểm tra hạn thanh toán tiền thuê định kỳ; cho phép HLV báo hủy lịch trước 24 giờ để không bị trừ tiền.",
            "• Thông tin hợp đồng minh bạch, lịch giữ sân cố định được đảm bảo, tránh tranh chấp với khách chơi vãng lai."
        ]
    ]
    format_srs_table(doc, srs_headers, data_coach)

    add_image_with_caption(
        doc,
        os.path.join(OUTPUT_DIR, "diagram_workflow_pos_coach.png"),
        "Hình 7: Quy trình Bán hàng POS theo đơn giỏ hàng & Quy chế điều phối Sân 4 dành riêng HLV"
    )

    # 4. Phân hệ Quản lý cơ sở
    add_heading_1(doc, "4. Phân hệ Chủ sân / Quản lý cơ sở (Manager)")
    add_body_p(doc, "Quản trị toàn bộ hoạt động kinh doanh, nhân sự, bảng giá và kho bãi tại cơ sở 50B Nguyễn Du.")

    add_heading_2(doc, "4.1. Điều hành cơ sở, Bảng giá & Nghiệm thu sự cố")
    data_mgr_1 = [
        [
            "21",
            "Thiết lập Bảng giá sân động (Giờ thường vs Giờ vàng)",
            "• Khung giờ áp dụng (Ví dụ: Giờ vàng 17:00 - 21:00, Giờ thường 06:00 - 17:00)\n• Giá tiền theo giờ (VD: 200.000đ/h, 120.000đ/h)\n• Phụ thu cuối tuần / Ngày lễ",
            "Lưu cấu hình vào Price_Rules; kiểm tra không bị chồng chéo khung giờ; áp dụng tức thì cho công cụ tính giá tự động trên web đặt sân.",
            "• Bảng giá mới có hiệu lực ngay lập tức; các đơn đặt sân mới tự động tính đúng giá theo khung giờ khách chọn."
        ],
        [
            "22",
            "Nghiệm thu sự cố & Phê duyệt mở lại sân hoạt động",
            "• Mã phiếu sự cố do Nhân viên tạo\n• Kết quả sửa chữa thực tế, Biên bản kỹ thuật",
            "Quản lý kiểm tra sân đã hoàn thành sửa chữa (thay lưới mới, sửa đèn); phê duyệt 'Đã khắc phục xong'; chuyển trạng thái Court từ MAINTENANCE sang ACTIVE. (Nhân viên ca bị cấm tuyệt đối chức năng này).",
            "• Sân được mở lại trên sơ đồ; người chơi có thể tiếp tục đặt lịch bình thường; ghi nhận chi phí sửa chữa vào sổ quỹ."
        ],
        [
            "23",
            "Quản lý kho bãi & Nhập hàng F&B / Dụng cụ thể thao",
            "• Tên mặt hàng, Danh mục (Nước khoáng, Vợt Joola, Bóng Franklin)\n• Giá vốn nhập, Giá bán lẻ niêm yết\n• Số lượng nhập kho",
            "Cập nhật số lượng tồn kho trong bảng Products; ghi nhận phiếu chi tiền mua hàng vào dòng tiền cơ sở.",
            "• Danh mục hàng hóa tại quầy POS được đồng bộ; cảnh báo khi tồn kho xuống dưới mức tối thiểu (< 5 sản phẩm)."
        ]
    ]
    format_srs_table(doc, srs_headers, data_mgr_1)

    add_heading_2(doc, "4.2. Báo cáo tài chính & Quản lý nhân viên")
    data_mgr_2 = [
        [
            "24",
            "Xem báo cáo doanh thu & Tỷ lệ lấp đầy sân 50B Nguyễn Du",
            "• Bộ lọc: Ngày, Tuần, Tháng\n• Phân loại: Doanh thu tiền sân, Doanh thu F&B/POS, Hợp đồng HLV B2B",
            "Tổng hợp dữ liệu từ Bookings, Pos_Orders, Freelance_Contracts; tính toán tỷ lệ lấp đầy sân (% occupancy rate) theo từng khung giờ; xuất biểu đồ doanh thu trực quan.",
            "• Báo cáo tài chính toàn diện; biểu đồ nhiệt trực quan giúp Quản lý nhận biết khung giờ vắng để tung mã giảm giá kích cầu."
        ],
        [
            "25",
            "Xếp ca trực & Đối soát quỹ tiền mặt nhân viên",
            "• Danh sách nhân viên, Lịch phân ca (Ca sáng, Ca chiều, Ca tối)\n• Báo cáo kết ca từ Staff_Shifts",
            "Kiểm tra lịch làm việc; đối chiếu số tiền thực nộp với doanh thu phần mềm ghi nhận; phát hiện các ca trực bị thâm hụt tiền mặt.",
            "• Bảng chấm công nhân viên chính xác; kiểm soát chặt chẽ dòng tiền, chống thất thoát doanh thu tại quầy."
        ]
    ]
    format_srs_table(doc, srs_headers, data_mgr_2)

    # 5. Phân hệ Quản trị viên
    add_heading_1(doc, "5. Phân hệ Quản trị viên hệ thống (Admin)")
    add_body_p(doc, "Chỉ phụ trách kỹ thuật, bảo mật, sao lưu và cấu hình nền tảng. Áp dụng chuẩn Least Privilege: Tuyệt đối không được phép đặt sân, check-in hoặc bán hàng POS.")

    add_heading_2(doc, "5.1. Quản lý người dùng, Bảo mật & Kiểm toán")
    data_admin = [
        [
            "26",
            "Cấp tài khoản & Phân quyền ma trận RBAC",
            "• Họ tên, SĐT, Email\n• Vai trò cấp: Quản lý, Nhân viên quầy, HLV Cơ hữu\n• Mật khẩu tạm thời",
            "Kiểm tra tính duy nhất của SĐT/Email; tạo tài khoản với Role tương ứng; ghi nhận Admin cấp; bắt buộc đổi mật khẩu ở lần đăng nhập đầu tiên; chặn Admin tự gán quyền đặt sân/POS cho chính mình.",
            "• Tài khoản mới được kích hoạt.\n• Phân quyền có hiệu lực ngay ở lần đăng nhập tiếp theo."
        ],
        [
            "27",
            "Xem nhật ký kiểm toán hệ thống (Audit Logs Realtime)",
            "• Bộ lọc: Thời gian, Nhân viên, Hành động nhạy cảm (EMERGENCY_LOCK, POS_ORDER, OVERRIDE_PRICE)",
            "Truy vấn bảng Audit_Logs theo thời gian thực; trích xuất chi tiết ai đã làm gì, lúc mấy giờ, tác động lên bản ghi nào.",
            "• Bảng nhật ký kiểm toán minh bạch.\n• Giúp phát hiện gian lận nội bộ (ví dụ: Nhân viên nào đã bấm khóa khẩn cấp Sân 3 lúc mấy giờ)."
        ],
        [
            "28",
            "Cấu hình tích hợp Cổng thanh toán & SMS OTP",
            "• Khóa API VietQR Pro / MoMo / VNPay\n• Cấu hình dịch vụ Zalo ZNS / SMS Brandname",
            "Kiểm tra kết nối thử nghiệm (Ping API); lưu cấu hình mã hóa trong System_Settings.",
            "• Thông báo kết nối API thành công.\n• Hệ thống sẵn sàng tạo mã VietQR động và bắn mã OTP tự động."
        ],
        [
            "29",
            "Sao lưu & Phục hồi cơ sở dữ liệu (Backup / Restore)",
            "• Lệnh sao lưu định kỳ hoặc sao lưu ngay\n• File backup cần phục hồi (khi gặp sự cố máy chủ)",
            "Xuất file SQLite / PostgreSQL dump; nén và mã hóa; lưu vào thư mục an toàn; khi phục hồi: tạm ngưng các kết nối web, nạp lại CSDL và kiểm tra toàn vẹn dữ liệu.",
            "• File sao lưu .sql / .db được tạo thành công kèm mã checksum.\n• Khôi phục hệ thống về trạng thái an toàn nếu máy chủ gặp sự cố."
        ]
    ]
    format_srs_table(doc, srs_headers, data_admin)

    # --------------------------------------------------------------------------
    # 6. PHỤ LỤC: BẢNG DỮ LIỆU VÀ TRẠNG THÁI CHUẨN
    # --------------------------------------------------------------------------
    add_heading_1(doc, "6. Phụ lục: Bảng Dữ Liệu và Trạng Thái Chuẩn (Database Dictionary)")

    data_dict = [
        ["Users", "id, role_id, full_name, phone, email, password_hash, status, created_at", "phone là định danh duy nhất (Unique), dùng nhận OTP và vé QR. status: ACTIVE, LOCKED. Mật khẩu mã hóa Bcrypt."],
        ["Roles", "id, code, name, description", "6 mã code chuẩn: ADMIN, MANAGER, STAFF, IN_HOUSE_COACH, FREELANCE_COACH, MEMBER."],
        ["Memberships", "id, user_id, tier, points_balance, wallet_balance, updated_at", "Liên kết 1:1 với Users. tier: STANDARD, SILVER (-5%), GOLD (-10%), DIAMOND (-15%). wallet_balance: Tiền ví nội bộ."],
        ["Courts", "id, branch_id, name, court_type, hourly_rate_standard, status", "Sân tại 50B Nguyễn Du. court_type: INDOOR, OUTDOOR, COACH_DEDICATED (Sân 4 HLV). status: ACTIVE, EMERGENCY_LOCKED."],
        ["Price_Rules", "id, branch_id, name, start_time, end_time, price_per_hour", "Bảng giá động: Giờ vàng 17h-21h (200k/h = 100k/30p), Giờ thường (120k-150k/h), Giờ đêm (100k/h)."],
        ["Bookings", "id, booking_code, booking_type, user_id, guest_name, guest_phone, total_amount, discount_amount, final_amount, booking_status, qr_checkin_code, check_in_at, created_by_staff_id", "booking_type: ONLINE_GUEST, ONLINE_MEMBER, OFFLINE_WALKIN, COACH_RESERVED. booking_status: HOLDING (khóa tạm 5p), CONFIRMED, COMPLETED, CANCELLED."],
        ["Booking_Slots", "id, booking_id, court_id, booking_date, start_time, end_time, slot_price", "Lưu chi tiết từng khung giờ 30 phút. Có Composite Index (court_id, booking_date, start_time, end_time) để chống trùng lịch."],
        ["Products", "id, name, category, sale_price, cost_price, stock_quantity, is_active", "Hàng hóa quầy: DRINK (Lavie, Revive), ACCESSORY (quấn cán, bóng Franklin X-40), RENTAL_EQUIPMENT (thuê vợt Carbon Joola T700)."],
        ["Staff_Shifts", "id, staff_id, shift_date, start_time, end_time, starting_cash, ending_cash, total_cash, total_transfer, status", "Quản lý ca trực nhân viên quầy. status: OPEN, CLOSED. Đối soát chênh lệch quỹ tiền mặt."],
        ["Pos_Orders", "id, shift_id, staff_id, total_amount, payment_method, payment_status, created_at", "Hóa đơn POS bán hàng theo giỏ đơn. payment_method: CASH, VIETQR, WALLET."],
        ["Pos_Order_Items", "id, order_id, product_id, quantity, unit_price, item_type", "Chi tiết các món trong một đơn POS. Tự động trừ kho theo quantity."],
        ["Facility_Incidents", "id, court_id, reported_by_staff_id, incident_type, severity, description, proof_image_url, status, resolved_by_user_id", "proof_image_url: Bắt buộc ảnh camera hiện trường chống nhân viên lạm quyền. status: EMERGENCY_LOCKED, RESOLVED."],
        ["Vouchers", "id, code, user_id, discount_percent, discount_amount_max, valid_to, is_used", "Mã đền bù sự cố tự động cấp cho khách (VD: COMPENSATION-SAN3-50 giảm 50%, tối đa 200.000đ)."],
        ["Freelance_Coach_Contracts", "id, coach_id, court_id, recurring_days, start_time, end_time, monthly_fee, deposit_amount, status", "Hợp đồng thuê cố định Sân 4 của Coach Hoàng B2B. Quy định hạn báo hủy trước 24 giờ."],
        ["Audit_Logs", "id, user_id, action, target_table, record_id, details, created_at", "Ghi vết tự động mọi hành vi nhạy cảm: khóa sân khẩn cấp, nghiệm thu mở sân, đơn POS, hủy lịch."]
    ]
    format_general_table(doc, ["Bảng Dữ Liệu", "Các Trường Chính (Fields)", "Ghi Chú Nghiệp Vụ & Ràng Buộc Toàn Vẹn"], data_dict, [1.5, 2.2, 2.8], align_center_cols=[0])

    # --------------------------------------------------------------------------
    # 7. MA TRẬN PHÂN QUYỀN RBAC ĐÃ CHUẨN HÓA
    # --------------------------------------------------------------------------
    add_heading_1(doc, "7. Ma Trận Phân Quyền RBAC Đã Chuẩn Hóa")
    tbl_rbac_headers = ["Chức năng nghiệp vụ", "Vãng lai", "Thành viên", "Nhân viên", "HLV Cơ hữu", "HLV Tự do", "Chủ / QL", "Admin"]
    data_rbac = [
        ["Xem bảng giá, lịch biểu ma trận 30p", "✔", "✔", "✔", "✔", "✔", "✔", "○"],
        ["Đặt sân nhanh (Guest Checkout OTP)", "✔", "–", "–", "–", "–", "–", "–"],
        ["Đặt sân Online bằng Ví / Hạng Gold / Voucher", "–", "✔", "–", "–", "✔ (B2B)", "–", "–"],
        ["Tự Hủy / Đổi lịch trên tài khoản", "–", "✔ (CS)", "–", "–", "✔ (24h)", "–", "–"],
        ["Đặt hộ khách (Walk-in/Hotline) tại quầy", "–", "–", "✔", "–", "–", "✔", "– (Cấm)"],
        ["Quét mã QR Check-in đón khách vào sân", "–", "–", "✔", "–", "–", "✔", "– (Cấm)"],
        ["Bán hàng POS theo giỏ đơn, Chốt ca", "–", "–", "✔", "–", "–", "✔", "– (Cấm)"],
        ["Khóa khẩn cấp sân khi có sự cố (First Responder)", "–", "–", "✔ (2h)", "–", "–", "✔ (Dài hạn)", "–"],
        ["Cấu hình Sân 4 HLV, Duyệt mở lại sân", "–", "–", "–", "○", "–", "✔", "–"],
        ["Cấu hình API, Phân quyền, Xem Audit Logs", "–", "–", "–", "–", "–", "–", "✔"]
    ]
    format_general_table(doc, tbl_rbac_headers, data_rbac, [2.2, 0.6, 0.7, 0.65, 0.65, 0.65, 0.65, 0.6], align_center_cols=[1, 2, 3, 4, 5, 6, 7])
    add_body_p(doc, "Ghi chú:  ✔: Toàn quyền thao tác   |   ○: Chỉ xem trong phạm vi giới hạn   |   –: Không có quyền   |   – (Cấm): Tuyệt đối không can thiệp.", italic=True)

    # Save
    doc.save(DOCX_PATH)
    print(f"[OK] Bao cao hoan thien dac ta SRS xuat sac tai: {DOCX_PATH}")

if __name__ == "__main__":
    generate_docx()
