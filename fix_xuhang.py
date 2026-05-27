# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

def replace_in_paragraph(paragraph, old_text, new_text):
    if old_text not in paragraph.text:
        return False
    for run in paragraph.runs:
        if old_text in run.text:
            run.text = run.text.replace(old_text, new_text)
            return True
    full_text = paragraph.text
    if old_text in full_text:
        new_full = full_text.replace(old_text, new_text)
        for i, run in enumerate(paragraph.runs):
            if i == 0:
                run.text = new_full
            else:
                run.text = ""
        return True
    return False

fixes = [
    # Fix 续航 in design goals
    ("续航8小时以上", "采用TYPE-C持续供电可长时间运行"),
    
    # Fix 续航 in problems section
    ("第四个是续航问题。一开始系统的功耗比较大。后来加了休眠模式，不采集数据的时候让ESP8266休眠，续航时间就上去了",
     "第四个是功耗优化问题。一开始系统的功耗比较大，后来加了休眠模式，在不采集数据的时候让ESP8266进入休眠状态，整体功耗就降下来了"),
]

count = 0
for old_text, new_text in fixes:
    for p in doc.paragraphs:
        if replace_in_paragraph(p, old_text, new_text):
            count += 1
            print(f"Fixed: '{old_text[:50]}...'")

print(f"\nFixes: {count}")
doc.save(doc_path)
print("Done!")
