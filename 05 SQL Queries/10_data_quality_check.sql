-- Validate data quality before reporting

SELECT 'Duplicate order IDs' AS quality_check,
       COUNT(order_id) - COUNT(DISTINCT order_id) AS issues
FROM orders

UNION ALL

SELECT 'Missing order IDs', COUNT(*)
FROM orders
WHERE order_id IS NULL

UNION ALL

SELECT 'Missing delivery dates', COUNT(*)
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NULL

UNION ALL

SELECT 'Negative delivery times', COUNT(*)
FROM orders
WHERE julianday(order_delivered_customer_date) <
      julianday(order_purchase_timestamp)

UNION ALL

SELECT 'Negative shipping charges', COUNT(*)
FROM order_items
WHERE freight_value < 0

UNION ALL

SELECT 'Invalid review scores', COUNT(*)
FROM order_reviews
WHERE review_score NOT BETWEEN 1 AND 5;