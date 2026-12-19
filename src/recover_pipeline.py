
import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/practice-data.csv")
output_file = Path("output/recovered-data.csv")

# Read original data
df = pd.read_csv(input_file)

print("Total input records:", len(df))

# Step 1: Simulate a partial pipeline run
partial_data = df.iloc[:80].copy()
partial_data.to_csv(output_file, index=False)

print("Partial run completed: 80 records processed.")

# Step 2: Recover remaining records
processed_data = pd.read_csv(output_file)

processed_ids = set(processed_data["event_id"])

remaining_data = df[~df["event_id"].isin(processed_ids)]

recovered_data = pd.concat(
    [processed_data, remaining_data],
    ignore_index=True
)

print("Recovered records:", len(remaining_data))

# Step 3: Create a synthetic late event
late_event = pd.DataFrame([{
    "event_id": "EVENT-LATE-001",
    "order_id": "ORDER-LATE-001",
    "updated_at": "2026-01-01T07:30:00Z",
    "region": "North",
    "amount": 500,
    "status": "open"
}])

# Process late event without duplicating event_id
if late_event.iloc[0]["event_id"] not in set(recovered_data["event_id"]):
    recovered_data = pd.concat(
        [recovered_data, late_event],
        ignore_index=True
    )

# Save recovered output
recovered_data.to_csv(output_file, index=False)

print("Late event processed successfully.")
print("Final total records:", len(recovered_data))
print("Recovery completed successfully!")
