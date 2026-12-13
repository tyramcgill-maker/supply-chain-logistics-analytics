-- Calculate the percentage of late deliveries

SELECT COUNT(*) AS total_deliveries,

    SUM(CASE
        WHEN DATE(order_delivered_customer_date) >
             DATE(order_estimated_delivery_date)
        THEN 1 ELSE 0
    END) AS late_deliveries,

    ROUND(100.0 * SUM(CASE
        WHEN DATE(order_delivered_customer_date) >
             DATE(order_estimated_delivery_date)
        THEN 1 ELSE 0
    END) / COUNT(*), 2) AS late_delivery_rate

FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL;