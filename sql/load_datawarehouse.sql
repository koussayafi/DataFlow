
-- =========================================
-- DATAFLOW - LOAD DATA WAREHOUSE
-- =========================================


-- 1. LOAD CUSTOMERS
INSERT INTO dw.dim_customer (
    customer_id,
    first_name,
    last_name,
    email,
    country
)
SELECT
    customer_id,
    first_name,
    last_name,
    email,
    country
FROM staging.customers

ON CONFLICT (customer_id)
DO UPDATE SET
    first_name = EXCLUDED.first_name,
    last_name = EXCLUDED.last_name,
    email = EXCLUDED.email,
    country = EXCLUDED.country;


-- 2. LOAD PRODUCTS
INSERT INTO dw.dim_product (
    product_id,
    product_name,
    category,
    price
)
SELECT
    product_id,
    product_name,
    category,
    price
FROM staging.products

ON CONFLICT (product_id)
DO UPDATE SET
    product_name = EXCLUDED.product_name,
    category = EXCLUDED.category,
    price = EXCLUDED.price;


-- 3. GENERATE DATE DIMENSION
INSERT INTO dw.dim_date (
    date_key,
    full_date,
    day,
    month,
    year,
    day_name,
    month_name,
    quarter
)
SELECT
    TO_CHAR(d, 'YYYYMMDD')::INTEGER,
    d::DATE,
    EXTRACT(DAY FROM d)::INTEGER,
    EXTRACT(MONTH FROM d)::INTEGER,
    EXTRACT(YEAR FROM d)::INTEGER,
    TRIM(TO_CHAR(d, 'Day')),
    TRIM(TO_CHAR(d, 'Month')),
    EXTRACT(QUARTER FROM d)::INTEGER

FROM GENERATE_SERIES(
    (SELECT MIN(order_date) FROM staging.orders),
    (SELECT MAX(order_date) FROM staging.orders),
    INTERVAL '1 day'
) AS dates(d)

ON CONFLICT (date_key)
DO NOTHING;


-- 4. LOAD FACT TABLE
INSERT INTO dw.fact_orders (
    order_id,
    customer_key,
    product_key,
    date_key,
    quantity,
    unit_price,
    total_amount,
    status
)
SELECT
    o.order_id,
    c.customer_key,
    p.product_key,
    d.date_key,
    o.quantity,
    o.unit_price,
    o.total_amount,
    o.status

FROM staging.orders o

INNER JOIN dw.dim_customer c
    ON o.customer_id = c.customer_id

INNER JOIN dw.dim_product p
    ON o.product_id = p.product_id

INNER JOIN dw.dim_date d
    ON o.order_date = d.full_date

ON CONFLICT (order_id)
DO UPDATE SET
    customer_key = EXCLUDED.customer_key,
    product_key = EXCLUDED.product_key,
    date_key = EXCLUDED.date_key,
    quantity = EXCLUDED.quantity,
    unit_price = EXCLUDED.unit_price,
    total_amount = EXCLUDED.total_amount,
    status = EXCLUDED.status;
