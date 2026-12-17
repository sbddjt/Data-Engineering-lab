import pendulum

from airflow.sdk import dag, task, get_current_context

@dag(
    dag_id="scheduling_lab",
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Seoul"),
    schedule="* * * * *",
    catchup=False,
    tags=["study", "scheduling"]
)

def scheduling_lab():

    @task
    def check_time():
        context = get_current_context()

        print(f"Run ID : {context['run_id']}")
        print(f"Current Time : {pendulum.now('Asia/Seoul')}")
        print(f"Logical Date : {context['logical_date'].in_timezone('Asia/Seoul')}")
        print(f"Data Interval Start : {context['data_interval_start'].in_timezone('Asia/Seoul')}")
        print(f"Data Interval End : {context['data_interval_end'].in_timezone('Asia/Seoul')}")

    check_time()


scheduling_lab()