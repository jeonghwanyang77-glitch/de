'''
- 고객 데이터 전달 => 전달 => 응답
- pydantic 라이브러리를 사용하여 구조, 유효성 검사등 자동 제공
    - 요청 데이터 => [{},{},[}]
        [
            {
                "user_id"  : "guest01"         # 고객 id
                "income"   : 500000000         # 소득
                "loan_amt" : 1000000000        # 대출 총액
            }
            , ...
        ]
    - 응답 데이터 => [{},{},[}]
        [
            {
                "user_id"      : "guest01"     # 고객 id
                "credit_score" : 900           # 0점 ~ 1000점
                "grade"        : "A"           # S급, A급, B급, C급, ...
            }
            , ...
        ]
'''

# 1. 모듈 가져오기
from fastapi import FastAPI    # 앱
from pydantic import BaseModel # 요청/응답 시 데이터의 구조 정의하는 수퍼클래스 -> 해당 클래스를 상속 받으면서 구현
from typing import List        # 요청/응답 시 데이터 구조의 타입 정의 시 사용
import random                  # 신용평가 시 활용

# 2. 앱 생성
app = FastAPI()

# 3. 요청/응답 데이터의 구조 정의 => class
class ReqData(BaseModel):
    user_id  : str
    income   : int
    loan_amt : int
    pass

class ResData(BaseModel):
    user_id      : str
    credit_score : int
    grade        : str
    pass

# 4. 라우팅 구성 (특정 URL의 요청을 특정 함수가 처리 패턴정의)
@app.get("/")
def home():
    return {"msg":"AI 신용평가 서비스"} # 응답은 dict -> 자동으로 객체 직렬화 -> 문자열 -> json

'''
가상 공식
사전반영식    = (소득//1000) * 10
credit_score = min( 난수(300, 600) + 사전방영식, 990 )
grade        = credit_score 980점 이상 S급, 900점 이상 A, 600점 이상 B, 나머지 C
'''

@app.post("/predict", response_model=List[ResData]) # 응답 구조, URL, method 정의됨
def predict( users : List[ReqData] ): # 요청 구조 정의됨
    # 실습 1, 2, 3을 구현하시오
    # 1. 평가 결과를 담을 그릇(버퍼, list) 준비
    result = list()

    # 2. 고객 정보 하나씩 꺼내서 평가 -> 반복 -> for
    for user in users:
        result_dict = {}
        # 2-1. 고객 1명 정보에 대한 평가 진행 -> 임의의 공식 제공
        credit_score = min( random.randint(300, 600) + ((user.income//1000) * 10), 900)
        
        if credit_score >= 980:
          grade = "S"
        elif credit_score >= 900:
          grade = "A"
        elif credit_score >= 600:
          grade = "B"
        else:
          grade = "C"

        # 2-2. 고객 평가 결과를 기반으로 응답 데이터 구성 및 그릇에 추가
        result_dict["user_id"] = user.user_id
        result_dict["credit_score"] = credit_score
        result_dict["grade"] = grade
        
        result.append(result_dict)

    # 3. 응답 ([{},{},{}, ...] -> 문자열 : 객체 직렬화)
    return result