SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.country,

    COUNT(o.order_id) AS total_orders,

    COALESCE(SUM(o.total_amount), 0) AS total_revenue,

    COALESCE(AVG(o.total_amount), 0) AS average_order_value

FROM {{ ref('stg_customers') }} c

LEFT JOIN {{ ref('stg_orders') }} o
    ON c.customer_id = o.customer_id
    AND LOWER(o.status) = 'completed'

GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.country