SELECT
    p.category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.quantity) AS total_quantity_sold,
    SUM(o.total_amount) AS total_revenue,
    AVG(o.total_amount) AS average_order_value

FROM {{ ref('stg_orders') }} o

JOIN {{ ref('stg_products') }} p
    ON o.product_id = p.product_id

WHERE LOWER(o.status) = 'completed'

GROUP BY p.category
