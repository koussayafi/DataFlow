# DataFlow - End-to-End Data Engineering Platform
**A complete data engineering project covering data extraction, transformation, orchestration, warehousing, data quality and business intelligence.**

## Project Overview

DataFlow is an end-to-end data engineering platform designed to process e-commerce data from raw CSV files into an analytical PostgreSQL Data Warehouse.

The project combines a Python ETL pipeline, PostgreSQL, Docker, Apache Airflow, dbt and Power BI to demonstrate a complete data engineering workflow.

## Dashboard Preview

![DataFlow Power BI Dashboard](powerbi/screenshots/Tableau%20de%20bord%20DataFlow%20_%20aper%C3%A7u%20des%20ventes.png)

The dashboard provides an overview of:
- Total revenue
- Completed orders
- Customer performance
- Revenue by country
- Revenue by product category

## Architecture

```text
       CSV SOURCE FILES
              |
              v
       PYTHON ETL PIPELINE
       - Extraction
       - Data Quality
       - Transformation
              |
              v
       POSTGRESQL STAGING
              |
              v
       DATA WAREHOUSE
       - Dimension Tables
       - Fact Table
              |
              v
          dbt MODELS
       - Staging Views
       - Analytical Marts
       - Data Tests
              |
              v
        POWER BI DASHBOARD
```

**Orchestration:** Apache Airflow executes the Python ETL pipeline through Docker.

## Technologies

| Category | Technologies |
|---|---|
| Programming | Python |
| Database | PostgreSQL |
| Data Transformation | SQL, dbt |
| Orchestration | Apache Airflow |
| Containerization | Docker |
| Business Intelligence | Power BI |
| Version Control | Git, GitHub |

## Key Features

### 1. Python ETL Pipeline
- Extract data from CSV files.
- Clean and transform source records.
- Validate data quality.
- Identify and separate rejected records.
- Load validated data into PostgreSQL.
- Handle database transactions and conflicts.

### 2. Data Warehouse

The PostgreSQL database contains two main schemas.

**Staging**
- customers
- products
- orders

**Data Warehouse**
- dim_customer
- dim_product
- dim_date
- fact_orders

The warehouse follows a Star Schema architecture.

### 3. Docker

The ETL pipeline is containerized using Docker to provide a reproducible execution environment.

### 4. Apache Airflow

Airflow orchestrates the ETL execution using a dedicated DAG and DockerOperator.

### 5. dbt Transformation Layer

The dbt project transforms staging data into analytical models.

**Staging models**
- stg_customers
- stg_products
- stg_orders

**Data marts**
- mart_customer_analysis
- mart_revenue_by_country
- mart_revenue_by_category

**Data quality:** 16 dbt tests successfully passed, including uniqueness, not-null and referential integrity checks.

### 6. Power BI

An interactive dashboard presents business metrics and analytical insights based on the dbt data marts.

## Analytical Results

Based on the sample dataset:

| Metric | Result |
|---|---:|
| Customers | 5 |
| Products | 5 |
| Source orders | 6 |
| Completed orders | 4 |
| Completed revenue | 5,210 |

Revenue is analyzed by country, product category and customer.

## Project Structure

```text
DataFlow/
â”œâ”€â”€ airflow/
â”‚   â””â”€â”€ dags/
â”œâ”€â”€ data/
â”‚   â””â”€â”€ raw/
â”œâ”€â”€ dataflow_dbt/
â”‚   â””â”€â”€ models/
â”‚       â”œâ”€â”€ staging/
â”‚       â””â”€â”€ marts/
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ screenshots/
â”œâ”€â”€ powerbi/
â”‚   â””â”€â”€ screenshots/
â”œâ”€â”€ scripts/
â”‚   â”œâ”€â”€ extract.py
â”‚   â”œâ”€â”€ transform.py
â”‚   â”œâ”€â”€ quality.py
â”‚   â”œâ”€â”€ load.py
â”‚   â””â”€â”€ main.py
â”œâ”€â”€ sql/
â”œâ”€â”€ Dockerfile
â”œâ”€â”€ docker-compose.yaml
â”œâ”€â”€ requirements.txt
â””â”€â”€ README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- PostgreSQL
- Docker Desktop
- Git

### 1. Clone the repository

```bash
git clone https://github.com/koussayafi/DataFlow.git
cd DataFlow
```

### 2. Install Python dependencies

```bash
python -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=host.docker.internal
DB_PORT=5432
DB_NAME=dataflow_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Update the values according to your PostgreSQL configuration.

### 4. Build and run the ETL container

```bash
docker build -t dataflow-etl .
docker run --rm --env-file .env dataflow-etl
```

### 5. Start Airflow

```bash
docker compose up -d
```

Access the Airflow interface:

```text
http://localhost:8081
```

### 6. Run dbt transformations

Activate your dbt virtual environment, configure the PostgreSQL connection in your dbt profile, then execute:

```bash
cd dataflow_dbt
dbt debug
dbt run
dbt test
```

## Author

**Engineering Student â€” ERP & Business Intelligence**

Interested in Data Engineering, Business Intelligence, Data Analytics and modern data platforms.

GitHub: [@koussayafi](https://github.com/koussayafi)