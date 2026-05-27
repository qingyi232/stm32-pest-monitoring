# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

fixes = [
    # Para 134: remove 拍照
    ("能拍照记录；数据能传到服务器上",
     "OLED显示屏能在本地实时显示数据和风险等级；数据能通过WiFi传到机智云平台上"),

    # Para 195: completely rewrite SD卡/拍照 related
    ("目前做法是降低分辨率，只采集160×120的小图，然后分块传输。不过这个功能目前还不太完善，只能拍照存SD卡，还没实现实时上传。这算是系统的一个不足吧，后面有时间再优化",
     "目前系统的本地显示功能采用的是0.96寸OLED显示屏，虽然屏幕尺寸比较小，但是对于显示温湿度、土壤湿度、光照强度以及风险等级这些关键信息来说是够用的。未来如果需要显示更加丰富的信息，可以考虑换用更大尺寸的显示屏模块"),

    # Para 624: SD卡 data caching
    ("当网络不可用时，系统需要将数据缓存到本地SD卡，待网络恢复后再上传。数据缓存的代码如下",
     "当网络不可用时，系统会将数据暂存在STM32的内存缓冲区中，待网络恢复后再进行上传。数据缓存的处理代码如下"),

    # Para 639: SD卡 in code
    ("缓存数据到SD卡", "缓存数据到内存缓冲区"),

    # Any remaining "SD卡" in any context
    ("SD卡", "内存缓冲区"),
    
    # Any remaining "拍照"
    ("拍照存", "缓存到"),
    ("拍照", "本地显示"),
]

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

count = 0
for old_text, new_text in fixes:
    if not old_text:
        continue
    for paragraph in doc.paragraphs:
        if replace_in_paragraph(paragraph, old_text, new_text):
            count += 1
            print(f"  Fixed: '{old_text[:60]}...'")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, old_text, new_text):
                        count += 1
                        print(f"  Fixed in table: '{old_text[:60]}...'")

print(f"\nTotal fixes: {count}")

# Final comprehensive scan
print("\n=== COMPREHENSIVE FINAL SCAN ===")
problems = ['SD卡', '面包板', 'NodeMCU', 'Django', 'Flutter', 'MySQL',
            'OV7670', 'placeholder', '拍照', '锂电池', '18650',
            'TP4056', 'AMS1117', '电池座', 'Google.机智云', 'Oracle']
all_clean = True
for prob in problems:
    for i, p in enumerate(doc.paragraphs):
        if prob in p.text:
            print(f'  FOUND "{prob}" in para {i}: {p.text.strip()[:100]}')
            all_clean = False
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c in row.cells:
                if prob in c.text:
                    print(f'  FOUND "{prob}" in table {t_idx} row {r_idx}: {c.text.strip()[:80]}')
                    all_clean = False
                    break

if all_clean:
    print("  ALL CLEAN! No problematic terms remain.")

doc.save(doc_path)
print(f"\nDone! Document saved.")
