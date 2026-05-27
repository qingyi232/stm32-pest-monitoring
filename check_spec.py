# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Check for things that should match specs but might not
checks = {
    # Power: should be TYPE-C 5V
    '电池': 'should not appear (except in context of future solar)',
    '充电': 'check context - should be TYPE-C charging',
    '续航': 'should be replaced with 持续运行',
    # Hardware
    'ESP8266 WiFi模块': 'correct',
    'ESP8266': 'check context',
    '2个': 'ESP8266 quantity should be 1',
    # Platform
    '服务器': 'check - should reference 机智云 not self-hosted',
    'Web管理': 'check - should be 机智云管理界面',
    'Web平台': 'check - should be 机智云平台',
    # Risk levels
    '低风险': 'check description matches spec',
    '高风险': 'check description matches spec',
}

print("=== TARGETED SPEC COMPLIANCE CHECK ===\n")

# 1. Check all ESP8266 mentions for quantity
print("--- ESP8266 Quantity Check ---")
for i, p in enumerate(doc.paragraphs):
    if 'ESP8266' in p.text and ('2' in p.text or '两' in p.text):
        print(f'  [CHECK] Para {i}: {p.text.strip()[:120]}')

# 2. Check "续航" mentions
print("\n--- 续航 Check ---")
for i, p in enumerate(doc.paragraphs):
    if '续航' in p.text:
        print(f'  [ISSUE] Para {i}: {p.text.strip()[:120]}')

# 3. Check all table cells for remaining issues
print("\n--- Table Content Check ---")
spec_issues = ['续航', '电池', '2个', 'NodeMCU', 'Django', 'Flutter', 
               'MySQL', 'SD卡', '面包板', '图像', 'OV7670', '18650']
for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        row_text = " ".join(c.text.strip() for c in row.cells)
        for issue in spec_issues:
            if issue in row_text:
                print(f'  [TABLE {t_idx} ROW {r_idx}] "{issue}": {row_text[:100]}')

# 4. Check for "Web管理平台" vs "机智云"
print("\n--- Web Platform References ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if 'Web' in txt and '机智云' not in txt and len(txt) > 10:
        print(f'  [CHECK] Para {i}: {txt[:120]}')

# 5. Check 风险等级 descriptions
print("\n--- Risk Level Descriptions ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if ('低风险' in txt or '高风险' in txt or '中风险' in txt) and len(txt) > 20:
        print(f'  [para {i}] {txt[:200]}')
