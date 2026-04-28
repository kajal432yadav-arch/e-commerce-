-- ============================================================
-- E-COMMERCE DATA ANALYTICS QUERIES
-- Demonstrating: Joins, CTEs, Window Functions, and Aggregations
-- ============================================================

-- 1. Monthly Revenue and Growth Rate
-- Calculates total revenue per month and the percentage growth from the previous month.
WITH MonthlyRevenue AS (
    SELECT 
        DATE_TRUNC('month', order_date) AS order_month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY 1
)
SELECT 
    order_month,
    revenue,
    LAG(revenue) OVER (ORDER BY order_month) AS prev_month_revenue,
    ROUND(((revenue - LAG(revenue) OVER (ORDER BY order_month)) / LAG(revenue) OVER (ORDER BY order_month)) * 100, 2) AS growth_percentage
FROM MonthlyRevenue;


-- 2. Top 5 Customers by Revenue in Each Country
-- Uses Window Functions (DENSE_RANK) to find top spenders per country.
WITH CustomerSpending AS (
    SELECT 
        c.country,
        c.customer_id,
        SUM(o.total_amount) AS total_spent
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    GROUP BY 1, 2
),
RankedCustomers AS (
    SELECT 
        *,
        DENSE_RANK() OVER (PARTITION BY country ORDER BY total_spent DESC) as rank
    FROM CustomerSpending
)
SELECT * FROM RankedCustomers WHERE rank <= 5;


-- 3. Product Stickiness (Repeat Purchase Rate)
-- Identifies which products are frequently bought by the same customers.
SELECT 
    product_id,
    COUNT(DISTINCT customer_id) as unique_customers,
    COUNT(order_id) as total_orders,
    ROUND(CAST(COUNT(order_id) AS FLOAT) / COUNT(DISTINCT customer_id), 2) as purchase_frequency
FROM orders
GROUP BY product_id
HAVING COUNT(DISTINCT customer_id) > 5
ORDER BY purchase_frequency DESC;


-- 4. Customer Lifetime Value (CLV) Preview
-- Simple CLV calculation based on total spent to date.
SELECT 
    c.customer_id,
    c.country,
    MIN(o.order_date) as first_purchase,
    MAX(o.order_date) as latest_purchase,
    DATEDIFF(day, MIN(o.order_date), MAX(o.order_date)) as customer_tenure_days,
    SUM(o.total_amount) as total_revenue
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY 1, 2
ORDER BY total_revenue DESC;
