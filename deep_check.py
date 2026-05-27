# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Deep scan: check ALL paragraphs for any remaining issues
problems_extended = [
    'Django', 'Flask', 'Flutter', 'MySQL', 'SQLite', 'PostgreSQL',
    'OV7670', 'NodeMCU', '18650', 'TP4056', 'AMS1117',
    'SD卡', 'USB转TTL', 'CH340', '面包板', '锂电池', '电池座',
    'placeholder', 'Google.', 'Oracle', '拍照', 'Arduino',
    '图像采集', '摄像头', 'camera', '图像数据', 'image_path',
    'image_size', 'ImageData', 'tb_image_data',
    'Ubuntu', 'Nginx', 'RESTful', 'Python 3.8',
    'pip install', 'npm install', 'flutter', 'django',
    '诱虫灯', 'LED灯', '蓝色LED用于模拟',
    'settings.py', 'urls.py', 'views.py', 'models.py',
    'pubspec.yaml', 'main.dart',
]

print("=" * 70)
print("DEEP COMPREHENSIVE SCAN - ALL REMAINING ISSUES")
print("=" * 70)

total = 0
for prob in problems_extended:
    found_p = []
    found_t = []
    for i, p in enumerate(doc.paragraphs):
        if prob in p.text:
            found_p.append((i, p.text.strip()[:100]))
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c in row.cells:
                if prob in c.text:
                    found_t.append((t_idx, r_idx, c.text.strip()[:80]))
                    break
    if found_p or found_t:
        total += len(found_p) + len(found_t)
        print(f'\n[FOUND] "{prob}":')
        for idx, txt in found_p:
            print(f'  Para {idx}: {txt}')
        for t, r, txt in found_t:
            print(f'  Table {t} Row {r}: {txt}')

if total == 0:
    print("\nALL CLEAN! No issues found in deep scan.")
else:
    print(f'\n{"=" * 70}')
    print(f'Total issues: {total}')

# Additional: Check for Django/Flask/Python web framework code blocks
print("\n\n=== CODE BLOCK CONTENT CHECK ===")
code_keywords = ['import django', 'from django', 'import flask', 'from flask',
                 'import flutter', 'pub get', 'setState', 'StatefulWidget',
                 'models.Model', 'class Meta', 'serializers', 'APIView',
                 'REST_FRAMEWORK', 'DATABASES', 'INSTALLED_APPS']
for kw in code_keywords:
    for i, p in enumerate(doc.paragraphs):
        if kw in p.text:
            print(f'  [CODE ISSUE] "{kw}" at para {i}: {p.text.strip()[:120]}')

# Check for "服务器" mentions that imply self-hosted server
print("\n\n=== SERVER REFERENCE CHECK ===")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if '服务器' in txt and len(txt) > 15:
        if '机智云' not in txt and '云端' not in txt:
            print(f'  [CHECK] Para {i}: {txt[:120]}')
