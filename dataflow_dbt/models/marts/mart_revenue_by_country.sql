SELECT
    c.country,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.total_amount) AS total_revenue,
    AVG(o.total_amount) AS average_order_value

FROM {{ ref('stg_orders') }} o

JOIN {{ ref('stg_customers') }} c
    ON o.customer_id = c.customer_id

WHERE LOWER(o.status) = 'completed'

GROUP BY c.country