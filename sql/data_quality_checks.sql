USE insightiq_db;

-- 1. Duplicate order_id check
SELECT order_id, COUNT(*) AS dup_count
FROM sales_orders
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 2. Missing / invalid values check
SELECT *
FROM sales_orders
WHERE order_date IS NULL
   OR region IS NULL
   OR category IS NULL
   OR quantity <= 0
   OR sales < 0;

-- 3. Orphan customer check (JOIN audit)
SELECT s.order_id, s.customer_id
FROM sales_orders s
LEFT JOIN customers_dim c ON s.customer_id = c.customer_id
WHERE c.customer_id IS NULL;