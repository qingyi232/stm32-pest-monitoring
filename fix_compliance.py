# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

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

fixes = [
    # 1. Remove Arduino IDE reference
    ("Keil MDK 5开发环境；STM32标准外设库；Arduino IDE（用于ESP8266编程）",
     "Keil MDK 5（KEIL5）集成开发环境；STM32标准外设库"),

    # 2. Fix RESTful API references -> Gizwits protocol
    ("数据接收模块：提供RESTful API接口，接收感知层上传的环境数据和图像数据",
     "数据接收模块：通过机智云平台的设备接入协议，接收感知层上传的环境监测数据"),

    ("API接口模块：提供RESTful API接口，供感知层上传数据和移动端获取数据",
     "设备接入模块：通过机智云平台的通信协议，实现感知层数据上传和移动端数据获取"),

    ("系统提供RESTful API接口，供感知层上传数据和移动端获取数据。API接口实现代码如下",
     "系统通过机智云平台的设备接入协议，实现感知层数据上传和移动端数据获取。数据上传的实现代码如下"),

    # 3. Fix 图像数据实体 - replace with system配置实体
    ("（6）图像数据实体（ImageData）：描述采集的图像信息，属性包括图像ID、设备ID、图像路径、图像大小、采集时间、上传时间等",
     "（6）系统配置实体（SystemConfig）：描述系统的基本配置信息，属性包括配置ID、配置项名称、配置值、配置描述、更新时间等"),

    # 4. Fix 图像数据 in E-R relationships
    ("（3）设备与图像数据：一对多关系，一个设备可以采集多张图像，每张图像对应一个设备",
     "（3）设备与预警规则：多对多关系，每个设备可以关联多条预警规则，每条预警规则也可以应用到多个设备"),

    # 5. Fix 图像数据表 section
    ("图像数据表（tb_image_data）",
     "系统配置表（tb_system_config）"),

    ("图像数据表用于存储采集的图像信息，表结构如表4-8所示",
     "系统配置表用于存储系统的基本配置信息，表结构如表4-8所示"),

    ("表4-8 图像数据表结构",
     "表4-8 系统配置表结构"),

    # 6. Fix E-R diagram description
    ("设备 1:N 图像数据（采集）",
     "设备 N:M 预警规则（关联）"),

    # 7. Fix "实体（6个）：用户、设备、环境数据、预警记录、预警规则、图像数据"
    ("图像数据", "系统配置"),
]

count = 0
for old_text, new_text in fixes:
    for paragraph in doc.paragraphs:
        if replace_in_paragraph(paragraph, old_text, new_text):
            count += 1
            print(f"Fixed: '{old_text[:60]}...'")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, old_text, new_text):
                        count += 1
                        print(f"Fixed in table: '{old_text[:60]}...'")

# 8. Fix image_path and capture_time in table cells
# These are in the image data table structure, need to replace the table content
for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        row_text = " ".join(c.text.strip() for c in row.cells)
        if 'image_path' in row_text:
            for c in row.cells:
                for para in c.paragraphs:
                    if 'image_path' in para.text:
                        replace_in_paragraph(para, 'image_path', 'config_key')
                        count += 1
                    if '图像存储路径' in para.text:
                        replace_in_paragraph(para, '图像存储路径', '配置项名称')
                        count += 1
                    if 'VARCHAR(500)' in para.text and 'image' in row_text:
                        replace_in_paragraph(para, 'VARCHAR(500)', 'VARCHAR(100)')
                        count += 1
        if 'image_size' in row_text:
            for c in row.cells:
                for para in c.paragraphs:
                    if 'image_size' in para.text:
                        replace_in_paragraph(para, 'image_size', 'config_value')
                        count += 1
                    if '图像大小（字节）' in para.text:
                        replace_in_paragraph(para, '图像大小（字节）', '配置值')
                        count += 1
                    if 'INT' in para.text and 'image_size' in row_text:
                        replace_in_paragraph(para, 'INT', 'VARCHAR(500)')
                        count += 1
        if 'capture_time' in row_text:
            for c in row.cells:
                for para in c.paragraphs:
                    if 'capture_time' in para.text:
                        replace_in_paragraph(para, 'capture_time', 'update_time')
                        count += 1
                    if '采集时间' in para.text and 'capture' in row_text:
                        replace_in_paragraph(para, '采集时间', '更新时间')
                        count += 1
        if 'image_id' in row_text.lower():
            for c in row.cells:
                for para in c.paragraphs:
                    if '图像ID' in para.text:
                        replace_in_paragraph(para, '图像ID', '配置ID')
                        count += 1
        if '图像描述' in row_text:
            for c in row.cells:
                for para in c.paragraphs:
                    if '图像描述' in para.text:
                        replace_in_paragraph(para, '图像描述', '配置描述')
                        count += 1
        if 'upload_time' in row_text and 'image' in row_text.lower():
            pass  # upload_time is fine as is

print(f"\nTotal compliance fixes: {count}")

doc.save(doc_path)
print("Done! Document saved.")
