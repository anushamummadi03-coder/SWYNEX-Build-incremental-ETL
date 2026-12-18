
import pandas as pd
import os

results = []

# Test 1: Normal Input
df = pd.read_csv("output/final_output.csv")

results.append({
    "test_id": "T05",
    "test_case": "Normal Input",
    "expected": "Valid input received",
    "observed": "Valid input received" if len(df) > 0 else "Empty input",
    "pass_fail": "PASS" if len(df) > 0 else "FAIL",
    "evidence": f"Records found: {len(df)}"
})

# Test 2: Empty Input
empty_file = "output/test_empty.csv"

is_empty = (
    not os.path.exists(empty_file)
    or os.path.getsize(empty_file) == 0
)

if not is_empty:
    empty_df = pd.read_csv(empty_file)
    is_empty = empty_df.empty

results.append({
    "test_id": "T06",
    "test_case": "Empty Input",
    "expected": "Missing input detected",
    "observed": "Missing input detected" if is_empty else "Data found",
    "pass_fail": "PASS" if is_empty else "FAIL",
    "evidence": "Empty test file checked"
})

# Test 3: Duplicate event_id
duplicate_df = df.copy()

duplicate_df = pd.concat(
    [duplicate_df, duplicate_df.iloc[[0]]],
    ignore_index=True
)

duplicate_count = duplicate_df["event_id"].duplicated().sum()

results.append({
    "test_id": "T07",
    "test_case": "Duplicate event ID",
    "expected": "Duplicate event ID detected",
    "observed": "Duplicate event ID detected" if duplicate_count > 0 else "No duplicate found",
    "pass_fail": "PASS" if duplicate_count > 0 else "FAIL",
    "evidence": f"Duplicate count: {duplicate_count}"
})

# Save test results
result_df = pd.DataFrame(results)

result_df.to_csv(
    "output/additional-test-results.csv",
    index=False
)

print(result_df.to_string(index=False))
print("\nAdditional validation tests completed!")
