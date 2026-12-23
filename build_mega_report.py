import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

# Ensure stdout uses utf-8
sys.stdout.reconfigure(encoding='utf-8')

from mega_sec1_intro import build_section_1
from mega_sec2_srs import build_section_2
from mega_sec3_entities import build_section_3
from mega_sec4_ipo import build_section_4
from mega_sec567_db_team import build_section_5_6_7

OUTPUT_DIR = r"C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "Bao_Cao_He_Thong_Pickleball_50B_Nguyen_Du.docx")

def main():
    print("=================================================================")
    print("   BẮT ĐẦU TỔNG HỢP SIÊU BÁO CÁO HỆ THỐNG PICKLEBALL 50B NGUYỄN DU")
    print("   Chuẩn quy mô 100+ trang theo mẫu & yêu cầu của TS. Đặng Hùng Vĩ")
    print("=================================================================")

    doc = Document()

    # 1. Page Setup: Standard A4 UED margins (Top/Bot 2.5cm, Left 3.0cm, Right 2.0cm)
    for section in doc.sections:
        section.top_margin = Inches(0.98)
        section.bottom_margin = Inches(0.98)
        section.left_margin = Inches(1.18)
        section.right_margin = Inches(0.79)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    # 2. Configure Default Styles: Times New Roman, Black (#000000)
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.2
    normal_style.paragraph_format.space_after = Pt(4)

    # 3. Assemble all 7 sections sequentially
    print("\n--- 1. Xây dựng Mục 1: Đặt tên đề tài, Mục tiêu & Khảo sát 5 Website Benchmark ---")
    build_section_1(doc)

    print("\n--- 2. Xây dựng Mục 2: Yêu cầu chức năng (FR) 8 Phân hệ & 100+ Yêu cầu ---")
    build_section_2(doc)

    print("\n--- 3. Xây dựng Mục 3: 38 Thực thể (ENT-01..38) & 8 Phân hệ (MOD-01..08) ---")
    build_section_3(doc)

    print("\n--- 4. Xây dựng Mục 4: Cây phân rã chức năng & 40 Bảng đặc tả IPO chi tiết ---")
    build_section_4(doc)

    print("\n--- 5. Xây dựng Mục 5, 6, 7 & Kết luận: Workflow, CRUD, CSDL 3NF, ERD & Quản lý nhóm ---")
    build_section_5_6_7(doc)

    # 4. Save document
    print(f"\n[...] Đang lưu tệp Word đồ sộ vào: {OUTPUT_FILE}")
    doc.save(OUTPUT_FILE)
    print("=================================================================")
    print("   HOÀN TẤT XUẤT TỆP SIÊU BÁO CÁO THÀNH CÔNG!")
    print(f"   Đường dẫn tệp: {OUTPUT_FILE}")
    print("=================================================================")

if __name__ == "__main__":
    main()
