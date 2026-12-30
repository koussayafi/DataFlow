SELECT
    order_id,
    customer_id,
    product_id,
    CAST(quantity AS INTEGER) AS quantity,
    CAST(unit_price AS NUMERIC(10, 2)) AS unit_price,
    CAST(order_date AS DATE) AS order_date,
    LOWER(TRIM(status)) AS status,
    CAST(total_amount AS NUMERIC(10, 2)) AS total_amount

FROM {{ source('dataflow', 'orders') }}