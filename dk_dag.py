
import requests
from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse
from pydantic import ValidationError
from lib.dk_models import *
from lib.dk_log import *

# from fastapi import HTTPException
# from typing import Optional
# from json import JSONDecodeError
# import json

POST_TIMEOUT = 600

app = FastAPI()


# 서버가 구동하고 있는지 웹사이트 접속을 통해 확인할 수 있도록 간단한 웹페이지를 보여준다.
#
@app.get("/")
def hello():
    res = "<h1>Welcome to DAG</h1>"
    res += "You can use REST API to communicate with DAG.<br>"
    res += "refer <a href='docs'>docs</a>."
    return HTMLResponse(content=res, status_code=200)


# Search API 처리
#
@app.post("/tool/search")
def tool_search(data: SearchModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: search is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/search"

        response = requests.post(url, 
                                 data=data.model_dump_json(), 
                                 timeout=POST_TIMEOUT)
        
        if response == None:
            response_data = ResponseModel(
                param={},
                status=Status(code=STATUS_ERROR, message="timeout"),
                intent="unknown",
                system_action="unknown"
            )
            return response_data.model_dump(exclude_none=True)

        # Check for successful HTTP status code
        #response.raise_for_status()

        response_data = response.json()
        response_data = ResponseModel.model_validate(response_data)
        my_response = response_data.model_dump(exclude_none=True)
        logging.info("response:"+response_data.model_dump_json())
        logging.info("====================")
        return my_response

    except ValidationError as e:
        #logging.info(e.json())
        #return {"error": str(e.errors())}
        logging.info(e.json())
        response_data = ResponseModel(
            param={},
            status=Status(code=STATUS_ERROR, message="timeout"),
            intent="unknown",
            system_action="unknown"
        )
        logging.info("====================")
        return response_data.model_dump(exclude_none=True)


# Execute API 처리
#
@app.post("/tool/execute/stream")
def tool_execute_stream(data: ExecuteStreamModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: execute/stream is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/execute/stream"
        response = requests.post(url, data=data.model_dump_json(), timeout=POST_TIMEOUT)
        # Use data.model_dump_json

        # Check for successful HTTP status code
        response.raise_for_status()

        response_data = response.json()
        response_data = ResponseModel.model_validate(response_data)

        logging.info("response:"+response_data.model_dump_json())
        logging.info("====================")
        return response_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Stop API 처리
#
@app.post("/tool/stop")
def tool_stop(data: StopModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: stop is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/stop"
        response = requests.post(url, data=data.model_dump_json(), timeout=POST_TIMEOUT)
        # Use data.model_dump_json

        # Check for successful HTTP status code
        response.raise_for_status()

        response_data = response.json()
        response_data = ResponseModel.model_validate(response_data)

        logging.info("response:"+response_data.model_dump_json())
        logging.info("====================")
        return response_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Speech-to-Text API 처리
#
@app.post("/tool/speech/stt")
def tool_stt(data: SpeechSTTInputModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: stt is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/speech/stt"
        response = requests.post(url, data=data.model_dump_json(), timeout=POST_TIMEOUT)
        # Use data.model_dump_json

        # Check for successful HTTP status code
        response.raise_for_status()

        output_data = response.json()
        output_data = SpeechSTTOutputModel.model_validate(output_data)

        logging.info("response:"+output_data.model_dump_json())
        logging.info("====================")
        return output_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Text-to-Speech API 처리
#
@app.post("/tool/speech/tts")
def tool_tts(data: SpeechTTSInputModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: tts is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/speech/tts"
        response = requests.post(url, data=data.model_dump_json(), timeout=POST_TIMEOUT)
        # Use data.model_dump_json

        # Check for successful HTTP status code
        response.raise_for_status()

        output_data = response.json()
        output_data = SpeechTTSOutputModel.model_validate(output_data)

        logging.info("response:"+output_data.model_dump_json())
        logging.info("====================")
        return output_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Speech Chat API 처리
#
@app.post("/tool/speech/chat")
def tool_chat(data: SpeechChatInputModel):
    try:
        logging.info("---------------------")
        logging.info("DAG: chat is called")
        logging.info("DAG: data:"+data.model_dump_json())

        url = "http://localhost:8003/tool/speech/chat"
        response = requests.post(url, data=data.model_dump_json(), timeout=POST_TIMEOUT)
        # Use data.model_dump_json

        # Check for successful HTTP status code
        response.raise_for_status()

        output_data = response.json()
        output_data = SpeechChatOutputModel.model_validate(output_data)

        logging.info("response:"+output_data.model_dump_json())
        logging.info("====================")
        return output_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}

