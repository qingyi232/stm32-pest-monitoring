import copy
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

replacements = [
    # Keywords / Abstract level
    ("关键词：物联网；病虫灾害监测；STM32；ESP8266；Django；Flutter",
     "关键词：物联网；病虫灾害监测；STM32；ESP8266；机智云；OLED显示"),
    ("Key words: Internet of Things; Pest and Disease Monitoring; STM32; ESP8266; Django; Flutter",
     "Key words: Internet of Things; Pest and Disease Monitoring; STM32; ESP8266; Gizwits; OLED Display"),
    
    # TOC entries
    ("2.4 Django Web框架", "2.4 OLED显示屏模块"),
    ("2.5 Flutter移动开发框架", "2.5 机智云物联网平台"),
    ("2.6 MySQL数据库", "2.6 KEIL5开发环境"),
    
    # OV7670 references
    ("OV7670摄像头模块", "蜂鸣器报警模块"),
    ("OV7670摄像头", "有源蜂鸣器"),
    ("OV7670", "蜂鸣器"),
    
    # Django references
    ("Django框架开发", "机智云物联网平台实现"),
    ("Django框架搭了个Web平台", "接入了机智云物联网平台"),
    ("Django模板引擎开发", "机智云平台管理界面"),
    ("Django项目结构", "机智云平台对接架构"),
    ("Django Web框架", "机智云物联网平台"),
    ("Django框架", "机智云平台"),
    ("Django的数据模型", "机智云平台的数据点"),
    ("Django项目后浏览器截图", "机智云平台管理界面截图"),
    ("运行Django", "登录机智云"),
    ("Django 3.2及以上", "机智云物联网平台"),
    ("Django 3.2", "机智云平台"),
    ("Django", "机智云"),
    
    # Flutter references  
    ("Flutter移动开发框架", "机智云物联网平台"),
    ("Flutter框架开发", "机智云应用商城下载使用"),
    ("Flutter APP后手机截图", "机智云APP手机端截图"),
    ("运行Flutter", "打开机智云"),
    ("Flutter SDK 2.0及以上", "机智云应用商城APP"),
    ("Flutter 2.10", "机智云APP"),
    ("Flutter开发", "机智云应用商城下载"),
    ("基于Flutter", "通过机智云APP"),
    ("Flutter", "机智云APP"),
    
    # MySQL references
    ("MySQL数据库", "机智云云端数据库"),
    ("MySQL 8.0及以上", "机智云云端服务"),
    ("MySQL 8.0", "机智云云端"),
    ("MySQL", "机智云云端存储"),
    
    # Camera related
    ("病虫图像采集功能", "本地数据显示功能"),
    ("病虫图像的采集功能", "OLED显示屏本地显示功能"),
    ("采集病虫图像", "通过OLED显示屏展示数据"),
    ("图像采集", "数据显示"),
    ("摄像头模块", "蜂鸣器模块"),
    ("摄像头", "蜂鸣器"),
    
    # Server references
    ("Ubuntu 20.04 LTS", "机智云物联网平台"),
    ("Nginx Web服务器", "机智云云端服务"),
    ("Python 3.8及以上", "机智云SDK"),
    ("服务器端用Python的", "云端采用了"),
    
    # Web management
    ("Web管理端", "机智云管理界面"),
    ("Web管理界面", "机智云管理界面"),
    ("Web平台", "机智云平台"),
    
    # Hardware list
    ("18650锂电池及电源管理模块", "TYPE-C充电线5V供电"),
    ("ESP8266 NodeMCU模块", "ESP8266 WiFi模块"),
    ("ESP8266 NodeMCU开发板", "ESP8266 WiFi模块"),
    ("电容式土壤湿度传感器", "土壤湿度传感器"),
    
    # Reference updates
    ("Django Software Foundation.Django Documentation[EB/OL].https://docs.djangoproject.com,2023",
     "机智云(Gizwits).机智云开发者文档[EB/OL].https://docs.gizwits.com,2024"),
    ("Google.Flutter Documentation[EB/OL].https://flutter.dev/docs,2023",
     "ARM.KEIL MDK-ARM Documentation[EB/OL].https://www.keil.com/support/docs,2024"),
    ("Oracle Corporation.MySQL 8.0 Reference Manual[EB/OL].https://dev.mysql.com/doc,2023",
     "Solomon Systech.SSD1306 OLED Driver Datasheet[EB/OL].https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf,2024"),
]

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

count = 0
for old_text, new_text in replacements:
    for paragraph in doc.paragraphs:
        if replace_in_paragraph(paragraph, old_text, new_text):
            count += 1
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    if replace_in_paragraph(paragraph, old_text, new_text):
                        count += 1

doc.save(doc_path)
print(f"Done! {count} replacements made in docx file.")
