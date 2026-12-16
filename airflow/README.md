# Airflow 실습

[저장소 홈](../README.md) · 로컬 ETL을 DAG로 실행하고 태스크 간 데이터 전달과 실패 처리 결과를 확인합니다.

Apache Airflow 3.4.0의 CeleryExecutor를 사용합니다. Redis는 작업 메시지를 전달하고 PostgreSQL 16은 실행 이력을 저장합니다. 날씨 데이터는 별도의 PostgreSQL 17에 저장합니다.

## 실습 순서

폴더 번호는 실습 순서입니다. 벨로그 Airflow 시리즈는 현재 4편까지 작성했으며 12편까지 계획하고 있습니다. 글 번호는 실습 번호와 별도로 관리합니다.

| 실습 | DAG | 확인할 결과 |
| --- | --- | --- |
| [01 첫 DAG](01-first-dag/) | `first_etl_dag` | 세 번째 시도에서 변환 성공 |
| [02 날씨 ETL](02-weather-etl/) | `weather_etl_dag` | 15분 주기 적재 |
| [03 태스크 의존성](03-dependencies/) | `dag_task_lab` | 한 분기가 실패해도 load 실행 |
| [04 TaskFlow](04-taskflow/) | `taskflow_lab` | XComArg와 실행값 비교 |
| [05 실행 이력](05-dag-runs/) | `dag_run_lab` | 재시도 기록과 현재 상태 구분 |

## 로컬 실행

[워커 설정](docker-compose.override.yaml)이 루트의 `.env`를 읽으므로 먼저 [DB 환경 변수](../postgresql/01-weather-etl/)를 준비합니다. 루트에서 다음을 실행합니다. 기존 Airflow 환경의 Fernet 키는 유지합니다.

```powershell
cd airflow
if (!(Test-Path .env)) {
    $key = docker run --rm --entrypoint python apache/airflow:3.4.0 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
    if (!$key) { throw "Fernet 키 생성 실패" }
    @("AIRFLOW_UID=50000", "FERNET_KEY=$key") | Set-Content -Encoding ascii .env
}
docker compose up airflow-init
docker compose up -d
docker compose ps
```

초기화가 종료 코드 0으로 끝난 뒤 서비스를 시작합니다. [Compose 설정](docker-compose.yaml)의 기본 로컬 계정은 사용자명과 비밀번호 모두 `airflow`입니다. 브라우저에서 `http://localhost:8080`을 열고 DAG를 활성화합니다. 02는 DB 연결 후 활성화하고 나머지는 수동으로 트리거합니다.

기본 계정과 JWT 설정은 로컬 실습용입니다. 외부에 노출하지 마세요. 종료할 때는 이 폴더에서 `docker compose down`을 실행합니다.
