# 목표
- airflow 기본 구성 습득
- 사용법 습득

# 세팅
- 도커파일, 패키지문서, 도커 컴포즈 파일 위치
- 명령
```
# 생성
docker compose up -d --build
# 삭제
docker compose down
```

- 대시보드 접속
```
http://localhost:8080
```

- ID : admin
- 비번 확인
```
    docker compose exec airflow cat /opt/airflow/simple_auth_manager_passwords.json.generated
```

- 로컬PC(호스트PC, 개발PC)
```
    pip install apache-airflow-providers-amazon boto3>=1.35
```

# 버전별 특징
- TASK 구성법
    - airflow 1.x
        - task 중심으로 `오퍼레이터` 구성 => task 생성
    - airflow 2.x
        - `task flow` 중심으로 오퍼레이터 구성 @task 등장, 하이브리드(@task, 오퍼레이터) => task 생성
    - airflow 3.x
        - task flow `sdk` 중심으로 api 개편, 진입으로 일원화되 됌, 하이브리드(@task, 오퍼레이터) => task 생성
