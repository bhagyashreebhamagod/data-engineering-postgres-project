from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="sales_etl_pipeline",
    start_date=datetime(2025,1,1),
    schedule="@daily",
    catchup=False
) as dag:

    load_data = BashOperator(
        task_id="load_sales_to_postgres",
        bash_command="python /home/bhagya/data-engineering-postgres-project/scripts/load_sales.py"
    )
