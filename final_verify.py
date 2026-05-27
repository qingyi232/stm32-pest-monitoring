# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

print("=== 1. ABSTRACT CHECK ===")
for i in range(73, 78):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt:
            print(f'\n[para {i}] {txt}')

print("\n\n=== 2. KEY HARDWARE DESCRIPTION ===")
for i in range(300, 310):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt and len(txt) > 20:
            print(f'[para {i}] {txt[:200]}')

print("\n\n=== 3. POWER MODULE ===")
for i in range(498, 515):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt and len(txt) > 10:
            print(f'[para {i}] {txt[:200]}')

print("\n\n=== 4. RISK LEVELS ===")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if '风险' in txt and ('低' in txt or '高' in txt) and '15' in txt and len(txt) > 30:
        print(f'[para {i}] {txt[:200]}')

print("\n\n=== 5. REFERENCES (all 20) ===")
for i in range(955, 975):
    if i < len(doc.paragraphs):
        print(f'[{i}] {doc.paragraphs[i].text.strip()}')

print("\n\n=== 6. SUMMARY SECTION ===")
for i in range(931, 955):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt and len(txt) > 10:
            print(f'[para {i}] {txt[:200]}')

print("\n\n=== 7. ENGLISH ABSTRACT CHECK ===")
for i in range(79, 90):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if txt and len(txt) > 10:
            print(f'[para {i}] {txt[:200]}')

# Count English references
print("\n\n=== 8. ENGLISH REFERENCE COUNT ===")
eng_count = 0
for i in range(955, 975):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        if any(c.isalpha() and ord(c) < 128 for c in txt[:20]):
            if '[J]' in txt or '[Z' in txt or '[EB' in txt:
                eng_count += 1
                print(f'  English: {txt[:100]}')
print(f'\nTotal English references: {eng_count}')
