
# DataFlow – End-to-End Data Engineering Platform

## Overview

DataFlow is an end-to-end data engineering project
designed to extract, validate, transform and load
e-commerce data into a PostgreSQL Data Warehouse.

The project implements a Python ETL pipeline,
data quality validation and a Star Schema architecture.

## Architecture

CSV Sources
    ↓
Python ETL Pipeline
    ↓
Data Quality Validation
    ↓
Data Transformation
    ↓
PostgreSQL Staging
    ↓
Data Warehouse (Star Schema)
    ↓
SQL Analytics

## Technologies

- Python
- PostgreSQL
- SQL
- psycopg2
- Git and GitHub

## Features

- CSV data extraction
- Data cleaning and transformation
- Data quality validation
- Rejected records management
- PostgreSQL integration
- Star Schema Data Warehouse
- SQL analytical queries

## Database Architecture

### Staging Schema
- customers
- products
- orders

### Data Warehouse Schema
- dim_customer
- dim_product
- dim_date
- fact_orders

## SQL Analytics
![Sales Analysis](docs/screenshots/sales_analysis.png)

## Project Execution

Install the Python dependency:

```bash
pip install psycopg2-binary
```

Run the ETL pipeline:

```bash
python scripts/main.py
```

PostgreSQL must be installed and configured
before running the pipeline.

## Author

Engineering Student – ERP & Business Intelligence
