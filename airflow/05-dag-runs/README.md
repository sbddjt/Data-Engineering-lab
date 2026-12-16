# 05 · DAG Run과 재시도 이력

[Airflow 목록](../README.md) · [전체 화면 기록](images/)

Airflow의 실행 로그와 PostgreSQL 메타데이터를 대조해 같은 실행 안에서 태스크 시도가 어떻게 기록되는지 확인합니다.

## 실행과 결과

[Airflow 환경](../README.md)에서 [`dag_run_lab`](../dags/dag_run_lab.py)을 수동 실행합니다. `transform`은 첫 시도에 실패하고 60초 뒤 재시도합니다. 성공하면 `load` 로그에 합계 150이 남습니다.

`airflow/`에서 [조회 SQL](../sql/dag_run_lab.sql)을 메타데이터 DB에 실행합니다.

```powershell
Get-Content sql/dag_run_lab.sql | docker compose exec -T postgres psql -U airflow -d airflow
```

같은 `run_id`에서 `try_number`와 `working_set`을 비교합니다. 아래 기록은 수동으로 transform을 다시 실행한 경우까지 포함합니다. 전체 이력은 5행이고 [현재 유효한 기록](images/current-working-set.png)은 태스크별 1행씩 총 3행입니다.

![transform의 이전 두 시도와 현재 세 번째 시도를 구분한 SQL 결과](images/archived-retry-records.png)
