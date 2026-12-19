# Recovery Runbook – Day 4

## 1. Project Overview
This project demonstrates recovery from partial pipeline runs and late-arriving events using Python and Pandas.

## 2. Input Details
- Input file: practice-data.csv
- Total original records: 160
- Total fields: 6
- Fields: event_id, order_id, updated_at, region, amount, status.

## 3. Tools Used
- Python
- Pandas
- VS Code

## 4. Recovery Process
1. Read the original input data.
2. Process the first 80 records.
3. Simulate a partial pipeline failure.
4. Identify already processed event IDs.
5. Recover the remaining 80 records.
6. Add a synthetic late-arriving event.
7. Save the final recovered output.

## 5. Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal recovery | PASS |
| T02 | Missing input | PASS |
| T03 | Duplicate event ID | PASS |

## 6. Final Output
- Original records: 160
- Recovered records: 80
- Synthetic late event: 1
- Final records: 161

## 7. Assumptions
- Event IDs are unique identifiers.
- The late event is a synthetic example.
- The original input file remains unchanged.

## 8. Limitations
- This is a simulated recovery project.
- No real production pipeline is used.
- Recovery is demonstrated using local CSV files.
- Advanced automatic retry and checkpoint management are not implemented.

## 9. Conclusion
Successfully demonstrated partial pipeline recovery, duplicate event detection, and late event processing using Python and Pandas.