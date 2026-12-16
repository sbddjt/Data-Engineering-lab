-- 1. DAG Run 실행 이력 조회
SELECT
    dag_id,
    run_id,
    state,
    start_date,
    end_date
FROM dag_run
WHERE dag_id = 'dag_run_lab'
ORDER BY start_date;


-- 2. Task Instance 실행 이력 조회
SELECT
    dag_id,
    run_id,
    task_id,
    state,
    try_number
FROM task_instance
WHERE dag_id = 'dag_run_lab'
ORDER BY start_date;


-- 3. DAG Run별 실행 기록 수 조회
SELECT
    run_id,
    COUNT(*) AS record_count
FROM task_instance
WHERE dag_id = 'dag_run_lab'
GROUP BY run_id
ORDER BY run_id;


-- 4. 실행 시도별 UUID 및 보관 상태 조회
SELECT
    id,
    run_id,
    task_id,
    state,
    try_number,
    working_set,
    archived_reason
FROM task_instance
WHERE dag_id = 'dag_run_lab'
ORDER BY run_id, task_id, try_number;


-- 5. 현재 유효한 실행 기록 조회
SELECT
    run_id,
    task_id,
    state,
    try_number
FROM task_instance
WHERE dag_id = 'dag_run_lab'
AND working_set IS TRUE
ORDER BY run_id, task_id;