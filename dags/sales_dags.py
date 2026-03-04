from airflow import DAG
from airflow.operators.dummy import DummyOperator
from datetime import datetime

with DAG (
    dag_id="Demo_auto_dag",
    start_date=datetime(2026,3,2),
    schedule_interval="5 * * * *"
)as dag:

    start=DummyOperator(
        task_id="start")
    end=DummyOperator(
        task_id="end"
    )

    start>>end
