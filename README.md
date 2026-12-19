# Build Incremental ETL Pipeline

## Project Overview
This project implements an incremental ETL pipeline using Python and Pandas. It processes retail practice data using an updated_at watermark and performs upsert operations based on order_id.

## Technologies Used
- Python 3.13
- Pandas
- VS Code
- CSV Files

## Project Structure
- data/ – Original input CSV files
- src/ – Python ETL and validation scripts
- output/ – Processed data and validation results
- docs/ – Task brief and learning guide documents

## ETL Workflow
1. Read the original practice dataset.
2. Split 160 records into 120 baseline records and 40 incremental records.
3. Identify the watermark using updated_at.
4. Filter incremental records using the watermark.
5. Perform upsert operations using order_id.
6. Validate the final output.
7. Save validation results.

## Validation Results
- T01: Normal input – PASS
- T02: Empty input – PASS
- T03: Duplicate event_id – PASS

## Execution Commands

```bash
py src/incremental_etl.py
py src/upsert_data.py
py src/validate_etl.py
```

## Assumptions and Limitations
- The practice dataset contains 160 synthetic records.
- The dataset is split into baseline and incremental batches for simulation.
- updated_at is used as the watermark column.
- order_id is used as the upsert key.
- Incremental data is simulated from the supplied dataset.
- All processing is performed locally using CSV files.

## Conclusion
The incremental ETL pipeline was implemented successfully. The final output contains 160 records, and all three validation tests passed.

## Day 3 – Warehouse Table Validation

### Objective
Validate warehouse tables by checking row counts, amount sums, duplicate keys, and replay consistency.

### Tools Used
- Python
- Pandas
- SQL
- Visual Studio Code

### Validation Results

| Test | Description | Result |
|---|---|---|
| T01 | Row Count Validation | PASS |
| T02 | Amount Sum Validation | PASS |
| T03 | Duplicate event_id | PASS |
| T04 | Duplicate order_id | PASS |
| T05 | Normal Input | PASS |
| T06 | Empty Input | PASS |
| T07 | Duplicate event ID | PASS |
| T08 | Replay Validation | PASS |

### Key Results
- Total Records: 160
- Total Amount: 83,009
- Duplicate event_id: 0
- Duplicate order_id: 0
- Replay Test: Output unchanged

### Files Created
- `src/validate_warehouse.py`
- `src/test_validation_cases.py`
- `sql/warehouse_validation.sql`
- `output/warehouse-validation-results.csv`
- `output/additional-test-results.csv`

### Conclusion
Successfully completed warehouse table validation using Python and Pandas. All validation tests passed, and replay testing confirmed that the output remained unchanged.

Note: SQL validation queries were prepared but not executed against a database.

## Day 4 – Document Pipeline Recovery

### Objective
Demonstrate recovery from partial pipeline runs and late-arriving events.

### Implementation
- Processed 80 records as a partial run.
- Recovered the remaining 80 records.
- Added one synthetic late-arriving event.
- Checked duplicate event IDs.
- Saved the recovered output.

### Validation
Performed three validation tests:
- T01: Normal recovery – PASS
- T02: Missing input – PASS
- T03: Duplicate event ID – PASS

### Output Files
- `output/recovered-data.csv`
- `output/validation-results.csv`
- `output/recovery_runbook.md`

### Final Result
Successfully recovered 160 original records and processed one synthetic late event, producing 161 records.

### Tools
Python, Pandas, VS Code.