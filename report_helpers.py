"""
BUILD FULL REPORT DOCX FOR PICKLEBALL SYSTEM 50B NGUYEN DU
Chuẩn định dạng in ấn UED (Trường Đại học Sư phạm - ĐHĐN):
- Font Times New Roman, chữ Đen (#000000) toàn văn bản
- Trang bìa có logo UED, khung viền đôi (#000000) và ngắt Section riêng cho nội dung đánh số trang
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
DOCX_PATH = os.path.join(OUTPUT_DIR, "Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx")
BLACK = RGBColor(0, 0, 0)


def set_cell_background(cell, hex_color):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=90, bottom=90, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def remove_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:left w:val="none"/>'
        f'<w:bottom w:val="none"/><w:right w:val="none"/>'
        f'<w:insideH w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_double_page_border(section):
    """Thêm khung viền đôi màu đen chuẩn trang bìa UED."""
    sectPr = section._sectPr
    for el in list(sectPr):
        if el.tag.endswith("pgBorders"):
            sectPr.remove(el)
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="double" w:color="000000" w:sz="12" w:space="24"/>'
        f'<w:left w:val="double" w:color="000000" w:sz="12" w:space="24"/>'
        f'<w:bottom w:val="double" w:color="000000" w:sz="12" w:space="24"/>'
        f'<w:right w:val="double" w:color="000000" w:sz="12" w:space="24"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(pgBorders)


def remove_page_border(section):
    """Xóa khung viền trang cho các trang nội dung sau trang bìa."""
    sectPr = section._sectPr
    for el in list(sectPr):
        if el.tag.endswith("pgBorders"):
            sectPr.remove(el)


def add_footer_page_number(section):
    """Thêm số trang căn giữa dưới chân trang cho phần nội dung."""
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.text = ""

    run_start = p.add_run()
    run_start.font.name = "Times New Roman"
    run_start.font.size = Pt(11)
    run_start.font.color.rgb = BLACK
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    run_start._r.append(fldChar1)

    run_instr = p.add_run()
    run_instr.font.name = "Times New Roman"
    run_instr.font.size = Pt(11)
    run_instr.font.color.rgb = BLACK
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    run_instr._r.append(instrText)

    run_sep = p.add_run()
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    run_sep._r.append(fldChar2)

    run_end = p.add_run()
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run_end._r.append(fldChar3)


def add_callout(doc, text_content, title="LƯU Ý NGHIỆP VỤ & RÀNG BUỘC KIỂM SOÁT:", hex_bg="F3F4F6", hex_border="000000"):
    """Khung ghi chú chuẩn in ấn trắng đen: nền xám rất nhạt, viền đen, chữ đen Times New Roman."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.3)
    set_cell_background(cell, "F3F4F6")
    set_cell_margins(cell, 120, 120, 160, 160)

    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="9CA3AF"/>'
        f'<w:left w:val="single" w:sz="18" w:space="0" w:color="000000"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="9CA3AF"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="9CA3AF"/>'
        f'</w:tcBorders>'
    )
    cell._tc.get_or_add_tcPr().append(borders)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    r_title = p.add_run(f"{title}\n")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(11.5)
    r_title.font.color.rgb = BLACK

    r_text = p.add_run(text_content)
    r_text.font.name = "Times New Roman"
    r_text.font.size = Pt(11)
    r_text.font.color.rgb = BLACK

    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def format_general_table(doc, headers, data, col_widths, align_center_cols=[]):
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row chuẩn UED in ấn: nền xám nhạt #E5E7EB, chữ Đen in đậm
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_background(hdr_cells[i], "E5E7EB")
        set_cell_margins(hdr_cells[i], 100, 100, 90, 90)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in align_center_cols else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.font.color.rgb = BLACK

    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F9FAFB" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], 75, 75, 90, 90)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in align_center_cols else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(str(val))
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            r.font.color.rgb = BLACK
            if c_idx == 0:
                r.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def format_ipo_table(doc, mod_code, mod_name, sub_sys, priority, ipo_rows):
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_before = Pt(8)
    p_top.paragraph_format.space_after = Pt(2)
    p_top.paragraph_format.keep_with_next = True

    r_code = p_top.add_run(f"Mã Module: [{mod_code}] — {mod_name}\n")
    r_code.bold = True
    r_code.font.name = "Times New Roman"
    r_code.font.size = Pt(12)
    r_code.font.color.rgb = BLACK

    r_sub = p_top.add_run(f"Thuộc phân hệ: {sub_sys}   |   Mức độ ưu tiên: {priority}")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(10.5)
    r_sub.italic = True
    r_sub.font.color.rgb = BLACK

    table = doc.add_table(rows=len(ipo_rows) + 1, cols=2)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    hdr_cells = table.rows[0].cells
    hdr_cells[0].width = Inches(1.8)
    hdr_cells[1].width = Inches(4.5)
    for c_idx, title in enumerate(["Hạng mục", "Nội dung đặc tả chi tiết"]):
        set_cell_background(hdr_cells[c_idx], "E5E7EB")
        set_cell_margins(hdr_cells[c_idx], 90, 90, 90, 90)
        p = hdr_cells[c_idx].paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.font.color.rgb = BLACK

    for r_idx, (cat, desc) in enumerate(ipo_rows):
        row_cells = table.rows[r_idx + 1].cells
        row_cells[0].width = Inches(1.8)
        row_cells[1].width = Inches(4.5)
        bg_col = "F9FAFB" if r_idx % 2 == 1 else "FFFFFF"
        set_cell_background(row_cells[0], "F3F4F6")
        set_cell_background(row_cells[1], bg_col)
        set_cell_margins(row_cells[0], 75, 75, 90, 90)
        set_cell_margins(row_cells[1], 75, 75, 90, 90)

        p0 = row_cells[0].paragraphs[0]
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(cat)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(10)
        r0.font.color.rgb = BLACK

        p1 = row_cells[1].paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        p1.paragraph_format.line_spacing = 1.15
        r1 = p1.add_run(desc)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10)
        r1.font.color.rgb = BLACK

    doc.add_paragraph().paragraph_format.space_after = Pt(6)


def add_heading_1(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(16)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(15)
    r.bold = True
    r.font.color.rgb = BLACK
    return h


def add_heading_2(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13.5)
    r.bold = True
    r.font.color.rgb = BLACK
    return h


def add_heading_3(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(9)
    h.paragraph_format.space_after = Pt(3)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12.5)
    r.bold = True
    r.font.color.rgb = BLACK
    return h


def add_body_p(doc, text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.2
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
        r_pre.bold = True
        r_pre.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.italic = italic
    r.font.color.rgb = BLACK
    return p


def add_image_with_caption(doc, img_path, caption_text, width_inches=6.0):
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
        r_cap.font.name = "Times New Roman"
        r_cap.font.size = Pt(10.5)
        r_cap.italic = True
        r_cap.font.color.rgb = BLACK
    else:
        add_body_p(doc, f"[Không tìm thấy hình ảnh tại: {img_path}]", italic=True)
