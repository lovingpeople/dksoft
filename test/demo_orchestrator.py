import requests
from fastapi import FastAPI, Request
from pydantic import ValidationError
from starlette.middleware.sessions import SessionMiddleware
from lib.dk_models import *
from lib.dk_log import *

# from fastapi import HTTPException
# from typing import Optional
# from json import JSONDecodeError
# import json


app = FastAPI()
# 세션 미들웨어 설정
secret_key = "24e374a50b0b94e59a88e14a4638864519e7722e09d44772b302a4d710c0edbe"
app.add_middleware(SessionMiddleware, secret_key=secret_key)


@app.post("/tool/search")
async def tool_search(request: Request, data: SearchModel):
    try:
        logging.info("DEMO: search is called")
        logging.info("DEMO: data:"+data.model_dump_json())

        session_id = request.headers.get("Session-ID")
        logging.info("DEMO: session id:"+session_id)

        response_data = {
            "param": {},
            "status": {
                "code": 200,
                "message": "success"
            },
            "intent": "summary",
            "system_action": "no_search_condition"
        }
        return response_data

    except ValidationError as e:
        logging.info(e.json())
        return {"error": str(e.errors())}


@app.post("/tool/execute/stream")
async def tool_execute_stream(request: Request, data: ExecuteStreamModel):
    try:
        logging.info("DEMO: execute/stream is called")
        logging.info("DEMO: data:"+data.model_dump_json())

        session_id = request.headers.get("Session-ID")
        logging.info("DEMO: session id:"+session_id)

        status_data = Status(
            code=200,
            message="success"
        )
            
        response_data = ResponseModel(
            param={},
            status=status_data,
            intent="summary",
            system_action="no_search_condition"
        )

        return response_data.model_dump(exclude_none=True)

    except ValidationError as e:
        return {"error": str(e.errors())}


@app.post("/tool/stop")
async def tool_stop(request: Request, data: StopModel):
    try:
        logging.info("DEMO: stop is called")
        logging.info("DEMO: data:"+data.model_dump_json())

        session_id = request.headers.get("Session-ID")
        logging.info("DEMO: session id:"+session_id)

        response_data = {
            "param": {},
            "status": {
                "code": 200,
                "message": "success"
            },
            "intent": "summary",
            "system_action": "no_search_condition"
        }
        return response_data

    except ValidationError as e:
        return {"error": str(e.errors())}
