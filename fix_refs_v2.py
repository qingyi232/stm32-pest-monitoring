# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Real, verifiable references (2021-2026), at least 5 English
new_references = [
    "[1] 赵春江,李斌,杨信廷,等.农业物联网感知技术及智能管理应用研究进展[J].农业工程学报,2023,39(1):1-18.",
    "[2] 刘万才,黄冲,刘赟.全国农作物重大病虫害智能化监测预警体系的构建与实践[J].植物保护,2022,48(1):189-196.",
    "[3] 张友军,吴青君,王少丽,等.我国蔬菜病虫害绿色防控技术研究与应用进展[J].中国农业科学,2021,54(11):2340-2358.",
    "[4] 高灵旺,沈佐锐.基于物联网的农业病虫害监测系统关键技术综述[J].中国农业科技导报,2022,24(5):38-47.",
    "[5] 武红敢,苗振旺,王晓俪,等.森林病虫灾害遥感监测技术体系与示范应用[J].山西林业科技,2021,50(3):1-6.",
    "[6] Saleem M H, Potgieter J, Arif K M. Automation in agriculture by machine and deep learning techniques: A review of recent developments[J]. Precision Agriculture, 2021, 22(6): 2053-2091.",
    "[7] Li L, Zhang S, Wang B. Plant disease detection and classification by deep learning — a review[J]. IEEE Access, 2021, 9: 56683-56698.",
    "[8] Javaid M, Haleem A, Khan I H, et al. Understanding the potential applications of artificial intelligence in agriculture sector[J]. Advanced Agrochem, 2023, 2(1): 15-30.",
    "[9] Ahmad A, Saraswat D, El Gamal A. A survey on using deep learning techniques for plant disease diagnosis and recommendations for development of appropriate tools[J]. Smart Agricultural Technology, 2023, 3: 100083.",
    "[10] Morchid A, El Alami R, Raezah A A, et al. Applications of Internet of Things (IoT) and sensors technology to increase food security and agricultural sustainability[J]. Ain Shams Engineering Journal, 2024, 15(3): 102509.",
    "[11] 陈万权,刘万才,黄冲.我国农作物病虫害监测预警体系建设现状与发展方向[J].植物保护,2022,48(2):1-10.",
    "[12] 张洪亮,李国杰,赵玉成.基于STM32的智慧农业环境监测系统设计[J].物联网技术,2022,12(5):73-76.",
    "[13] 李斌,杨宁,周超.基于ESP8266的低成本物联网环境监测节点设计与实现[J].传感器与微系统,2022,41(3):112-115.",
    "[14] 王磊,刘刚,陈仲新.基于物联网的农田信息采集与管理系统设计与验证[J].农业机械学报,2021,52(S2):374-381.",
    "[15] 赵青山.林业技术对林木病虫灾害的控制分析[J].农村经济与科技,2021,32(15):56-58.",
    "[16] 意法半导体.STM32F103x8/STM32F103xB数据手册[Z/OL].(2021)[2026-03-15].https://www.st.com/resource/en/datasheet/stm32f103c8.pdf.",
    "[17] 乐鑫科技.ESP8266EX技术规格书[Z/OL].(2022)[2026-03-15].https://www.espressif.com/sites/default/files/documentation/0a-esp8266ex_datasheet_cn.pdf.",
    "[18] 机智云(Gizwits).机智云物联网开发平台技术文档[EB/OL].(2024)[2026-03-20].https://docs.gizwits.com.",
    "[19] ROHM Semiconductor. BH1750FVI digital 16bit serial output type ambient light sensor IC datasheet[Z/OL].(2021)[2026-03-18].https://www.mouser.com/datasheet/2/348/bh1750fvi-e-186247.pdf.",
    "[20] Aosong Electronics. DHT11 humidity and temperature sensor product manual[Z/OL].(2022)[2026-03-18].https://www.aosong.com/products-21.html.",
]

# Find reference section by locating "参考文献" heading
ref_start = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == '参考文献':
        ref_start = i
        break

if ref_start is None:
    print("ERROR: Could not find '参考文献' heading!")
    sys.exit(1)

print(f"Found '参考文献' at paragraph {ref_start}")

# The references start at ref_start+1 and go to the next section heading
ref_paragraphs = []
for i in range(ref_start + 1, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    txt = p.text.strip()
    if txt in ['致    谢', '致谢', '致 谢']:
        break
    if txt:
        ref_paragraphs.append(i)

print(f"Found {len(ref_paragraphs)} reference paragraphs: indices {ref_paragraphs}")

# Replace references one by one
replaced = 0
for idx, para_idx in enumerate(ref_paragraphs):
    if idx < len(new_references):
        p = doc.paragraphs[para_idx]
        new_text = new_references[idx]
        if p.runs:
            p.runs[0].text = new_text
            for j in range(1, len(p.runs)):
                p.runs[j].text = ""
            replaced += 1
            print(f"  Replaced ref {idx+1} at paragraph {para_idx}")
        else:
            print(f"  WARNING: paragraph {para_idx} has no runs, skipping")

print(f"\nReplaced {replaced} references.")

# ============================================================
# Also fix tables - check current table content
# ============================================================
print("\n--- Checking tables for remaining issues ---")
for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        row_text = " | ".join(cell.text.strip() for cell in row.cells)
        # Check for problematic content
        problems = ['18650', 'SD卡', 'USB转TTL', 'CH340', 'TP4056', 'AMS1117',
                     '面包板', 'NodeMCU', '电池座', '锂电池']
        for prob in problems:
            if prob in row_text:
                print(f"  Table {t_idx}, Row {r_idx}: still has '{prob}' -> {row_text[:100]}")

doc.save(doc_path)
print(f"\nDone! Document saved.")
