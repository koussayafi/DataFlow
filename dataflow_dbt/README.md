\# DataFlow - dbt Transformation Layer



This directory contains the dbt project used to transform

staging data into analytical data marts.



\## Architecture



Source Tables (PostgreSQL)

&#x20;       |

&#x20;       v

Staging Models (Views)

&#x20;       |

&#x20;       v

Analytical Marts (Tables)



\## Staging Models



\- stg\_customers

\- stg\_products

\- stg\_orders



\## Data Marts



\- mart\_customer\_analysis

\- mart\_revenue\_by\_country

\- mart\_revenue\_by\_category



\## Data Quality



The project includes:



\- Unique tests

\- Not null tests

\- Referential integrity tests

\- Model-level validation tests



\## Execution



Install dbt:



&#x20;   pip install dbt-postgres



Run transformations:



&#x20;   dbt run



Run data quality tests:



&#x20;   dbt test



Generate documentation:



&#x20;   dbt docs generate



Serve documentation:



&#x20;   dbt docs serve

