
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="dataflow_test",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=["DataFlow", "Test"],
) as dag:

    test_task = BashOperator(
        task_id="test_airflow",
        bash_command="echo 'DataFlow: Airflow fonctionne correctement !'",
    )
