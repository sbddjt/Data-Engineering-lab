from airflow.sdk import dag, task, get_current_context
from datetime import datetime, timedelta


@dag(
    dag_id="first_etl_dag",
    start_date=datetime(2026, 12, 11),
    schedule=None,
    catchup=False
)
def first_etl():

    @task
    def extract():
        return [10, 20, 30]

    @task(
        retries=2,
        retry_delay=timedelta(seconds=10)
    )
    def transform(data):
        context = get_current_context()
        try_number = context["ti"].try_number

        print(f"Try Number: {try_number}")

        if try_number < 3:
            raise ValueError("Temporary Failure")

        return [x * 2 for x in data]

    @task
    def load(data):
        print(f"Loaded Data: {data}")

    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)


first_etl()