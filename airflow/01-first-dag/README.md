# 01 · 첫 DAG와 재시도

[Airflow 목록](../README.md) · [전체 화면 기록](images/)

Airflow TaskFlow API와 XCom으로 세 태스크 사이에 리스트를 전달합니다.

## 실행과 결과

[Airflow 환경](../README.md)에서 [`first_etl_dag`](../dags/first_dag.py)를 수동 실행합니다. `extract`의 XCom은 `[10, 20, 30]`입니다. `transform`은 처음 두 번 의도적으로 실패하고 10초 간격으로 재시도합니다.

세 번째 시도에서 각 값을 두 배로 만들어 `load` 로그에 `Loaded Data: [20, 40, 60]`을 출력합니다. 이 DAG의 load는 로그 출력까지 담당합니다.

![transform 세 번째 시도와 세 태스크의 성공 상태](images/third-attempt-success.png)
