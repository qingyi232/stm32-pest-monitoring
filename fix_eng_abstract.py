# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Replace English abstract paragraphs by index
new_eng = {
    81: "In the production process of agriculture and forestry, pest and disease disasters have always been a problem that is relatively difficult to solve. Currently in rural areas, the monitoring work for pests and diseases still mainly relies on the traditional method of manual inspection, which not only consumes a large amount of time and human resources, but in many cases it is already quite late when problems are discovered. This paper designs and implements an agricultural and forestry pest and disease monitoring system based on Internet of Things technology, with the main purpose of achieving early detection and advance warning of pests and diseases.",

    82: "The hardware part of the whole system adopts STM32F103C8T6 minimum system board as the core control unit, powered by 5V through TYPE-C interface. In the sensor part, the system integrates DHT11 temperature and humidity sensor for collecting air temperature and humidity data, soil moisture sensor for detecting soil water content, and BH1750 light sensor for measuring environmental light intensity. A 0.96-inch OLED display module with IIC interface is used to show environmental temperature, humidity, soil moisture, light intensity values and current pest risk level in real time. Data transmission is achieved through ESP8266 WiFi module connecting to Gizwits IoT platform, and users can monitor data and perform remote control through the APP provided by Gizwits application store on mobile phones. When the system determines that the pest risk reaches a high level, the buzzer will emit urgent sound for on-site emergency warning.",

    83: "The system comprehensively judges the risk level of pest and disease occurrence based on environmental parameters such as temperature, humidity, soil moisture and light intensity, which is divided into three levels: low, medium and high. For example, low risk occurs when temperature is between 15-30 degrees Celsius and humidity is between 40%-70%; high risk occurs when temperature is between 25-35 degrees Celsius, humidity exceeds 75%, soil moisture is abnormal and light is severely insufficient. After actual testing and verification, the measurement error of temperature and humidity can be controlled within ±2%, the data upload success rate reaches 98%, and the warning response can basically be completed within 5 seconds. Overall, this system basically realizes the expected functional requirements and has certain practical value for monitoring and early warning of agricultural and forestry pests and diseases.",
}

for para_idx, new_text in new_eng.items():
    p = doc.paragraphs[para_idx]
    if p.runs:
        p.runs[0].text = new_text
        for j in range(1, len(p.runs)):
            p.runs[j].text = ""
        print(f"Replaced English abstract paragraph {para_idx}")
    else:
        print(f"WARNING: paragraph {para_idx} has no runs")

doc.save(doc_path)
print("\nDone! English abstract updated.")
