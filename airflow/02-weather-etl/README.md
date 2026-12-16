# 02 · 날씨 ETL 정기 실행

[Airflow 목록](../README.md) · [전체 화면 기록](images/)

Airflow 워커에서 [기존 Python 모듈](../../src/)을 재사용해 PostgreSQL 17에 날씨를 적재합니다.

## 실행과 결과

[Airflow 환경](../README.md)에서 [`weather_etl_dag`](../dags/weather_etl_dag.py)를 활성화하기 전에 [날씨 DB와 테이블](../../postgresql/01-weather-etl/)을 준비합니다. 두 Compose 프로젝트의 기본 네트워크가 다릅니다. 기본 프로젝트명 기준으로 DB 컨테이너를 생성한 뒤 아래 명령으로 Airflow 네트워크에도 한 번 연결합니다.

```powershell
docker network connect airflow_default de-lab-postgres
docker compose exec airflow-worker python -c "import requests, psycopg, dotenv"
```

두 번째 명령은 `airflow/`에서 실행합니다. 모듈이 없다면 워커 환경에 해당 의존성을 설치합니다. DAG를 활성화하면 15분마다 실행됩니다. 변환 단계는 XCom 전달을 위해 시각을 ISO 문자열로 바꾸고 적재 단계에서 복원합니다.

날씨 DB에서 `SELECT city, weather_time, temperature FROM weather_data ORDER BY weather_time DESC LIMIT 5;`로 최근 관측값을 확인합니다.

![PostgreSQL에 적재된 서울 날씨와 관측 시각](images/seoul-weather-records.png)
