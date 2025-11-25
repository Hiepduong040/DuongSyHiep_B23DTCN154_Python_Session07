# Bài 8
import os
import json
import pandas as pd
import re

folder = "logs"
records = []

pattern = re.compile(r"log_(\d{4}-\d{2}-\d{2})\.json")

for filename in os.listdir(folder):
    match = pattern.match(filename)
    if not match:
        continue
    date = pd.to_datetime(match.group(1))
    
    filepath = os.path.join(folder, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    records.append({
        "date": date,
        "user": data.get("user"),
        "action": data.get("action"),
        "duration": data.get("duration", 0)
    })

df = pd.DataFrame(records)
report = df.groupby("date")["duration"].sum().reset_index()

report.to_csv("duration_report.csv", index=False)

print(report)