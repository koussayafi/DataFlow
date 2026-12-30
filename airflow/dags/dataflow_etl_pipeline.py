
import os
from datetime import datetime

from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator


with DAG(
    dag_id="dataflow_etl_pipeline",
    description="Execute the DataFlow ETL pipeline using Docker",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=["DataFlow", "ETL", "Docker"],
) as dag:

    run_dataflow_etl = DockerOperator(
        task_id="run_dataflow_etl",

        image="dataflow-etl:latest",

        docker_url="unix://var/run/docker.sock",

        api_version="auto",

        auto_remove="success",

        mount_tmp_dir=False,

        network_mode="bridge",

        environment={
            "DB_HOST": os.getenv("DB_HOST", "host.docker.internal"),
            "DB_PORT": os.getenv("DB_PORT", "5432"),
            "DB_NAME": os.getenv("DB_NAME"),
            "DB_USER": os.getenv("DB_USER"),
            "DB_PASSWORD": os.getenv("DB_PASSWORD"),
        },
    )
