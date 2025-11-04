from airflow import DAG  # type: ignore
from airflow.operators.python import PythonOperator  # type: ignore
from datetime import datetime, timedelta
import subprocess


def fetch_weather_data():
    subprocess.run(["python3", "/home/unix/airflow/Weather/fetch.py"],
                   check=True)


def transform_weather_data():
    subprocess.run(["python3", "/home/unix/airflow/Weather/transformation.py"],
                   check=True)


default_args = {
    'owner': 'Augy',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=15),
}


with DAG(
    dag_id='weather_etl_dag',
    default_args=default_args,
    description='Fetch + Transform weather data hourly',
    schedule_interval='@hourly',
    start_date=datetime(2025, 10, 28),
    catchup=False,
) as dag:

    fetch_task = PythonOperator(
        task_id='fetch_weather_data',
        python_callable=fetch_weather_data
    )

    transform_task = PythonOperator(
        task_id='transform_weather_data',
        python_callable=transform_weather_data
    )

    fetch_task >> transform_task   # type: ignore
