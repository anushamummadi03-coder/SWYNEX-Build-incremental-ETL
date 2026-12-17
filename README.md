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