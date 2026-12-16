# 04 · TaskFlow의 반환값

[Airflow 목록](../README.md) · [전체 화면 기록](images/)

Airflow TaskFlow API에서 DAG를 정의할 때의 XComArg와 태스크 실행 중 전달되는 실제 값을 비교합니다.

## 실행과 결과

[Airflow 환경](../README.md)에서 [`taskflow_lab`](../dags/taskflow_lab.py)을 수동 실행하고 `transform` 로그를 확인합니다. 첫 시도는 의도적으로 실패합니다. 60초 뒤 재시도에서 합계를 계산하고 `load`에 전달합니다.

[이전 실행 로그](images/load-result-type.png)에서는 입력 리스트의 합계 150과 정수 자료형을 확인할 수 있습니다. `airflow/`에서 다음 명령으로 DAG 정의 시점의 타입을 확인합니다.

```powershell
docker compose exec airflow-dag-processor python /opt/airflow/dags/taskflow_lab.py
```

![DAG 정의 시 data와 result가 PlainXComArg로 출력된 화면](images/xcomarg-types.png)
