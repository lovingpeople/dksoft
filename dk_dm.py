import requests
import json
import base64

from fastapi import FastAPI, Request
from pydantic import ValidationError
from lib.dk_models import *
from lib.dk_log import *

import lib.dk_llm as llm
import lib.dk_speech as speech
import lib.dk_config as config

# from fastapi import HTTPException
# from typing import Optional
# from json import JSONDecodeError
# import json

# POST_TIMEOUT = 300

app = FastAPI()

chat = llm.Chat()


# Search API 처리
#
@app.post("/tool/search")
def tool_search(request: Request, data: SearchModel):
    try:
        logging.info("--------------------")
        logging.info("DM: search is called")
        logging.info("DM: data:"+data.model_dump_json())

        # ASR, Orchestrator, TTS 서버와의 API가 확정되면 
        # 해당 API를 호출하여 처리하는 로직으로 변경한다.

        if data.input.type == "text":
            promp = data.input.data
            logging.info("promp:"+promp)

            logging.info("chat is generating response ...")
            
            is_success, chat_response = chat.generate(promp)
            logging.info("chat_response:"+chat_response)

            if is_success:
                status_data = Status(code=STATUS_SUCCESS,
                    message="success")
            else:
                status_data = Status(code=STATUS_ERROR,
                    message="lack of resources")
                    
            intent_data = promp
            system_action_data = chat_response
        else:
            status_data = Status(code=STATUS_UNSUPPORTED,
                message="unsupported type:"+data.input.type)
            intent_data = "unsupported"
            system_action_data = "unsupported"

        logging.info("status:"+str(status_data.code)
            +", message:"+status_data.message)
        logging.info("intent:"+str(intent_data)
            +"\naction:"+system_action_data)

        response_data = ResponseModel(
            param={},
            status=status_data,
            intent=intent_data,
            system_action=system_action_data
        )

        logging.info("====================")

        return response_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info(e.json())
        logging.info("====================")
        return {"error": str(e.errors())}


# Execute API 처리
#
@app.post("/tool/execute/stream")
def tool_execute_stream(request: Request, data: ExecuteStreamModel):
    try:
        logging.info("--------------------")
        logging.info("DM: execute/stream is called")
        logging.info("DM: data:"+data.model_dump_json())

        # ASR, Orchestrator, TTS 서버와의 API가 확정되면 
        # 해당 API를 호출하여 처리하는 로직으로 변경한다.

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
        logging.info("====================")

        return response_data.model_dump(exclude_none=True)

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Stop API 처리
#
@app.post("/tool/stop")
def tool_stop(request: Request, data: StopModel):
    try:
        logging.info("--------------------")
        logging.info("DM: stop is called")
        logging.info("DM: data:"+data.model_dump_json())

        # ASR, Orchestrator, TTS 서버와의 API가 확정되면 
        # 해당 API를 호출하여 처리하는 로직으로 변경한다.

        response_data = {
            "param": {},
            "status": {
                "code": 200,
                "message": "success"
            },
            "intent": "summary",
            "system_action": "no_search_condition"
        }
        logging.info("====================")
        return response_data

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Speech-to-Text API 처리
#
@app.post("/tool/speech/stt")
def tool_stt(request: Request, data: SpeechSTTInputModel):
    try:
        logging.info("--------------------")
        logging.info("DM: stt is called")
        logging.info("DM: data:"+data.model_dump_json())

        # ASR, Orchestrator, TTS 서버와의 API가 확정되면 
        # 해당 API를 호출하여 처리하는 로직으로 변경한다.
        # 

        lang_code = data.language_code if data.language_code is not None else "ko-KR"

        text = speech.transcribe_file(config.PROJECT_ID, 
                                      data.input_audio_file_path, 
                                      language_code=lang_code)

        if text=="":
            output_data = {
                "result": "fail",
                "error_code": STATUS_ERROR,
                "error_str": "speech-to-text failed",
            }
        else:
            output_data = {
                "result": "success",
                "speech2text": text
            }

        logging.info("====================")
        return output_data

    except ValidationError as e:
        logging.info("====================")
        return {"error": str(e.errors())}


# Text-to-Speech API 처리
#
@app.post("/tool/speech/tts")
def tool_tts(request: Request, data: SpeechTTSInputModel):
    try:
        logging.info("--------------------")
        logging.info("DM: tts is called")
        logging.info("DM: data:"+data.model_dump_json())

        # ASR, Orchestrator, TTS 서버와의 API가 확정되면 
        # 해당 API를 호출하여 처리하는 로직으로 변경한다.

        text = data.text
        lang_code=data.language_code if data.language_code is not None else "ko-KR"
        name=data.voice_preset if data.voice_preset is not None else "ko-KR-Neural2-A"
        gender=speech.MALE if data.speaker=="MALE" else speech.FEMALE
        gender_str="MALE" if data.speaker=="MALE" else "FEMALE"

        logging.info("text:"+text
                    +"\nlang:"+lang_code+", name:"+name+", gender:"+gender_str)

        output_file=data.output_file_path if data.output_file_path is not None else "audio/output.mp3"
    
        logging.info("text:"+text+"\noutput:"+output_file
            +", lang:"+lang_code+", name:"+name+", gender:"+gender_str)

        speech.synthesize_text(text, output_file=output_file, 
            language_code=lang_code, name=name, ssml_gender=gender)

        if data.output_file_path is not None:
            output_data = {
                "result": "success",
            }
        else:
            with open(output_file, 'rb') as f:
                audio_data = f.read()
                text2speech = base64.b64encode(audio_data).decode('utf-8')
                f.close()

            output_data = {
                "result": "success",
                "text2speech": text2speech
            }

        logging.info("====================")
        return output_data

        '''
        # Google Cloud Platform 서비스 계정 JSON 키 파일 경로
        key_file = '/Users/daniel/.config/gcloud/application_default_credentials.json'

        # API 요청 URL
        url = 'https://texttospeech.googleapis.com/v1/text:synthesize'

        # 요청 헤더 설정
        headers = {
            'Authorization': 'Bearer ya29.a0AcM612wIjgX7GeAh_I5WhyQ0vcUAoNQJreGfy2KmHhIPmfQF_9kEt_Em_UdLhzrcKyAxnXfiyySuuUxT09gELoRpG4C6Eft0ElhqcoOtsOWm5Dvj-0iEjOG-SgPzk5DYJ5EYoWfhNXizW64PHJ2b69kLi4P3z87nhbPaiYj4FQaCgYKASUSARESFQHGX2MiqKQvOn7z6Ke-I92DR9HO7Q0177',
            'Content-Type': 'application/json'
        }

        # 요청 바디 설정
        body = {
            'input': {
                'text': text
            },
            'voice': {
                'languageCode': lang_code,
                'name': name
            },
            'audioConfig': {
                'audioEncoding': 'MP3'  # 출력 음성 형식 (MP3)
            }
        }

        # POST 요청
        response = requests.post(url, headers=headers, data=json.dumps(body))

        # 응답 처리
        if response.status_code == 200:
            # 성공 시
            if data.output_file_path is not None:
                with open('data.output_file_path', 'wb') as f:
                    f.write(response.content)
                output_data = {
                    "result": "success",
                }
            else:
                output_data = {
                    "result": "success",
                    "text2speech": response.content
                }

            return output_data

        else:
            # 실패 시
            output_data = {
                "result": "fail",
                "error_code": STATUS_ERROR,
                "error_str": response.text
            }

            logging.info(response.text)

            return output_data

        '''
        
    except ValidationError as e:
        output_data = {
            "result": "fail",
            "error_code": STATUS_ERROR,
            "error_str": str(e.errors())
        }

        logging.info("====================")
        return output_data


# Speech Chat API 처리
#
@app.post("/tool/speech/chat")
def tool_chat(request: Request, data: SpeechChatInputModel):
    try:
        logging.info("--------------------")
        logging.info("DM: chat is called")
        logging.info("DM: data:"+data.model_dump_json())

        # STT -> LLM -> TTS 순으로 처리한다.

        # 1. STT

        lang_code = data.language_code if data.language_code is not None else "ko-KR"

        text = speech.transcribe_file(config.PROJECT_ID, 
                                      data.input_audio_file_path, 
                                      language_code=lang_code)

        logging.info("speech->text:"+text)

        if text=="":
            output_data = {
                "result": "fail",
                "error_code": STATUS_ERROR,
                "error_str": "speech-to-text failed",
            }
            return output_data

        # 2. LLM

        logging.info("chat is generating response ...")
        is_success, chat_response = chat.generate(text)
        logging.info("chat_response:"+chat_response)

        if is_success==False:
            output_data = {
                "result": "fail",
                "error_code": STATUS_ERROR,
                "error_str": "chat generating failed",
            }
            return output_data
    
        # 3. TTS

        name=data.voice_preset if data.voice_preset is not None else "ko-KR-Neural2-A"
        gender=speech.MALE if data.speaker=="MALE" else speech.FEMALE
        gender_str="MALE" if data.speaker=="MALE" else "FEMALE"
        output_file=data.output_file_path if data.output_file_path is not None else "audio/output.mp3"

        logging.info("text:"+chat_response+"\noutput:"+output_file
            +", lang:"+lang_code+", name:"+name+", gender:"+gender_str)

        speech.synthesize_text(chat_response, output_file=output_file, 
            language_code=lang_code, name=name, ssml_gender=gender)

        if data.output_file_path is not None:
            output_data = {
                "result": "success",
                "speech2text": text,
                "response_text": chat_response
            }
        else:
            with open(output_file, 'rb') as f:
                audio_data = f.read()
                text2speech = base64.b64encode(audio_data).decode('utf-8')
                f.close()

            output_data = {
                "result": "success",
                "speech2text": text,
                "response_text": chat_response,
                "text2speech": text2speech
            }

        logging.info("====================")
        return output_data

    except ValidationError as e:
        output_data = {
            "result": "fail",
            "error_code": STATUS_ERROR,
            "error_str": str(e.errors())
        }

        logging.info("====================")
        return output_data
