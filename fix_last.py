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
    # Fix duplicate "功耗比较大" in para 943
    ("一开始系统功耗比较大，功耗比较大",
     "一开始系统的功耗比较大"),

    # Fix English keywords (para 85)
    ("Keywords: Internet of Things; Pest and Disease Monitoring; STM32; ESP8266; 机智云; 机智云APP",
     "Keywords: Internet of Things; Pest and Disease Monitoring; STM32; ESP8266; Gizwits; OLED Display"),

    # Fix English abstract (para 81) - update to match Chinese
    ("Pest and disease disasters have always been a major problem in agricultural and forestry production. At present, rural areas mainly rely on manual field inspection to monitor pests and diseases, which is time-consuming and labor-intensive, and problems are often discovered too late. This paper designs and implements an agricultural and forestry pest and disease monitoring system based on Internet of Things technology, aiming to achieve early detection and early warning of pests and diseases.",
     "In the production process of agriculture and forestry, pest and disease disasters have always been a problem that is relatively difficult to solve. Currently in rural areas, the monitoring work for pests and diseases still mainly relies on the traditional method of manual inspection, which not only consumes a large amount of time and human resources, but in many cases it is already quite late when problems are discovered. This paper designs and implements an agricultural and forestry pest and disease monitoring system based on Internet of Things technology, with the main purpose of achieving early detection and advance warning of pests and diseases."),

    # Fix English abstract (para 82) - update hardware description
    ("The whole system is divided into four parts. The hardware part uses STM32F103C8T6 microcontroller as the main control, connected with DHT11 temperature and humidity sensor, capacitive soil moisture sensor, BH1750 light sensor and other modules to collect field environmental data, and an active buzzer is added for taking photos. Data transmission uses ESP8266 WiFi module, which can transmit data to the server through mobile hotspot. The cloud uses 机智云 IoT platform with data stored in 机智云云端存储. Users can download APP from 机智云 application store, allowing farmers to check data and receive warnings anytime.",
     "The hardware part of the whole system adopts STM32F103C8T6 minimum system board as the core control unit, powered by 5V through TYPE-C interface. In the sensor part, the system integrates DHT11 temperature and humidity sensor for collecting air temperature and humidity data, soil moisture sensor for detecting soil water content, and BH1750 light sensor for measuring environmental light intensity. A 0.96-inch OLED display module with IIC interface is used to show environmental temperature, humidity, soil moisture, light intensity values and current pest risk level in real time. Data transmission is achieved through ESP8266 WiFi module connecting to Gizwits IoT platform, and users can monitor data and perform remote control through the APP provided by Gizwits application store on mobile phones. When the system determines that the pest risk reaches a high level, the buzzer will emit urgent sound for on-site emergency warning."),

    # Fix English abstract (para 83) - update test results
    ("The system judges the risk of pest and disease occurrence according to environmental parameters such as temperature and humidity, which is divided into three levels: low, medium and high. After testing, the measurement error of temperature and humidity is within ±2%, the data upload success rate is 98%, and the warning response is basically within 5 seconds. The total hardware cost is about 115 yuan, which is relatively cheap. Overall, this system basically realizes the expected functions and has certain practical value for monitoring and early warning of agricultural and forestry pests and diseases.",
     "The system comprehensively judges the risk level of pest and disease occurrence based on environmental parameters such as temperature, humidity, soil moisture and light intensity, which is divided into three levels: low, medium and high. For example, low risk occurs when temperature is between 15-30 degrees Celsius and humidity is between 40%-70%; high risk occurs when temperature is between 25-35 degrees Celsius and humidity exceeds 75%, with abnormal soil moisture and severely insufficient light. After actual testing and verification, the measurement error of temperature and humidity can be controlled within plus or minus 2%, the data upload success rate reaches 98%, and the warning response can basically be completed within 5 seconds. Overall, this system basically realizes the expected functional requirements and has certain practical value for monitoring and early warning of agricultural and forestry pests and diseases."),

    # Fix leftover "诱虫灯" - not in project specs
    ("蓝色LED用于模拟诱虫灯功能", "蓝色LED用于指示系统工作状态"),

    # Fix server hardware requirement (shouldn't need server since using Gizwits cloud)
    ("服务器硬件：CPU：2核及以上；内存：4GB及以上；硬盘：100GB及以上；网络：具有公网IP地址",
     "云端服务：机智云物联网平台提供云端服务支持，无需自行搭建服务器"),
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

print(f"\nTotal final fixes: {count}")

doc.save(doc_path)
print("Done! Document saved.")
