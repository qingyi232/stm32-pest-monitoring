# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

fixes = [
    # Fix duplicate "本文本文"
    ("本文本文就是", "本文就是"),

    # Fix "有源蜂鸣器可以拍照" -> camera remnant
    ("还加了个有源蜂鸣器可以拍照", "还加了蜂鸣器报警模块能够在高风险时发出急促声响进行现场预警"),

    # Fix "云端采用了接入了"
    ("云端采用了接入了", "云端接入了"),

    # Fix broken TYPE-C sentence
    ("使用TYPE-C的TYPE-C电池，可以实现长时间不间断运行",
     "系统采用TYPE-C接口进行5V持续供电，可以实现长时间不间断运行"),

    # Fix power module description remnant
    ("充电模块的输出连接到板载3.3V稳压电路，稳压模块输出3.3V为系统供电",
     "通过开发板上的稳压电路将5V转换为3.3V，为各个模块稳定供电"),

    # Remove SD卡 mentions
    ("SD卡模块：本地数据缓存", ""),
    ("SD卡模块", ""),
    ("本地数据缓存", ""),
    ("Micro SD SPI", ""),

    # Fix contradictory power statement
    ("虽然使用TYPE-C持续供电可以长时间运行，但是对于长期部署来说还是不够",
     "虽然采用TYPE-C有线供电可以保证系统长时间稳定运行，但是这种方式在户外没有电源的场合下会受到一些限制"),

    # Fix abstract para 74 - more comprehensive rewrite
    ("整个系统分为四个部分。硬件部分用STM32F103C8T6单片机作为主控，接了DHT11温湿度传感器、土壤湿度传感器、BH1750光照传感器这些模块来采集田间的环境数据，还加了蜂鸣器报警模块能够在高风险时发出急促声响进行现场预警。数据传输用的是ESP8266 WiFi模块，通过手机热点就能把数据传到服务器上。云端接入了机智云物联网平台，数据存在机智云云端存储里面。另外用户可以通过机智云应用商城下载APP，农户可以随时看数据、收预警",
     "整套系统在硬件方面是采用STM32F103C8T6最小系统板作为核心控制单元，通过TYPE-C接口实现5V的供电。在传感器部分，系统接入了DHT11温湿度传感器用来采集空气中温度与湿度的数据，配置了土壤湿度传感器来检测土壤的含水量，以及使用BH1750光照传感器对环境光照强度进行测量。显示方面使用了IIC接口的0.96寸OLED显示屏模块，能够实时地显示出环境温湿度、土壤湿度、光照强度这些数值，同时还会显示当前病虫害风险等级。数据传输是通过ESP8266 WiFi模块来连接机智云物联网平台，用户可以通过机智云应用商城提供的APP在手机端进行数据的监控和远程的控制。当系统判定病虫害风险达到高级别的时候，蜂鸣器会发出急促的声响来进行现场的紧急预警"),

    # Fix "系统会根据温度、湿度这些环境参数来判断" -> add risk level details
    ("系统会根据温度、湿度这些环境参数来判断病虫害发生的风险，分成低、中、高三个等级",
     "该系统会根据温度、湿度、土壤湿度和光照强度这些环境参数来综合判定病虫害发生的风险等级，一共分成低、中、高这三个等级。比如低风险是温度在15至30度且湿度在40%到70%之间的情况下；而高风险则是温度处于25至35度、湿度超过75%，同时土壤湿度异常、光照严重不足的时候"),

    # Fix summary section
    ("软件方面，服务器端用接入了机智云物联网平台",
     "在云端方面，本系统接入了机智云物联网平台"),
    ("数据存储采用的是机智云云端存储。用户可以通过机智云应用商城下载APP，可以随时看数据、收预警",
     "用户可以通过在机智云应用商城下载的APP来在手机上进行实时的数据监控和设备的远程控制操作。同时在本地设备端，OLED显示屏可以实时地显示各项环境数据和风险等级"),

    # Fix 7.1 hardware description
    ("蜂鸣器和LED可以报警",
     "当检测到高风险时蜂鸣器会发出报警声响"),

    # Fix incomplete sentences with empty references
    ("存储  本地数据缓存", ""),

    # Fix paragraph about ESP8266 quantity (if 2, change to 1)
    # Fix "WiFi数据上传" quantity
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
for old_text, new_text in fixes:
    if not old_text:
        continue
    for paragraph in doc.paragraphs:
        if replace_in_paragraph(paragraph, old_text, new_text):
            count += 1
            print(f"  Fixed: '{old_text[:50]}...'")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    if replace_in_paragraph(para, old_text, new_text):
                        count += 1
                        print(f"  Fixed in table: '{old_text[:50]}...'")

print(f"\nTotal fixes: {count}")

# Final scan for remaining issues
print("\n=== FINAL SCAN ===")
problems = ['SD卡', '面包板', 'NodeMCU', 'Django', 'Flutter', 'MySQL',
            'OV7670', 'placeholder', '拍照', '锂电池', '18650',
            'TP4056', 'AMS1117', '电池座']
all_clean = True
for prob in problems:
    for i, p in enumerate(doc.paragraphs):
        if prob in p.text:
            print(f'  STILL FOUND "{prob}" in para {i}: {p.text.strip()[:100]}')
            all_clean = False
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c in row.cells:
                if prob in c.text:
                    print(f'  STILL FOUND "{prob}" in table {t_idx} row {r_idx}: {c.text.strip()[:80]}')
                    all_clean = False
                    break

if all_clean:
    print("  All clean! No problematic terms found.")

doc.save(doc_path)
print(f"\nDone! Document saved.")
