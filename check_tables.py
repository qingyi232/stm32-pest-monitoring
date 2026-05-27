# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Check all tables for problematic content
forbidden = ['Django', 'Flutter', 'MySQL', 'OV7670', 'NodeMCU', '18650',
            'TP4056', 'AMS1117', 'SD卡', 'USB转TTL', 'CH340', '面包板',
            '锂电池', '电池座', '拍照', '图像采集', '摄像头', 'Arduino',
            'Ubuntu', 'Nginx', 'Python 3.8', 'image_path', 'ImageData',
            'tb_image_data', 'image_size']

print(f"Total tables in document: {len(doc.tables)}")
print("=" * 70)

for t_idx, table in enumerate(doc.tables):
    # Get table title (usually the paragraph just before the table)
    table_issues = []
    
    print(f"\n--- Table {t_idx} ({len(table.rows)} rows x {len(table.columns)} cols) ---")
    
    # Print first 2 rows as headers
    for r_idx in range(min(2, len(table.rows))):
        row = table.rows[r_idx]
        row_text = " | ".join(c.text.strip()[:25] for c in row.cells)
        print(f"  Row {r_idx}: {row_text}")
    
    # Check all cells for issues
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            txt = cell.text.strip()
            for prob in forbidden:
                if prob in txt:
                    table_issues.append(f"  [ISSUE] Row {r_idx} Col {c_idx}: found '{prob}' in '{txt[:80]}'")
    
    if table_issues:
        for issue in table_issues:
            print(issue)
    else:
        print("  OK - no issues found")

# Also check for consistency in hardware module table
print("\n\n=== HARDWARE LIST TABLE DETAIL ===")
for t_idx, table in enumerate(doc.tables):
    first_row = " ".join(c.text.strip() for c in table.rows[0].cells)
    if '模块分类' in first_row or '元器件' in first_row:
        print(f"\nTable {t_idx} - Hardware List:")
        for r_idx, row in enumerate(table.rows):
            row_text = " | ".join(c.text.strip()[:30] for c in row.cells)
            print(f"  Row {r_idx}: {row_text}")

# Check test result tables
print("\n\n=== TEST RESULT TABLES ===")
for t_idx, table in enumerate(doc.tables):
    first_row = " ".join(c.text.strip() for c in table.rows[0].cells)
    if '测试' in first_row or '设计要求' in first_row or '实测' in first_row:
        print(f"\nTable {t_idx} - Test Results:")
        for r_idx, row in enumerate(table.rows):
            row_text = " | ".join(c.text.strip()[:30] for c in row.cells)
            print(f"  Row {r_idx}: {row_text}")
