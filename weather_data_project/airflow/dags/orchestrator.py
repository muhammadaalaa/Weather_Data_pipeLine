from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
import sys
from docker.types import Mount
# Add your custom module path
sys.path.append('/opt/airflow/API_REQ')
from insert_Record import main

def safe_main_callable():
    from insert_Record import main
    return main()

default_args = {
    'description': 'Orchestrator DAG for Weather Data Pipeline',
    'start_date': datetime(2025, 12, 10),
    'catchup': False,
}

dag = DAG(
        dag_id="weather_api_dbt_orchestrator",
        default_args=default_args,
        schedule=timedelta(minutes=1) 
)

with dag:
    task1 = PythonOperator(
        task_id='fetch_weather_data',
        python_callable=safe_main_callable,
    )
    task2 = DockerOperator(
        task_id='transform_Data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app/dbt',
        mounts=[
            Mount(
                source='/home/ubuntu/Repo/weather_data_project/dbt/MY_project',
                target='/usr/app/dbt',
                type='bind'
            ),
            Mount(
                source='/home/ubuntu/Repo/weather_data_project/dbt/profiles.yml',
                target='/root/.dbt/profiles.yml',
                type='bind'
            )
        ],
        api_version='auto',
        auto_remove='success',
        docker_url='unix://var/run/docker.sock',
        network_mode='weather_data_project_mynetwork'
    
    )
    task1 >> task2