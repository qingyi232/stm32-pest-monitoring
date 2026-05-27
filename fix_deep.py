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
    # 1. SQLite reference
    ("用SQLite可能就够了，但是考虑到以后可能要扩展，还是用机智云云端存储靠谱一点。而且机智云对机智云云端存储的支持很好，配置一下就能用",
     "用本地存储可能就够了，但是考虑到数据的远程访问和管理需求，还是使用机智云平台的云端存储比较靠谱。机智云平台提供了完善的数据存储服务，在平台上配置好数据点之后就可以直接使用了"),

    # 2. 诱虫灯 references
    ("配上蜂鸣器，能自动数虫子的数量",
     "配上摄像头，能自动数虫子的数量"),
    ("系统里还有个蓝色LED模拟诱虫灯，晚上亮起来可以吸引害虫",
     "系统中蓝色LED可以用来指示当前的工作状态"),

    # 3. Django code blocks - replace entire import lines
    ("from django.db import models", "# 机智云平台数据点定义（通过平台Web界面配置）"),
    ("from django.contrib.auth.models import User", "# 用户管理由机智云平台内置功能提供"),
    ("from django.utils import timezone", "# 时间戳由机智云平台自动管理"),
    ("from django.shortcuts import render", "# 页面渲染由机智云平台管理界面提供"),
    ("from django.contrib.auth.decorators import login_required", "# 登录验证由机智云平台内置认证机制处理"),
    ("from .serializers import EnvironmentDataSerializer, AlarmRecordSerializer",
     "# 数据序列化由机智云平台的通信协议自动处理"),
    
    # 4. Django model code
    ("class Device(models.Model):", "# 设备实体（在机智云平台上通过产品管理界面创建）:"),
    ("机智云平台的数据点定义在models.py文件中",
     "机智云平台的数据点通过平台管理界面进行定义和配置"),

    # 5. Flutter code blocks
    ("import 'package:flutter/material.dart';",
     "// 以下为机智云APP界面的功能描述（APP通过机智云应用商城下载）"),

    # 6. Flutter specific
    ("class HomeScreen extends StatefulWidget {",
     "// APP首页界面：显示设备实时数据和预警状态"),
    ("class AlarmScreen extends StatefulWidget {",
     "// APP预警列表界面：显示历史预警记录"),

    # 7. Server references
    ("数据通过网络传到服务器上", "数据通过WiFi网络上传到机智云平台上"),
    ("把数据传到服务器上", "把数据上传到机智云平台上"),
    ('"TCP","服务器IP",端口', '"TCP","机智云服务器IP",端口'),

    # 8. Project structure - fix file names
    ("pest_monitor/settings.py", "gizwits_product.c（机智云产品配置）"),
    ("pest_monitor/urls.py", "gizwits_protocol.c（机智云通信协议）"),
    ("monitor/views.py", "Amy_main.c（主程序文件）"),
    ("monitor/models.py", "Amy_OLED.c（OLED显示驱动）"),
    ("monitor/urls.py", "Amy_BH1750.c（光照传感器驱动）"),
    ("pest_monitor/", "DRIVE/Giz/（机智云SDK目录）"),

    # 9. Flutter project structure
    ("pubspec.yaml", "（机智云APP配置文件）"),
    ("lib/main.dart", "（机智云APP主入口）"),
]

count = 0
for old_text, new_text in fixes:
    for paragraph in doc.paragraphs:
        if replace_in_paragraph(paragraph, old_text, new_text):
            count += 1
            print(f"Fixed: '{old_text[:50]}...'")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, old_text, new_text):
                        count += 1
                        print(f"Fixed in table: '{old_text[:50]}...'")

# Fix 诱虫灯 in pin assignment table
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            if '诱虫灯' in cell.text:
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, '诱虫灯', '状态指示'):
                        count += 1
                        print("Fixed 诱虫灯 in table")
            if 'LED灯' in cell.text and '若干' in " ".join(c.text for c in row.cells):
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, 'LED灯', 'LED指示灯'):
                        count += 1
                        print("Fixed LED灯 in table")

print(f"\nTotal deep fixes: {count}")
doc.save(doc_path)
print("Done!")
