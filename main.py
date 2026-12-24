import os

LINE = "Three days home, still zipped shut, guarding your half-eaten airport sandwich and the charger you blame the hotel for stealing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
