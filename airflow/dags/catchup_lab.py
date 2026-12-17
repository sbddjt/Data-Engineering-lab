import pendulum

from airflow.sdk import dag, task, get_current_context
from airflow.sdk import CronDataIntervalTimetable


def create_catchup_dag(dag_name, catchup_option):

    @dag(
        dag_id=dag_name,
        start_date=pendulum.datetime(2026, 12, 14, tz="Asia/Seoul"),
        schedule=CronDataIntervalTimetable(
            "0 0 * * *",
            timezone="Asia/Seoul"
        ),
        catchup=catchup_option,
        tags=["study", "catchup"]
    )
    def catchup_lab():

        @task
        def check_time():
            context = get_current_context()

            print(f"Run ID : {context['run_id']}")
            print(f"Current Time : {pendulum.now('Asia/Seoul')}")
            print(f"Logical Date : {context['logical_date'].in_timezone('Asia/Seoul')}")
            print(f"Data Interval Start : {context['data_interval_start'].in_timezone('Asia/Seoul')}")
            print(f"Data Interval End : {context['data_interval_end'].in_timezone('Asia/Seoul')}")

        check_time()

    return catchup_lab()


catchup_true_lab = create_catchup_dag("catchup_true_lab", True)
catchup_false_lab = create_catchup_dag("catchup_false_lab", False)