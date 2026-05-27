# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Debug table 28
table28 = doc.tables[28]
print(f"Table 28: {len(table28.rows)} rows x {len(table28.columns)} cols")
for r_idx, row in enumerate(table28.rows):
    for c_idx, cell in enumerate(row.cells):
        print(f"  Row {r_idx} Col {c_idx}: {repr(cell.text.strip())}")

# Fix it
count = 0
for r_idx, row in enumerate(table28.rows):
    for c_idx, cell in enumerate(row.cells):
        txt = cell.text.strip()
        
        fixes = [
            ('续航时间', '连续运行时间'),
            ('持续工作模式', 'TYPE-C持续供电'),
            ('12.5小时', '>24小时'),
            ('间隔采集模式', 'TYPE-C供电+间隔采集'),
            ('（5分钟）', '（5分钟周期）'),
            ('18.2小时', '>24小时'),
            ('待机模式', 'TYPE-C供电+待机'),
            ('36小时', '>48小时'),
        ]
        
        for old, new in fixes:
            if old in txt:
                for para in cell.paragraphs:
                    for run in para.runs:
                        if old in run.text:
                            run.text = run.text.replace(old, new)
                            count += 1
                            print(f"  -> Fixed '{old}' -> '{new}'")
                    if old in para.text:
                        full = para.text
                        if old in full:
                            new_full = full.replace(old, new)
                            for i, run in enumerate(para.runs):
                                if i == 0:
                                    run.text = new_full
                                else:
                                    run.text = ""
                            count += 1
                            print(f"  -> Fixed full: '{old}' -> '{new}'")

print(f"\nFixes: {count}")
doc.save(doc_path)
print("Done!")
