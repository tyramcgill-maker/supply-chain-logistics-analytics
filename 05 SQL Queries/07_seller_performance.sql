-- Identify the top 10 sellers by delivered order volume

SELECT
    i.seller_id,
    COUNT(DISTINCT o.order_id) AS delivered_orders,
    COUNT(*) AS total_items,
    ROUND(SUM(i.price), 2) AS total_product_value,
    ROUND(SUM(i.freight_value), 2) AS total_shipping
FROM order_items AS i
INNER JOIN orders AS o
    ON i.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY i.seller_id
ORDER BY delivered_orders DESC
LIMIT 10;