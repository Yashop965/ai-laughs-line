import os

LINE = "My AI suggested I take up gardening. I told it I'm bad at starting things. It said that's exactly why I should start with a spreadsheet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
