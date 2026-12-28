'''
목표 : s3 객체 감시(센서), 데이터 읽기, 처리, 삭제등
응용 : 렌터카 사진 촬영 후 반납 -> 센서 -> 읽기 -> AI 평가 -> 응답 후 -> 삭제/이관
task : 하이브리드 스타일
'''
# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task
# s3 관련 라이브러리 체크
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor # 특정 s3에 저장된 객체를 감시
from airflow.providers.amazon.aws.operators.s3 import S3DeleteObjectsOperator # s3내 특정 객체를 삭제

from common import AWS_CONN_ID, BUCKET_NAME

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시
# aws 관련 상수 정의
UPLOAD_FILE_NAME = "sensor_data.csv"        # 업로드 파일명
# 프로듀서가 업로드한 객체키 경로 정의 필요

# 3. DAG 정의
@dag(
        dag_id       = "09_aws_s3_consumer", # 수정
        description  = "생성된 데이터를 s3에 업로드", # 수정
        default_args = {
                        "owner"           : "ai-cp2-08",
                        "depends_on_past" : False,
                        "retries"         : 1,
                        "retry_delay"     : timedelta(minutes=1),
                       },
        schedule     = "@daily",
        start_date   = pendulum.datetime(2026, 12, 20, tz=KST),
        catchup      = False,
        tags         = ["s3", "aws", "consumer"] # 수정
)
def aws_s3_consumer():
    hook = S3Hook(aws_conn_id=AWS_CONN_ID) # s3 연결 객체 생성

    # 3-1. TASK 선언 및 생성
    # 3-2. 의존성
    pass

# 4. DAG 객체 생성
aws_s3_consumer()