from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
# 다른 DAG 구동을 위한 오퍼레이터 가져오기
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from common.sensor import extract_rows, save_json

KST = pendulum.timezone("Asia/Seoul") # 한국 표준시

@dag(
        dag_id       = "06_multi_dag_1_extract",    # 수정
        description  = "멀티 DAG 1 extract", # 수정
        default_args = {
                        "owner"           : "ai-cp2-08",
                        "depends_on_past" : False,
                        "retries"         : 1,
                        "retry_delay"     : timedelta(minutes=1),
                       },
        schedule     = "@once",
        start_date   = pendulum.datetime(2026, 12, 20, tz=KST),
        catchup      = False,
        tags         = ["multi-dag", "etl"] # 수정
)
def multi_dag_1_extract():
    # 3-1. extract 후 json 저장 후 저장 경로 xcom에 등록
    @task(task_id="extract")
        def extract():
            c = get_current_context()
            # extract 처리
            rows = extract_rows(c)
            # json 저장
            path = save_json( rows, c )
            # 저장 경로 xcom에 등록
            return path

    # 3-2. TriggerDagRunOperator를 이용하여 다음 DAG 가동
    pass

multi_dag_1_extract()