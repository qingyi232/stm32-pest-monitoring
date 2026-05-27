# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Inches, Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import copy

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
sch_img = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料\2：原理图\（原理图）405。于。农林病虫灾害监测系统\（原理图）405。于。农林病虫灾害监测系统\SCH_Schematic1_1-P1_2026-04-07.png"
pcb_img = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料\2：原理图\（原理图）405。于。农林病虫灾害监测系统\（原理图）405。于。农林病虫灾害监测系统\PCB.png"

print(f"Schematic image exists: {os.path.exists(sch_img)}")
print(f"PCB image exists: {os.path.exists(pcb_img)}")

doc = Document(doc_path)

# Strategy: Find the hardware overview figure caption and insert after it
# We'll look for "图4-2 硬件总体框图" or the paragraph right after it

target_para_idx = None
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if '图4-2' in txt and '硬件总体框图' in txt:
        target_para_idx = i
        print(f"Found '图4-2 硬件总体框图' at paragraph {i}")
        break

if target_para_idx is None:
    print("ERROR: Could not find target paragraph!")
    sys.exit(1)

# In python-docx, to add paragraphs at specific positions,
# we need to work with the XML directly
from docx.oxml.ns import qn

def insert_paragraph_after(paragraph, text='', style=None):
    """Insert a new paragraph after the given paragraph."""
    new_p = copy.deepcopy(paragraph._element)
    new_p.clear()
    paragraph._element.addnext(new_p)
    from docx.text.paragraph import Paragraph
    new_para = Paragraph(new_p, paragraph._p.getparent())
    if text:
        new_para.text = text
    if style:
        new_para.style = style
    return new_para

# Get the target paragraph
target_p = doc.paragraphs[target_para_idx]

# Insert description text after 图4-2
desc_text = "系统硬件电路原理图如图4-3所示。该原理图详细展示了STM32F103C8T6主控芯片与各外围模块之间的电气连接关系，包括DHT11温湿度传感器、BH1750光照传感器、土壤湿度传感器、ESP8266 WiFi模块、0.96寸OLED显示屏以及蜂鸣器报警模块的接线方式。"
p1 = insert_paragraph_after(target_p, desc_text)

# Insert image paragraph after description
p2 = insert_paragraph_after(p1, '')
run = p2.add_run()
run.add_picture(sch_img, width=Cm(15))
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Insert figure caption
p3 = insert_paragraph_after(p2, '图4-3 系统硬件电路原理图')
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Insert PCB description
pcb_desc = "系统的PCB（印制电路板）布局设计如图4-4所示。PCB板在设计时考虑了模块之间的布局合理性和走线的规范性，将主控芯片放置在PCB板的中心位置，传感器接口和通信模块分布在四周，以减少信号干扰。学生需要自行下单制作PCB板并进行焊接组装。"
p4 = insert_paragraph_after(p3, pcb_desc)

# Insert PCB image
p5 = insert_paragraph_after(p4, '')
run2 = p5.add_run()
run2.add_picture(pcb_img, width=Cm(12))
p5.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Insert PCB caption
p6 = insert_paragraph_after(p5, '图4-4 系统PCB布局图')
p6.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.save(doc_path)
print("\nDone! Schematic and PCB images inserted into the thesis.")
