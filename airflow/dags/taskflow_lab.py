import pendulum
from airflow.sdk import dag, task
import logging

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

    @task
    def transform(data):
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