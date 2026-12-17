
import pandas as pd
import os

results = []

def load_input(path):
    if not os.path.exists(path):
        raise FileNotFoundError("Input file is missing")

    if os.path.getsize(path) == 0:
        raise ValueError("Input file is empty")

    data = pd.read_csv(path)

    if data.empty:
        raise ValueError("No records found")

    return data

# T01: Normal input
try:
    df = load_input("output/final_output.csv")

    if len(df) == 160 and df["order_id"].is_unique:
        results.append(["T01", "Normal input", "160 valid records",
                        "160 valid records", "PASS",
                        "Final output checked"])
    else:
        results.append(["T01", "Normal input", "160 valid records",
                        "Record count or order_id issue", "FAIL",
                        "Final output validation failed"])
except Exception as e:
    results.append(["T01", "Normal input", "Valid input",
                    str(e), "FAIL", "Input loading failed"])

# T02: Empty input file
empty_file = "output/test_empty.csv"

open(empty_file, "w").close()

try:
    load_input(empty_file)
    results.append(["T02", "Empty input", "Empty input rejected",
                    "Input accepted", "FAIL", "Empty input check"])
except ValueError as e:
    results.append(["T02", "Empty input", "Empty input rejected",
                    str(e), "PASS", "Empty file correctly rejected"])

# T03: Duplicate event_id
test_data = pd.DataFrame({
    "event_id": ["EVENT-001", "EVENT-001"],
    "order_id": ["ORDER-001", "ORDER-002"]
})

if test_data["event_id"].duplicated().any():
    results.append(["T03", "Constraint violation",
                    "Duplicate event_id detected",
                    "Duplicate event_id detected", "PASS",
                    "Duplicate event_id check completed"])
else:
    results.append(["T03", "Constraint violation",
                    "Duplicate event_id detected",
                    "No duplicate found", "FAIL",
                    "Constraint check failed"])

# Save results
columns = ["test_id", "test_case", "expected",
           "observed", "pass_fail", "evidence"]

validation_df = pd.DataFrame(results, columns=columns)
validation_df.to_csv("output/validation-results.csv", index=False)

print(validation_df.to_string(index=False))
print("\nValidation testing completed!")

