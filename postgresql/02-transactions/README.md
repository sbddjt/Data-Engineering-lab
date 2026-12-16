# 02 · 커밋과 롤백

[저장소 홈](../../README.md) · [전체 화면 기록](images/)

Python과 psycopg에서 예외가 발생했을 때 PostgreSQL에 어떤 행이 남는지 확인합니다.

## 실행

[01의 DB 설정](../01-weather-etl/)을 마친 뒤 실습용 DB의 psql에서 별도 테이블을 만듭니다.

```sql
CREATE TABLE IF NOT EXISTS transaction_test (id SERIAL PRIMARY KEY, city TEXT);
```

루트의 별도 터미널에서 `uv run python src/transaction_test.py`를 실행합니다. [스크립트](../../src/transaction_test.py)는 두 번째 INSERT 직후 의도적으로 `Test Error`를 발생시킵니다.

## 결과 확인

psql에서 `SELECT * FROM transaction_test ORDER BY id;`를 실행합니다. 실행할 때마다 커밋한 Seoul만 한 행 추가됩니다. Busan은 예외로 롤백됩니다.

![예외 발생 후 Seoul만 남은 테이블](images/committed-seoul-row.png)
