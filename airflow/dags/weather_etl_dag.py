from airflow.sdk import dag, task
from datetime import datetime, timedelta

@dag(
    dag_id="weather_etl_dag",
    start_date=datetime(2026, 12, 11),
    schedule= "*/15 * * * *",
    catchup=False
)

def weather_etl():

    @task(retries=2, retry_delay=timedelta(seconds=10))
    def extract():
        from src.extract import extract_weather

        return extract_weather()

    @task
    def transform(data):
        from src.transform import transform_weather

        result = transform_weather(data)
        result["weather_time"] = result["weather_time"].isoformat()

        return result

    @task(retries=2, retry_delay=timedelta(seconds=10))
    def load(data):
        from src.load import load_weather

        data["weather_time"] = datetime.fromisoformat(data["weather_time"])
        load_weather(data)

    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)

weather_etl()