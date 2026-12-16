# 01 · 서울 날씨 수집과 중복 처리

[저장소 홈](../../README.md) · [전체 화면 기록](images/)

Python 3.12와 requests로 Open-Meteo에서 서울의 현재 날씨를 가져옵니다. 관측 시각을 UTC로 변환하고 psycopg로 PostgreSQL 17에 저장합니다.

## 실행

저장소 루트의 `.env`에 아래 값을 설정합니다. 비밀번호는 로컬에서 사용할 값으로 바꿉니다. 기존 DB를 사용한다면 해당 접속 정보를 유지합니다.

```dotenv
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432
POSTGRES_DB=weather_db
POSTGRES_USER=lab
POSTGRES_PASSWORD=replace_me
```

루트에서 실행합니다. [초기화 SQL](../../sql/init.sql)은 새 테이블을 생성하며 기존 테이블의 제약 조건은 변경하지 않습니다.

```powershell
uv sync
docker compose up -d --wait postgres
Get-Content sql/init.sql | docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -v ON_ERROR_STOP=1'
uv run python main.py
docker compose exec postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

## 결과 확인

같은 관측 시각에 [파이프라인](../../main.py)을 두 번 실행하고 psql에서 중복 키를 조회합니다.

```sql
SELECT city, weather_time, COUNT(*)
FROM weather_data
GROUP BY city, weather_time
HAVING COUNT(*) > 1;
```

아래는 고유 제약을 적용하기 전의 기록입니다. 현재 [적재 코드](../../src/load.py)는 충돌 시 기온·습도·강수량·풍속을 갱신하므로 새 스키마에서 위 쿼리의 예상 결과는 0행입니다.

![제약 적용 전 서울의 동일 관측 시각에 4건이 저장된 결과](images/duplicate-count-by-city-time.png)
