# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Check references
print('=== REFERENCES ===')
for i in range(955, 975):
    if i < len(doc.paragraphs):
        print(f'[{i}] {doc.paragraphs[i].text.strip()[:140]}')

# Check for remaining problems
print('\n=== SCANNING FOR REMAINING ISSUES ===')
problems = ['18650', 'SD卡', 'USB转TTL', 'CH340', 'TP4056', 'AMS1117',
            'NodeMCU', 'Django', 'Flutter', 'MySQL', 'OV7670', '面包板',
            'Google.机智云', 'Oracle.机智云', 'placeholder', '电池座', '锂电池']
for prob in problems:
    found_paras = []
    for i, p in enumerate(doc.paragraphs):
        if prob in p.text:
            found_paras.append(i)
    if found_paras:
        print(f'  "{prob}" found in paragraphs: {found_paras}')
    found_tables = []
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c in row.cells:
                if prob in c.text:
                    found_tables.append(f'T{t_idx}R{r_idx}')
                    break
    if found_tables:
        print(f'  "{prob}" found in tables: {found_tables}')

if not any(found_paras or found_tables for _ in [None]):
    pass

# Check abstract
print('\n=== ABSTRACT (paras 73-77) ===')
for i in range(73, 78):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt:
            print(f'[{i}] {txt[:250]}')

# Check key sections
print('\n=== POWER MODULE SECTION ===')
for i, p in enumerate(doc.paragraphs):
    if '电源模块' in p.text and len(p.text.strip()) > 20:
        print(f'[{i}] {p.text.strip()[:200]}')

print('\n=== HARDWARE LIST CHECK ===')
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if 'TYPE-C' in txt and len(txt) > 10:
        print(f'[{i}] {txt[:150]}')
