import pendulum
from airflow.sdk import dag, task, get_current_context
import logging
import time
from datetime import timedelta

@dag(
    dag_id = "taskflow_lab",
    start_date = pendulum.datetime(2026, 12, 14, tz = "Asia/Seoul"),
    schedule = None,
    catchup = False
)

def taskflow_lab():
    @task
    def extract():
        return [10, 20, 30, 40, 50]

    @task(
    retries=2,
    retry_delay=timedelta(seconds=60)
)
    def transform(data):
        context = get_current_context()
        ti = context["ti"]

        logging.info(f"Run ID: {context['run_id']}")
        logging.info(f"Task ID: {ti.task_id}")
        logging.info(f"Try Number: {ti.try_number}")

        if ti.try_number == 1:
            raise ValueError("의도적인 첫 번째 시도 실패")

        time.sleep(10)

        return sum(data)

    @task
    def load(result):
        logging.info(f"최종 결과: {result}")
        logging.info(f"result의 자료형: {type(result)}")

    data = extract()
    print(f"data의 자료형: {type(data)}")

    result = transform(data)
    print(f"result의 자료형: {type(result)}")

    load(result)

taskflow_lab()