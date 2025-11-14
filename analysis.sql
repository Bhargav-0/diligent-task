-- Customer/product performance report
SELECT
    c.name AS customer_name,
    p.name AS product_name,
    p.category,
    COALESCE(r.rating, 'N/A') AS rating,
    SUM(oi.quantity) AS quantity_purchased,
    SUM(oi.subtotal) AS total_spent
FROM customers AS c
JOIN orders AS o
    ON o.customer_id = c.customer_id
JOIN order_items AS oi
    ON oi.order_id = o.order_id
JOIN products AS p
    ON p.product_id = oi.product_id
LEFT JOIN reviews AS r
    ON r.customer_id = c.customer_id
   AND r.product_id = p.product_id
GROUP BY
    c.name,
    p.name,
    p.category,
    r.rating
ORDER BY
    total_spent DESC,
    c.name,
    p.name;

