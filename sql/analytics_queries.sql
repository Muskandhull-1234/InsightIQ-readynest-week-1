USE insightiq_db;

-- 1. Core KPIs
SELECT
    COUNT(order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS total_quantity,
    SUM(sales) AS total_revenue,
    ROUND(AVG(sales), 2) AS avg_order_value
FROM sales_orders;

-- 2. Region + Segment revenue with JOIN
SELECT
    s.region,
    c.segment,
    COUNT(s.order_id) AS orders_count,
    SUM(s.sales) AS total_sales
FROM sales_orders s
JOIN customers_dim c ON s.customer_id = c.customer_id
GROUP BY s.region, c.segment
ORDER BY total_sales DESC;

-- 3. Region share % using CTE + Window Function
WITH region_rev AS (
    SELECT region, SUM(sales) AS revenue
    FROM sales_orders
    GROUP BY region
)
SELECT
    region,
    revenue,
    RANK() OVER (ORDER BY revenue DESC) AS revenue_rank,
    ROUND((revenue * 100.0) / SUM(revenue) OVER (), 2) AS revenue_share_pct
FROM region_rev;