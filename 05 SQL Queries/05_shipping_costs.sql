-- Analyze shipping costs across order items

SELECT
    COUNT(*) AS total_order_items,
    ROUND(SUM(freight_value), 2) AS total_shipping_cost,
    ROUND(AVG(freight_value), 2) AS average_shipping_per_item,
    ROUND(MIN(freight_value), 2) AS lowest_shipping_cost,
    ROUND(MAX(freight_value), 2) AS highest_shipping_cost
FROM order_items;