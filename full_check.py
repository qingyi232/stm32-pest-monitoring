# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Words/phrases that should NOT appear in the thesis
forbidden = {
    # Old tech that was replaced
    'Django': 'should be 机智云',
    'Flutter': 'should be 机智云APP',
    'MySQL': 'should be 机智云云端',
    'OV7670': 'should be 蜂鸣器',
    'NodeMCU': 'should be ESP8266 WiFi模块',
    '18650': 'should be TYPE-C',
    'TP4056': 'should be TYPE-C',
    'AMS1117': 'should be 板载稳压',
    'SD卡': 'removed',
    'USB转TTL': 'removed',
    'CH340': 'removed',
    '面包板': 'should be PCB板',
    '锂电池': 'should be TYPE-C',
    '电池座': 'removed',
    'placeholder': 'broken replacement',
    'Google.': 'broken replacement',
    'Oracle': 'broken replacement',
    '拍照': 'camera remnant',

    # Other inconsistencies
    'Arduino IDE': 'not used, KEIL5 only',
    'Python 3.8': 'no Python server needed',
    'Ubuntu': 'no server needed',
    'Nginx': 'no server needed',
    'RESTful API': 'using Gizwits protocol, not REST',
    '图像采集': 'no camera',
    '摄像头': 'removed',
    '图像数据表': 'no image capture',
    '图像数据实体': 'no image capture',
    'ImageData': 'no image capture',
    'tb_image_data': 'no image capture',
    'image_path': 'no image capture',
    'capture_time': 'may be OK in data context',
}

# Allowed terms that look like forbidden but are OK
allowed_context = {
    'RESTful API': ['机智云平台提供了RESTful API'],
    'capture_time': ['采集时间'],
}

print("=" * 70)
print("FULL THESIS COMPLIANCE CHECK")
print("=" * 70)

issues_found = 0

for term, reason in forbidden.items():
    for i, p in enumerate(doc.paragraphs):
        txt = p.text
        if term in txt:
            # Check context
            issues_found += 1
            print(f'\n[ISSUE] "{term}" ({reason})')
            print(f'  Para {i}: {txt.strip()[:150]}')

    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c in row.cells:
                if term in c.text:
                    issues_found += 1
                    print(f'\n[ISSUE] "{term}" ({reason})')
                    print(f'  Table {t_idx} Row {r_idx}: {c.text.strip()[:100]}')

print(f'\n{"=" * 70}')
print(f'Total issues found: {issues_found}')
print(f'{"=" * 70}')

# Also check for specific content consistency
print("\n\n=== KEY CONTENT CONSISTENCY CHECKS ===")

# Check power supply mentions
print("\n--- Power Supply ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if '供电' in txt and len(txt) > 10:
        print(f'  [para {i}] {txt[:120]}')

# Check ESP8266 mentions (should be "ESP8266 WiFi模块", not "ESP8266 NodeMCU")
print("\n--- ESP8266 Mentions ---")
for i, p in enumerate(doc.paragraphs):
    if 'ESP8266' in p.text and 'NodeMCU' not in p.text:
        txt = p.text.strip()
        if len(txt) > 5:
            pass  # OK
    if 'ESP8266' in p.text and 'NodeMCU' in p.text:
        print(f'  [ISSUE] NodeMCU found: para {i}: {p.text.strip()[:100]}')

# Check OLED mentions
print("\n--- OLED Display Mentions ---")
for i, p in enumerate(doc.paragraphs):
    if 'OLED' in p.text:
        txt = p.text.strip()
        if len(txt) > 10 and ('0.96' in txt or 'IIC' in txt or '显示' in txt):
            pass  # OK

# Check buzzer (蜂鸣器) mentions
print("\n--- Buzzer Context Check ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if '蜂鸣器' in txt and ('照' in txt or '拍' in txt or '图像' in txt):
        print(f'  [ISSUE] Buzzer with image context: para {i}: {txt[:120]}')

# Check risk levels
print("\n--- Risk Level Logic ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if ('低风险' in txt or '高风险' in txt) and ('温度' in txt or '湿度' in txt) and len(txt) > 30:
        print(f'  [para {i}] {txt[:200]}')
