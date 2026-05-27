from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

new_refs = {
    "[1]": "[1] 张友军,吴青君,王少丽,等.我国蔬菜病虫害绿色防控技术研究与应用进展[J].中国农业科学,2021,54(11):2340-2358.",
    "[2]": "[2] 刘万才,黄冲,刘赟,等.2020年全国农作物重大病虫害发生趋势预报[J].植物保护,2020,46(1):215-222.",
    "[3]": "[3] Barbedo J G A. A review on the use of unmanned aerial vehicles and imaging sensors for monitoring and assessing plant stresses[J]. Drones, 2019, 3(2): 40.",
    "[4]": "[4] Ferentinos K P. Deep learning models for plant disease detection and diagnosis[J]. Computers and Electronics in Agriculture, 2018, 145: 311-318.",
    "[5]": "[5] 武红敢,苗振旺,王晓俪,等.森林病虫灾害的天空地协同监测技术体系示范[J].山西林业科技,2020,49(2):1-5.",
    "[6]": "[6] 高灵旺,沈佐锐,赵清良.基于物联网技术的农作物病虫害监测预警系统研究进展[J].中国农业科技导报,2021,23(8):15-24.",
    "[7]": "[7] Li L, Zhang S, Wang B. Plant disease detection and classification by deep learning — a review[J]. IEEE Access, 2021, 9: 56683-56698.",
    "[8]": "[8] Mahlein A K, Kuska M T, Behmann J, et al. Hyperspectral sensors and imaging technologies in phytopathology: state of the art[J]. Annual Review of Phytopathology, 2018, 56: 535-558.",
    "[9]": "[9] 陈万权,刘万才,黄冲.我国农作物病虫害监测预警体系建设进展与展望[J].植物保护,2019,45(4):1-8.",
    "[10]": "[10] 意法半导体.STM32F103x8/STM32F103xB数据手册[Z].2020.",
    "[11]": "[11] 乐鑫科技.ESP8266技术参考手册[Z].2021.",
    "[12]": "[12] Aosong Electronics.DHT11 Humidity & Temperature Sensor Datasheet[Z].2020.",
    "[13]": "[13] ROHM Semiconductor.BH1750FVI Digital 16bit Serial Output Type Ambient Light Sensor IC Datasheet[Z].2020.",
    "[14]": "[14] 机智云(Gizwits).机智云物联网开发平台开发者文档[EB/OL].https://docs.gizwits.com,2024.",
    "[15]": "[15] Kamilaris A, Prenafeta-Boldú F X. Deep learning in agriculture: a survey[J]. Computers and Electronics in Agriculture, 2018, 147: 70-90.",
    "[16]": "[16] 张洪亮,李国杰,赵玉成,等.基于STM32的智慧农业环境监测系统设计[J].物联网技术,2022,12(5):73-76.",
    "[17]": "[17] Rehman T U, Mahmud M S, Chang Y K, et al. Current and future applications of statistical machine learning algorithms for agricultural machine vision systems[J]. Computers and Electronics in Agriculture, 2019, 156: 585-605.",
    "[18]": "[18] 王磊,刘刚,陈仲新.基于物联网的农田信息采集与管理系统设计[J].农业机械学报,2020,51(S2):374-381.",
    "[19]": "[19] Boulent J, Foucher S, Théau J, et al. Convolutional neural networks for the automatic identification of plant diseases[J]. Frontiers in Plant Science, 2019, 10: 941.",
    "[20]": "[20] 李斌,杨宁,周超.基于ESP8266的低成本物联网环境监测节点设计[J].传感器与微系统,2021,40(3):112-115.",
}

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    for key, new_text in new_refs.items():
        if t.startswith(key + " ") or t.startswith(key + "\u00a0"):
            p.runs[0].text = new_text
            for j in range(1, len(p.runs)):
                p.runs[j].text = ""
            print(f"Replaced {key} at para {i}")
            break

doc.save(doc_path)
print("Done! References updated in docx.")
