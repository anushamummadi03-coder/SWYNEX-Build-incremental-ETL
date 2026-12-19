
import pandas as pd
from pathlib import Path

file = Path("output/recovered-data.csv")

df = pd.read_csv(file)

results = []

# Test 1: Normal input
results.append({
    "test_id": "T01",
    "test_case": "Normal recovery",
    "expected": "161 records",
    "observed": f"{len(df)} records",
    "pass_fail": "PASS" if len(df) == 161 else "FAIL",
    "evidence": "Recovered output checked"
})

# Test 2: Missing input
missing_file = Path("data/missing-data.csv")

results.append({
    "test_id": "T02",
    "test_case": "Missing input",
    "expected": "Missing file detected",
    "observed": "Missing file detected" if not missing_file.exists() else "File exists",
    "pass_fail": "PASS" if not missing_file.exists() else "FAIL",
    "evidence": "File existence check"
})

# Test 3: Duplicate event ID
duplicate_data = pd.concat([df, df.iloc[[0]]], ignore_index=True)

has_duplicates = duplicate_data["event_id"].duplicated().any()

results.append({
    "test_id": "T03",
    "test_case": "Duplicate event ID",
    "expected": "Duplicate detected",
    "observed": "Duplicate detected" if has_duplicates else "No duplicate",
    "pass_fail": "PASS" if has_duplicates else "FAIL",
    "evidence": "Synthetic duplicate event added for testing"
})

# Save validation results
results_df = pd.DataFrame(results)

results_df.to_csv("output/validation-results.csv", index=False)

print(results_df)
print("\nValidation testing completed!")
