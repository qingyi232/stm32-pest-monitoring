import re
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

INPUT_FILE = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文 - 副本.docx"
OUTPUT_FILE = INPUT_FILE

SONG_TI = '宋体'
FONT_SIZE = Pt(10.5)  # 五号 = 10.5pt

def set_run_font(run, font_name=SONG_TI, font_size=FONT_SIZE):
    run.font.size = font_size
    run.font.name = font_name
    r = run._element
    rPr = r.find(qn('w:rPr'))
    if rPr is None:
        rPr = r.makeelement(qn('w:rPr'), {})
        r.insert(0, rPr)
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = rPr.makeelement(qn('w:rFonts'), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rFonts.set(qn('w:cs'), font_name)

def set_paragraph_font(para, font_name=SONG_TI, font_size=FONT_SIZE):
    for run in para.runs:
        set_run_font(run, font_name, font_size)

doc = Document(INPUT_FILE)

table_caption_pattern = re.compile(r'表\s*\d')
fig_caption_pattern = re.compile(r'图\s*\d')

table_count = 0
for table in doc.tables:
    table_count += 1
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                set_paragraph_font(para)

caption_count = 0
for para in doc.paragraphs:
    text = para.text.strip()
    if table_caption_pattern.match(text) or fig_caption_pattern.match(text):
        caption_count += 1
        set_paragraph_font(para)

doc.save(OUTPUT_FILE)
print(f"Done! Fixed {table_count} tables, {caption_count} captions.")
