-- Analyze shipping costs by order status

SELECT
    o.order_status,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(i.freight_value), 2) AS total_shipping,
    ROUND(AVG(i.freight_value), 2) AS avg_shipping_per_item
FROM orders AS o
INNER JOIN order_items AS i
    ON o.order_id = i.order_id
GROUP BY o.order_status
ORDER BY total_shipping DESC;