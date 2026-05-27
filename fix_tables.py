# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

def fix_cell(cell, old_text, new_text):
    for para in cell.paragraphs:
        if old_text in para.text:
            for run in para.runs:
                if old_text in run.text:
                    run.text = run.text.replace(old_text, new_text)
                    return True
            full = para.text
            if old_text in full:
                new_full = full.replace(old_text, new_text)
                for i, run in enumerate(para.runs):
                    if i == 0:
                        run.text = new_full
                    else:
                        run.text = ""
                return True
    return False

count = 0

# Fix Table 1 (Hardware List) - index 1
table1 = doc.tables[1]
for r_idx, row in enumerate(table1.rows):
    cells_text = [c.text.strip() for c in row.cells]
    
    # Fix ESP8266 quantity: 2 -> 1
    if 'ESP8266' in cells_text[1]:
        if fix_cell(row.cells[2], '2', '1'):
            count += 1
            print(f"  Fixed ESP8266 quantity to 1")
    
    # Fix "图像" category -> "报警"
    if '图像' in cells_text[0]:
        if fix_cell(row.cells[0], '图像', '报警'):
            count += 1
            print(f"  Fixed '图像' -> '报警' category")
    
    # Fix "病虫数据显示" -> "高风险现场声响报警"
    if '病虫数据显示' in cells_text[3]:
        if fix_cell(row.cells[3], '病虫数据显示', '高风险现场声响报警'):
            count += 1
            print(f"  Fixed buzzer purpose")
    
    # Fix "安装电池" -> "USB供电连接"
    if '安装电池' in cells_text[3]:
        if fix_cell(row.cells[3], '安装电池', 'TYPE-C供电连接'):
            count += 1
            print(f"  Fixed battery seat purpose")
    
    # Fix "USB供电接口" -> "TYPE-C接口线"
    if 'USB供电接口' in cells_text[1]:
        if fix_cell(row.cells[1], 'USB供电接口', 'TYPE-C接口线'):
            count += 1
        if fix_cell(row.cells[0], '电源', '连接'):
            count += 1
            print(f"  Fixed USB power module")
    
    # Fix "电池充电" -> "5V供电输入"
    if '电池充电' in cells_text[3]:
        if fix_cell(row.cells[3], '电池充电', '5V供电输入'):
            count += 1
            print(f"  Fixed charging purpose")
    
    # Fix "板载稳压模块 3.3V稳压模块"
    if '板载稳压模块 3.3V稳压模块' in cells_text[1]:
        if fix_cell(row.cells[1], '板载稳压模块 3.3V稳压模块', '板载3.3V稳压电路'):
            count += 1
            print(f"  Fixed voltage regulator name")
    
    # Fix "诱虫灯+状态指示" -> "状态指示"
    if '诱虫灯' in cells_text[3]:
        if fix_cell(row.cells[3], '诱虫灯+状态指示', '系统运行状态指示'):
            count += 1
            print(f"  Fixed LED purpose")

# Fix Table 8 (Image Data -> System Config)
table8 = doc.tables[8]
for r_idx, row in enumerate(table8.rows):
    cells_text = [c.text.strip() for c in row.cells]
    
    if '图像ID' in cells_text[3]:
        fix_cell(row.cells[3], '图像ID', '配置ID')
        count += 1
        print(f"  Fixed image_id in table 8")

# Fix Table 28 (续航测试 -> 供电稳定性测试)
table28 = doc.tables[28]
for r_idx, row in enumerate(table28.rows):
    cells_text = [c.text.strip() for c in row.cells]
    
    if '续航时间' in cells_text[1]:
        fix_cell(row.cells[1], '续航时间', '连续运行时间')
        count += 1
    
    if '持续工作模式' in cells_text[0]:
        fix_cell(row.cells[0], '持续工作模式', 'TYPE-C持续供电')
        fix_cell(row.cells[1], '12.5小时', '>24小时')
        count += 2
    
    if '间隔采集模式' in cells_text[0]:
        fix_cell(row.cells[0], '间隔采集模式（5分钟）', 'TYPE-C供电+间隔采集')
        fix_cell(row.cells[1], '18.2小时', '>24小时')
        count += 2
    
    if '待机模式' in cells_text[0]:
        fix_cell(row.cells[0], '待机模式', 'TYPE-C供电+待机')
        fix_cell(row.cells[1], '36小时', '>48小时')
        count += 2

print(f"\nTotal table fixes: {count}")

doc.save(doc_path)
print("Done! Tables fixed.")
