-- Revenue and order metrics
SELECT
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS customers,
    ROUND(SUM(net_revenue), 2) AS net_revenue
FROM ecommerce_orders;

-- Revenue by category
SELECT
    category,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS net_revenue
FROM ecommerce_orders
GROUP BY category
ORDER BY net_revenue DESC;

-- Monthly revenue trend
SELECT
    STRFTIME('%Y-%m', order_date) AS order_month,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS net_revenue
FROM ecommerce_orders
GROUP BY order_month
ORDER BY order_month;

-- Repeat purchase rate
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS orders
    FROM ecommerce_orders
    GROUP BY customer_id
)
SELECT
    ROUND(1.0 * SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END)
          / COUNT(*), 4) AS repeat_customer_rate
FROM customer_orders;
