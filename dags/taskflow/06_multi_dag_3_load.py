from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context

KST = pendulum.timezone("Asia/Seoul") # 한국 표준시

@dag(
        dag_id       = "06_multi_dag_3_load",    # 수정
        description  = "멀티 DAG 3 load", # 수정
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
def multi_dag_3_load():
    # 3-1. SQLExecuteQueryOperator를 이용하여 테이블 생성(없다면)
    
    # 3-2. load 처리 (csv로부터 데이터를 획득)
    pass

multi_dag_3_load()