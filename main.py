import os

LINE = "fix: friday's deploy passed 412 tests; test 413 was monday"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
