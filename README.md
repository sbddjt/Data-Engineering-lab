# 데이터 엔지니어링 실습

서울 날씨를 수집해 PostgreSQL에 저장하고, 같은 Python 함수를 Airflow에서 15분마다 실행하는 실습입니다. 같은 관측값을 다시 적재할 때의 동작과 태스크 실패 후 재시도 이력을 SQL로 확인합니다.

## 실습 순서

| 주제 | 확인할 내용 | 시작하기 |
| --- | --- | --- |
| Python · PostgreSQL 17 | 도시와 관측 시각이 같을 때 기존 행 갱신 | [01 날씨 ETL](postgresql/01-weather-etl/) |
| psycopg · 트랜잭션 | 예외 발생 후 커밋한 행만 남는 이유 | [02 커밋과 롤백](postgresql/02-transactions/) |
| Apache Airflow 3.4 · Docker Compose | XCom, 정기 실행, 병렬 의존성, 재시도 기록 | [Airflow 실습 5개](airflow/) |

## 실행과 검증

Python 3.12, uv, Docker Compose를 준비합니다. 명령은 PowerShell 기준입니다.

1. [날씨 ETL 설정](postgresql/01-weather-etl/)에 따라 루트에 `.env`를 만들고 DB와 테이블을 준비합니다.
2. 루트에서 `uv run python main.py`를 실행합니다. [수집](src/extract.py) → [UTC 변환](src/transform.py) → [적재](src/load.py) 순서로 진행됩니다.
3. [Airflow 환경](airflow/)을 시작하고 `weather_etl_dag` 실행 결과를 같은 테이블에서 조회합니다.

실습 당시 같은 도시와 시각의 데이터가 4건 쌓였습니다. 현재 [테이블 정의](sql/init.sql)는 이 두 열을 고유 키로 묶고, 적재 시 충돌하면 기상 값 네 개를 갱신합니다.

새 실습은 주제 폴더 아래에 `회차-영문주제/README.md`와 `images/`를 두고 위 표에 연결합니다.
