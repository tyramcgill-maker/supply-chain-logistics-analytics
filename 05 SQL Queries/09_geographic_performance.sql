-- Analyze delivery performance by customer state

SELECT
    c.customer_state AS state,
    COUNT(*) AS delivered_orders,

    ROUND(AVG(
        julianday(o.order_delivered_customer_date) -
        julianday(o.order_purchase_timestamp)
    ), 2) AS average_delivery_days,

    ROUND(100.0 * SUM(CASE
        WHEN DATE(o.order_delivered_customer_date) >
             DATE(o.order_estimated_delivery_date)
        THEN 1 ELSE 0
    END) / COUNT(*), 2) AS late_delivery_rate

FROM orders AS o
INNER JOIN customers AS c
    ON o.customer_id = c.customer_id

WHERE o.order_status = 'delivered'
AND o.order_delivered_customer_date IS NOT NULL
AND o.order_estimated_delivery_date IS NOT NULL

GROUP BY c.customer_state
ORDER BY average_delivery_days DESC;