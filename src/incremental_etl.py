
import pandas as pd

# Read original data
df = pd.read_csv("data/practice-data.csv")

# Sort records by updated_at
df["updated_at"] = pd.to_datetime(df["updated_at"], utc=True)
df = df.sort_values("updated_at")

# Split into baseline and incremental data
baseline = df.iloc[:120].copy()
incremental = df.iloc[120:].copy()

# Find the latest timestamp in baseline
watermark = baseline["updated_at"].max()

# Select records newer than the watermark
new_records = incremental[
    incremental["updated_at"] > watermark
].copy()

# Save output files
baseline.to_csv("output/baseline.csv", index=False)
incremental.to_csv("output/incremental_input.csv", index=False)
new_records.to_csv("output/incremental_after_watermark.csv", index=False)

# Save watermark
with open("output/watermark.txt", "w") as file:
    file.write(watermark.isoformat())

print("Watermark:", watermark)
print("Baseline records:", len(baseline))
print("Incremental records:", len(incremental))
print("Records after watermark:", len(new_records))
print("Watermark processing completed successfully!")
