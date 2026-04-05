import pandas as pd
import os

log_file = "app.log"
output_file = "data/processed_logs.csv"

data = []

with open(log_file, "r") as f:
    for line in f:
        parts = line.strip().split(" | ")

        if len(parts) == 3:
            timestamp, level, message = parts
        else:
            continue

        data.append({
            "timestamp": timestamp,
            "level": level,
            "message": message
        })

df = pd.DataFrame(data)

if not df.empty:
    df["timestamp"] = pd.to_datetime(df["timestamp"])

os.makedirs("data", exist_ok=True)

df.to_csv(output_file, index=False)

print("Processed rows:", len(df))