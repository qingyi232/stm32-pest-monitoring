# -*- coding: utf-8 -*-
import sys, os, glob
sys.stdout.reconfigure(encoding='utf-8')

base = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料\2：原理图"
for root, dirs, files in os.walk(base):
    for f in files:
        full = os.path.join(root, f)
        size = os.path.getsize(full)
        print(f"{size:>10} bytes  {full}")
