import pendulum
import time

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator

def transform_data():
    print("데이터 가공 시작")
    time.sleep(10)
    print("데이터 가공 완료")

def transform_fail():
    print("데이터 가공 시작")
    time.sleep(10)
    raise ValueError("의도적인 작업 실패")

with DAG(
    dag_id="dag_task_lab",
    start_date=pendulum.datetime(2026, 12, 14, tz="Asia/Seoul"),
    schedule=None,
    catchup=False
) as dag:

    extract = BashOperator(
        task_id="extract",
        bash_command="echo 'Extract: 데이터 수집'"
    )

    transform_a = PythonOperator(
        task_id = "transform_a",
        python_callable = transform_fail
    )

    transform_b = PythonOperator(
        task_id = "transform_b",
        python_callable = transform_data
    )

    load  = BashOperator(
        task_id = "load",
        bash_command = "echo 'Load: 데이터 적재'",
        trigger_rule = "all_done"
    )

    extract >> [transform_a, transform_b] >> load