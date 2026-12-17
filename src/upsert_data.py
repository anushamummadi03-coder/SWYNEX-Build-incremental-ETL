
import pandas as pd

# Read baseline and incremental data
baseline = pd.read_csv("output/baseline.csv")
incremental = pd.read_csv("output/incremental_after_watermark.csv")

# Combine both datasets
combined = pd.concat([baseline, incremental], ignore_index=True)

# Upsert using order_id
combined = combined.drop_duplicates(
    subset=["order_id"],
    keep="last"
)

# Sort records
combined = combined.sort_values("updated_at")

# Save final output
combined.to_csv("output/final_output.csv", index=False)

print("Upsert completed successfully!")
print("Final total records:", len(combined))
print("Unique order IDs:", combined["order_id"].nunique())
