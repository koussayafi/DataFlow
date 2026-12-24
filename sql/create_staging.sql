
-- =========================================
-- DATAFLOW - STAGING DATABASE
-- =========================================

CREATE SCHEMA IF NOT EXISTS staging;


-- CUSTOMERS
CREATE TABLE IF NOT EXISTS staging.customers (

    customer_id INTEGER PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    country VARCHAR(100)

);


-- PRODUCTS
CREATE TABLE IF NOT EXISTS staging.products (

    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price NUMERIC(10,2) NOT NULL

);


-- ORDERS
CREATE TABLE IF NOT EXISTS staging.orders (

    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(10,2) NOT NULL,
    order_date DATE NOT NULL,
    status VARCHAR(50) NOT NULL,
    total_amount NUMERIC(12,2) NOT NULL,

    CONSTRAINT fk_order_customer
        FOREIGN KEY (customer_id)
        REFERENCES staging.customers(customer_id),

    CONSTRAINT fk_order_product
        FOREIGN KEY (product_id)
        REFERENCES staging.products(product_id)

);
