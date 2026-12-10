import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def load_weather(data):
    with psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO weather_data (
                    city,
                    latitude,
                    longitude,
                    weather_time,
                    temperature,
                    humidity,
                    precipitation,
                    wind_speed
                )
                VALUES (
                    %(city)s,
                    %(latitude)s,
                    %(longitude)s,
                    %(weather_time)s,
                    %(temperature)s,
                    %(humidity)s,
                    %(precipitation)s,
                    %(wind_speed)s
                )
                ON CONFLICT (city, weather_time)
                DO UPDATE SET
                    temperature = EXCLUDED.temperature,
                    humidity = EXCLUDED.humidity,
                    precipitation = EXCLUDED.precipitation,
                    wind_speed = EXCLUDED.wind_speed
                """, 
                data
            )
            if cursor.rowcount == 0:
                print("Duplicate data skipped.")
            else:
                print("Data inserted.")
            