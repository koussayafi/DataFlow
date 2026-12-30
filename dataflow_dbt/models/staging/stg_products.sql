SELECT
    product_id,
    TRIM(product_name) AS product_name,
    TRIM(category) AS category,
    CAST(price AS NUMERIC(10, 2)) AS price

FROM {{ source('dataflow', 'products') }}