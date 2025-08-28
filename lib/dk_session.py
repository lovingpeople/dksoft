import requests
from fastapi import FastAPI, Request, Depends
from starlette.middleware.sessions import SessionMiddleware
from fastapi.middleware.cors import CORSMiddleware
import uuid
from lib.dk_log import *


# 세션 미들웨어 설정
# 세션 처리를 위하여 starlette의 SessionMiddleWare를 사용하였다.
# 셔션 미들웨어를 app에 추가하고자 할 경우 아래 코드를 추가하면 된다.
#
# secret_key = "24e374a50b0b94e59a88e14a4638864519e7722e09d44772b302a4d710c0edbe"
# app.add_middleware(SessionMiddleware, secret_key=secret_key)
# app.add_middleware(
#     CORSMiddleware, allow_origins=["*"], allow_credentials=True,
#     allow_methods=["*"], allow_headers=["*"]
# )


# 받은 Request에 session id가 없는 경우 session id를 새로 생성한다.
#
def get_session_id(request: Request):
    if "session_id" not in request.session:
        request.session["session_id"] = str(uuid.uuid4())
    logging.info("DAG: session_id:"+request.session["session_id"])
    return request.session["session_id"]

# get_session_id는 함수 정의 때 아래와 같이 사용되니다.
#
# @app.post("/tool/search")
# async def tool_search(data: SearchModel,
#                      session_id: str = Depends(get_session_id)):
#