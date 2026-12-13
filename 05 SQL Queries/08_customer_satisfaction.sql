-- Compare customer satisfaction by delivery performance

SELECT
    CASE
        WHEN DATE(o.order_delivered_customer_date) >
             DATE(o.order_estimated_delivery_date)
        THEN 'Late Delivery'
        ELSE 'On-Time Delivery'
    END AS delivery_performance,

    COUNT(DISTINCT o.order_id) AS reviewed_orders,
    COUNT(*) AS total_reviews,
    ROUND(AVG(r.review_score), 2) AS average_rating

FROM orders AS o
INNER JOIN order_reviews AS r
    ON o.order_id = r.order_id

WHERE o.order_status = 'delivered'
AND o.order_delivered_customer_date IS NOT NULL
AND o.order_estimated_delivery_date IS NOT NULL
AND r.review_score IS NOT NULL

GROUP BY delivery_performance;