
import pandas as pd
import os

# Load final warehouse output
file_path = "output/final_output.csv"
df = pd.read_csv(file_path)

# Expected values
expected_rows = 160
expected_amount = 83009

# Validation results
results = []

# Test 1: Row Count
observed_rows = len(df)
results.append({
    "test_id": "T01",
    "test_case": "Row Count Validation",
    "expected": expected_rows,
    "observed": observed_rows,
    "pass_fail": "PASS" if observed_rows == expected_rows else "FAIL",
    "evidence": "Total records checked"
})

# Test 2: Amount Sum
observed_amount = df["amount"].sum()
results.append({
    "test_id": "T02",
    "test_case": "Amount Sum Validation",
    "expected": expected_amount,
    "observed": observed_amount,
    "pass_fail": "PASS" if observed_amount == expected_amount else "FAIL",
    "evidence": "Total amount calculated"
})

# Test 3: Duplicate event_id
duplicate_events = df["event_id"].duplicated().sum()
results.append({
    "test_id": "T03",
    "test_case": "Duplicate event_id",
    "expected": 0,
    "observed": duplicate_events,
    "pass_fail": "PASS" if duplicate_events == 0 else "FAIL",
    "evidence": "Duplicate event IDs checked"
})

# Test 4: Duplicate order_id
duplicate_orders = df["order_id"].duplicated().sum()
results.append({
    "test_id": "T04",
    "test_case": "Duplicate order_id",
    "expected": 0,
    "observed": duplicate_orders,
    "pass_fail": "PASS" if duplicate_orders == 0 else "FAIL",
    "evidence": "Duplicate order IDs checked"
})

# Save validation report
os.makedirs("output", exist_ok=True)
result_df = pd.DataFrame(results)
result_df.to_csv(
    "output/warehouse-validation-results.csv",
    index=False
)

print(result_df.to_string(index=False))
print("\nWarehouse validation completed!")
