import logging
import pendulum
import time
from datetime import timedelta

from airflow.sdk import dag, task, get_current_context


@dag(
    dag_id="dag_run_lab",
    start_date=pendulum.datetime(2026, 12, 16, tz="Asia/Seoul"),
    schedule=None,
    catchup=False,
)
def dag_run_lab():

    @task
    def extract():
        context = get_current_context()

        logging.info(f"DAG ID: {context['dag'].dag_id}")
        logging.info(f"Run ID: {context['run_id']}")
        logging.info(f"Task ID: {context['ti'].task_id}")
        logging.info(f"Try Number: {context['ti'].try_number}")

        time.sleep(10)

        return [10, 20, 30, 40, 50]


    @task(
        retries = 2,
        retry_delay = timedelta(seconds = 60)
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
        time.sleep(10)
        logging.info(f"최종 결과: {result}")

    data = extract()
    result = transform(data)
    load(result)


dag_run_lab()