
import os
import psycopg2
from dotenv import load_dotenv
from schema_profiler import profile_dataset, print_profile
from extract import extract_all_csv
from config_loader import load_config

from transform import (
    transform_customers,
    transform_products,
    transform_orders,
    transform_dataset
)

from quality import (
    validate_customers,
    validate_products,
    validate_orders,
    validate_dataset
)

from load import load_data, load_to_postgres


load_dotenv()


def run_pipeline():

    print("\n========== DATAFLOW ETL ==========\n")
    # LOAD CONFIGURATION
    print("\n========== CONFIGURATION ==========\n")

    config = load_config()

    # 1. EXTRACT

    print("\n========== EXTRACTION ==========\n")

    datasets = extract_all_csv()

    required_datasets = [
        "customers",
        "products",
        "orders"
    ]

    missing_datasets = [
        name for name in required_datasets
        if name not in datasets
    ]

    if missing_datasets:
        raise ValueError(
            f"Missing required datasets: {missing_datasets}"
        )

    customers = datasets["customers"]
    products = datasets["products"]
    orders = datasets["orders"]

        # 1.1 SCHEMA PROFILING

    print("\n========== SCHEMA PROFILING ==========\n")

    for dataset_name, dataset in datasets.items():

        profile = profile_dataset(dataset)

        print_profile(dataset_name, profile)

    # 2. DATA QUALITY

    print("\n========== DATA QUALITY ==========\n")

    valid_customers, rejected_customers = validate_customers(
        customers,
        config["customers"]
    )

    valid_products, rejected_products = validate_products(
        products,
        config["products"]
    )


    valid_orders, rejected_orders = validate_orders(
        orders,
        valid_customers,
        valid_products,
        config["orders"]
    )

    # 3. TRANSFORMATION

    print("\n========== TRANSFORMATION ==========\n")

    customers = transform_customers(
        valid_customers,
        config["customers"]["transformations"]
    )

    products = transform_products(
        valid_products,
        config["products"]["transformations"]
    )

    orders = transform_orders(
        valid_orders,
        config["orders"]["transformations"]
    )

    # 3.1 GENERIC DATASET PROCESSING

    print("\n========== ADDITIONAL DATASETS ==========\n")

    additional_valid = {}
    additional_rejected = {}

    for dataset_name, dataset_config in config.items():

        # Skip the three datasets already handled
        if dataset_name in ["customers", "products", "orders"]:
            continue

    print(f"\n[DATASET] Processing: {dataset_name}")

    # Data Quality
    valid_data, rejected_data = validate_dataset(
        datasets[dataset_name],
        dataset_config
    )

    # Transformation
    transformed_data = transform_dataset(
        valid_data,
        dataset_config.get("transformations", {}),
        dataset_name
    )

    additional_valid[dataset_name] = transformed_data
    additional_rejected[dataset_name] = rejected_data

    # 4. POSTGRESQL LOADING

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

    # 5. EXPORT VALID DATA

    print("\n========== LOADING VALID DATA ==========\n")

    load_data(customers, "customers_clean.csv")
    load_data(products, "products_clean.csv")
    load_data(orders, "orders_clean.csv")
    # Export additional datasets

    for dataset_name, data in additional_valid.items():

        load_data(
            data,
            f"{dataset_name}_clean.csv"
        )

    # 6. SAVE REJECTED DATA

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

    # Export rejected additional datasets

    for dataset_name, data in additional_rejected.items():

        load_data(
            data,
            f"{dataset_name}_rejected.csv",
            "rejected"
        )
    
    # 7. QUALITY REPORT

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

    for dataset_name in additional_valid:

        print(f"\n{dataset_name.upper()}")
        print(f"Valid: {len(additional_valid[dataset_name])}")
        print(f"Rejected: {len(additional_rejected[dataset_name])}")

    total_rejected = (
        len(rejected_customers)
        + len(rejected_products)
        + len(rejected_orders)
    )

    print("\nTotal rejected records:", total_rejected)

    print("\n========== PIPELINE FINISHED ==========\n")


if __name__ == "__main__":
    run_pipeline()
