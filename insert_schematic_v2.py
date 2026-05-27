# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
sch_img = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料\2：原理图\（原理图）405。于。农林病虫灾害监测系统\（原理图）405。于。农林病虫灾害监测系统\SCH_Schematic1_1-P1_2026-04-07.png"
pcb_img = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料\2：原理图\（原理图）405。于。农林病虫灾害监测系统\（原理图）405。于。农林病虫灾害监测系统\PCB.png"

doc = Document(doc_path)

# Find target: "图4-2 硬件总体框图"
target_idx = None
for i, p in enumerate(doc.paragraphs):
    if '图4-2' in p.text and '硬件总体框图' in p.text:
        target_idx = i
        break

print(f"Target paragraph index: {target_idx}")
if target_idx is None:
    print("ERROR: Target not found")
    sys.exit(1)

# Method: Create paragraphs at end of document, then move them
# This ensures proper 'part' reference

def add_paragraph_at_position(doc, text, after_para_idx):
    """Add a paragraph after a specific paragraph by index."""
    new_para = doc.add_paragraph(text)
    # Move it to the right position
    target_element = doc.paragraphs[after_para_idx]._element
    target_element.addnext(new_para._element)
    return new_para

def add_image_paragraph_at_position(doc, image_path, width_cm, after_para_idx):
    """Add a paragraph with an image after a specific paragraph."""
    new_para = doc.add_paragraph()
    run = new_para.add_run()
    run.add_picture(image_path, width=Cm(width_cm))
    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    target_element = doc.paragraphs[after_para_idx]._element
    target_element.addnext(new_para._element)
    return new_para

# Insert in REVERSE order (because each insertion goes right after target)

# 6. PCB caption
p6 = add_paragraph_at_position(doc, '图4-4 系统PCB布局图', target_idx)
p6.alignment = WD_ALIGN_PARAGRAPH.CENTER
print("Added PCB caption")

# 5. PCB image
p5 = add_image_paragraph_at_position(doc, pcb_img, 12, target_idx)
print("Added PCB image")

# 4. PCB description
pcb_desc = "系统的PCB（印制电路板）布局设计如图4-4所示。PCB板在设计时考虑了模块之间的布局合理性和走线的规范性，将主控芯片放置在PCB板的中心位置，传感器接口和通信模块接口分布在四周，以减少信号干扰。学生需要自行下单制作PCB板并进行焊接组装。"
p4 = add_paragraph_at_position(doc, pcb_desc, target_idx)
print("Added PCB description")

# 3. Schematic caption
p3 = add_paragraph_at_position(doc, '图4-3 系统硬件电路原理图', target_idx)
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
print("Added schematic caption")

# 2. Schematic image
p2 = add_image_paragraph_at_position(doc, sch_img, 15, target_idx)
print("Added schematic image")

# 1. Schematic description
sch_desc = "系统硬件电路原理图如图4-3所示。该原理图详细展示了STM32F103C8T6主控芯片与各外围模块之间的电气连接关系，包括DHT11温湿度传感器、BH1750光照传感器、土壤湿度传感器、ESP8266 WiFi模块、0.96寸OLED显示屏以及蜂鸣器报警模块的接线方式。"
p1 = add_paragraph_at_position(doc, sch_desc, target_idx)
print("Added schematic description")

doc.save(doc_path)
print("\nDone! Schematic and PCB images inserted successfully.")
