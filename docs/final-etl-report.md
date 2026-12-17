# Final ETL Report

## 1. Objective
To build an incremental ETL pipeline using Python and Pandas with watermark-based processing and upsert functionality.

## 2. Input Dataset
- Source file: practice-data.csv
- Total records: 160
- Columns: event_id, order_id, updated_at, region, amount, status

## 3. Data Processing
- Created a baseline dataset containing 120 records.
- Created an incremental input dataset containing 40 records.
- Used updated_at as the watermark column.
- Filtered records newer than the baseline watermark.

## 4. Upsert Process
- Used order_id as the unique key.
- Combined baseline and incremental records.
- Removed duplicate order_id values by keeping the latest record in the combined data.

## 5. Final Output
- Total records: 160
- Unique order IDs: 160
- Output file: final_output.csv

## 6. Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Duplicate event_id | PASS |

## 7. Conclusion
The incremental ETL pipeline was implemented successfully. Watermark processing, upsert logic, and validation tests were completed using the supplied synthetic practice dataset.