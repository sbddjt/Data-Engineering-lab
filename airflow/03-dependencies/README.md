# 03 · 병렬 태스크와 트리거 규칙

[Airflow 목록](../README.md) · [전체 화면 기록](images/)

BashOperator와 PythonOperator를 사용해 병렬 분기의 실패가 후속 작업에 미치는 영향을 확인합니다.

## 실행과 결과

[Airflow 환경](../README.md)에서 [`dag_task_lab`](../dags/dag_task_lab.py)을 수동 실행하고 그래프를 엽니다. `extract` 뒤에 실행되는 `transform_a`는 의도적으로 실패하고 `transform_b`는 성공합니다.

`load`는 `all_done` 규칙에 따라 두 분기가 모두 종료되면 실행됩니다. 마지막 태스크가 성공해 DAG가 성공으로 표시돼도 개별 태스크의 실패 기록은 남습니다.

![transform_a 실패 후에도 load가 성공한 그래프](images/all-done-load-success.png)
