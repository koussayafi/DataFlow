import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
from extract import extract_data
import psycopg2
from getpass import getpass
from transform import (
    transform_customers,
    transform_products,
    transform_orders
)

from quality import (
    validate_customers,
    validate_products,
    validate_orders
)

from load import load_data, load_to_postgres


def run_pipeline():

    print("\n========== DATAFLOW ETL ==========\n")

    # 1. EXTRACT
    customers = extract_data("customers.csv")
    products = extract_data("products.csv")
    orders = extract_data("orders.csv")

    # 2. DATA QUALITY

    print("\n========== DATA QUALITY ==========\n")

    valid_customers, rejected_customers = validate_customers(customers)

    valid_products, rejected_products = validate_products(products)

    valid_orders, rejected_orders = validate_orders(
        orders,
        valid_customers,
        valid_products
    )

    # 3. TRANSFORM

    print("\n========== TRANSFORMATION ==========\n")

    customers = transform_customers(valid_customers)
    products = transform_products(valid_products)
    orders = transform_orders(valid_orders)

    # 4. LOAD DATA INTO POSTGRESQL

    print("\n========== POSTGRESQL LOADING ==========\n")

    connection = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432"),
    database=os.getenv("DB_NAME", "dataflow_db"),
    user=os.getenv("DB_USER", "postgres"),
    password=os.getenv("DB_PASSWORD")
    )

    try:

        load_to_postgres(
            connection,
            customers,
            products,
            orders
        )

    finally:

        connection.close()
        print("[POSTGRES] Connection closed.")

    # 4. LOAD VALID DATA

    print("\n========== LOADING VALID DATA ==========\n")

    load_data(customers, "customers_clean.csv")
    load_data(products, "products_clean.csv")
    load_data(orders, "orders_clean.csv")

    # 5. SAVE REJECTED DATA

    print("\n========== REJECTED DATA ==========\n")

    load_data(
        rejected_customers,
        "customers_rejected.csv",
        "rejected"
    )

    load_data(
        rejected_products,
        "products_rejected.csv",
        "rejected"
    )

    load_data(
        rejected_orders,
        "orders_rejected.csv",
        "rejected"
    )

    # 6. QUALITY SUMMARY

    print("\n========== QUALITY REPORT ==========\n")

    print("CUSTOMERS")
    print("Valid:", len(customers))
    print("Rejected:", len(rejected_customers))

    print("\nPRODUCTS")
    print("Valid:", len(products))
    print("Rejected:", len(rejected_products))

    print("\nORDERS")
    print("Valid:", len(orders))
    print("Rejected:", len(rejected_orders))

    total_rejected = (
        len(rejected_customers)
        + len(rejected_products)
        + len(rejected_orders)
    )

    print("\nTotal rejected records:", total_rejected)

    print("\n========== PIPELINE FINISHED ==========\n")


if __name__ == "__main__":
    run_pipeline()
