
-- Day 3: Warehouse Table Validation

-- T01: Check Total Row Count
SELECT COUNT(*) AS total_records
FROM warehouse;

-- T02: Check Total Amount
SELECT SUM(amount) AS total_amount
FROM warehouse;

-- T03: Check Duplicate Event IDs
SELECT event_id, COUNT(*) AS duplicate_count
FROM warehouse
GROUP BY event_id
HAVING COUNT(*) > 1;

-- T04: Check Duplicate Order IDs
SELECT order_id, COUNT(*) AS duplicate_count
FROM warehouse
GROUP BY order_id
HAVING COUNT(*) > 1;
