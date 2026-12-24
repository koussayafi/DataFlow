
-- =========================================
-- DATAFLOW - DATA WAREHOUSE
-- STAR SCHEMA
-- =========================================

CREATE SCHEMA IF NOT EXISTS dw;


-- CUSTOMER DIMENSION
CREATE TABLE IF NOT EXISTS dw.dim_customer (

    customer_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INTEGER UNIQUE NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(255),
    country VARCHAR(100)

);


-- PRODUCT DIMENSION
CREATE TABLE IF NOT EXISTS dw.dim_product (

    product_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id INTEGER UNIQUE NOT NULL,
    product_name VARCHAR(150),
    category VARCHAR(100),
    price NUMERIC(10,2)

);


-- DATE DIMENSION
CREATE TABLE IF NOT EXISTS dw.dim_date (

    date_key INTEGER PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    day INTEGER,
    month INTEGER,
    year INTEGER,
    day_name VARCHAR(20),
    month_name VARCHAR(20),
    quarter INTEGER

);


-- FACT TABLE
CREATE TABLE IF NOT EXISTS dw.fact_orders (

    order_id INTEGER PRIMARY KEY,

    customer_key INTEGER NOT NULL,
    product_key INTEGER NOT NULL,
    date_key INTEGER NOT NULL,

    quantity INTEGER,
    unit_price NUMERIC(10,2),
    total_amount NUMERIC(12,2),
    status VARCHAR(50),

    CONSTRAINT fk_fact_customer
        FOREIGN KEY (customer_key)
        REFERENCES dw.dim_customer(customer_key),

    CONSTRAINT fk_fact_product
        FOREIGN KEY (product_key)
        REFERENCES dw.dim_product(product_key),

    CONSTRAINT fk_fact_date
        FOREIGN KEY (date_key)
        REFERENCES dw.dim_date(date_key)

);
