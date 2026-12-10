import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
) as conn:
    with conn.cursor() as cursor:
        cursor.execute("""
            INSERT INTO transaction_test (city)
            VALUES ('Seoul');
        """)

        conn.commit()
        print("Seoul inserted")

        cursor.execute("""
            INSERT INTO transaction_test (city)
            VALUES ('Busan');
        """)

        print("Busan inserted")

        raise Exception("Test Error")