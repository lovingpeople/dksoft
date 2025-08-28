1. 패키지 구성
  DAG와 DM 소스
    dk_dag.py : DAG 서버
    dk_dm.py  : DM 서버
    lib
      dk_config.py : config 설정
      dk_llm.py : LLM 처리 라이브러리
      dk_speech.py : STT, TTS 처리 라이브러리
      dk_log.py : log 생성 라이브러리
      dk_models.py : API에서 사용하는 데이타 구조 모음
    log
      dk_log.log : dk_log.py에 의해 생성된 로그
    audio
      (음성 인식과 합성에서 사용하는 기본 폴더)
    llm_model (아래의 설치 가이드 참조)
      final_model : 최종 LLM 모델
      llama2.openvino : Phi-3-mini-4k-instruct 로 만든 모델
      openvino : TinyLlama-1.1B-Chat-v1.0 모델
    postman
      "DAG API.postman_collection.json" : Postman 앱의 테스트 Collection

  실행을 위한 배치 파일
    start.bat : DAG, DM, ASR, Orch., TTS 서버 구동
    dag.bat : DAG 서버만 실행하고자 할 때 사용
    dm.bat  : DM 서버만 실행하고자 할 때 사용
    start.sh : Linux 환경에서 사용

2. 패키지 설치
  설치를 위한 파일
    install.bat : python 3.12를 설치하고
                  가상환경을 만들고 
                  필요한 패키지를 설치하고 
                  서버들을 구동시킨다.
    * 해당 패키지가 이미 설치되어 있는 경우 주석처리하고 실행한다.

3. 테스트
  POSTMAN을 이용한 테스트
    Postman에 로그인하고 My Workspace에서 아래 파일을 import한다.
    postman/"DAG API.postman_collection.json"
    생성된 "DAG API" 콜렉션에서 Run collection을 수행한다.
  Swagger를 이용한 테스트
    localhost:8002/docs에 접속하여 해당 API에 대해 Try it out을 수행한다.
  log/dk_log.log 에서 로그를 확인한다.


4. Google API 연동
  4.1 Google Cloud API 사용을 위한 인증
    Google Cloud 프로젝트에서 Speech-to-Text를 사용 설정한다.
    Google Cloud 프로젝트에서 Text-to-Speech를 사용 설정한다.
    Google Cloud CLI 설치
      https://cloud.google.com/speech-to-text/docs/transcribe-client-libraries?hl=ko#client-libraries-install-python
    Google Cloud CLI를 설치하고 초기화한다.
      $ gcloud init
      $ gcloud auth application-default login
      ~/.config/gcloud 에 인증 정보가 들어있다.
  4.2 Speech-to-Text API
    STT 클라이언트 라이브러리를 설치한다.
      $ pip install --upgrade google-cloud-speech
  4.3 Text-to-Speech API
    TTS 클라이언트 라이브러리를 설치한다.
      $ pip install --upgrade google-cloud-texttospeech
  4.4 Google Project ID 설정
    lib/dk_config.py 에서 프로젝트 ID를 설정한다.
      예) PROJECT_ID = "zippy-tiger-408601"
      프로젝트 ID는 console.cloud.google.com 에서 
      작업 중인 프로젝트 아래 프로젝트 번호와 프로젝트 ID를 볼 수 있다.


5. OpenVINO GenAI 사용
   5.1 설치
     $ cd openvino
     $ pip install -r requirements.txt
     $ optimum-cli export openvino --model "TinyLlama-1.1B-Chat-v1.0" --weight-format fp16 --trust-remote-code "TinyLlama-1.1B-Chat-v1.0"

     참조: https://docs.openvino.ai/2024/learn-openvino/llm_inference_guide/genai-guide.html


6. phi3-mini 사용
   6.1 설치
     $ git clone https://gitee.com/techwolf/llama2.openvino.git
     $ pip install wheel setuptools
     $ cd llama2.openvino
     $ pip install -r requirements.txt
         이 때 python version 문제로 설치 안되는 패키지는 
         requirements.txt 파일에서 #로 막거나 버전을 삭제한다.
     $ python3 export_op.py -m 'microsoft/Phi-3-mini-4k-instruct' -o './ir_model_chat'
         설치에 많은 시간과 디스크 공간이 필요하다.

   6.2 모델 변경
     LLM 모델을 변경하고자 할 경우 
         lib/dk_config.py에서 LLM_MODEL_DIR 을 변경한다.
     6.1에서 만든 ir_model_chat에 없는 xml 파일은 5.1의 TinyLlama에서 가져왔다.
         $ mkdir final_model
         $ cp openvino/TinyLlama-1.1B-Chat-v1.0/* final_model/
         $ cp llama2.openvino/ir_model_chat/* final_model/

     6.3 성능 이슈
         5.1에서 설치한 TinyLlama-1.1B-Chat-v1.0 는 모델의 크기가 1.0G 이고,
         6.1에서 생성한 ir_model_chat 는 모델의 크기가 3.6G 이다.
         사용 장비에서 응답의 품질과 속도를 고려하여 모델을 선택하길 권한다.



== 부록==
달라진 환경으로 인한 변화

1. OpenVINO의 한계
   LLM 테스트를 위해 OpenVINO을 사용하였다. 
   그러나 OpenVINO는 현재 모델에서 텍스트 입력 텍스트 출력만을 지원한다.
   따라서 사용시 아래의 문제가 발생한다.

   1) LLM의 응답이 시나리오와 다르다.
     - "요약해줘." 같은 요청에 대해 영어 문장이 답으로 온다. 
     - 텍스트에 대한 응답만 가능하기 때문에 파일을 요약해 달라와 같은 요청이 불가능하다.

   2) 응답 파라미터의 의미가 달라진다.
     - OpenVINO는 intent, system_action과 같은 응답을 주지 않는다.
     - intent 에는 request의 문장을 넣었다.
     - system_action 에는 OpenVINO의 응답 문장을 넣었다.
     - intent의 내용에 따라 시스템이 기능을 동작하도록 의도한 것 같은데, intent를 리턴받지 못하기 때문에 단순 채팅만을 하게 된다.

   3) DM의 기능 단순화
     - DM은 DAG로부터 받은 request에서 text만 OpenVINO에 문장을 보내고, OpenVINO가 응답으로 주는 문장을 DAG에 전달한다.
     - text 외 다른 타입(예를 들면 파일)은 OpenVINO가 지원하지 않기 때문에 처리할 수 없다(unsupported 처리함).

2. stream 연동
   DM의 연동이 구글 Speech API와 로컬에 설치된 OpenVINO가 됨에 따라 아래의 API가 무엇과 연동해야 하는지 불명확해졌다.
   따라서 아래의 요청은 모두 성공으로 리턴한다.
       /tool/execute/stream
       /tool/tool/stop

3. STT 및 TTS 테스트
   Postman DAG API collections에 request를 추가했다. 
   UC-AV-023-B1-REQ, UC-AV-024-B1-REQ 는 STT 시험용이다.
   UC-AV-025-B1-REQ, UC-AV-026-B1-REQ 는 TTS  시험용이다.

4. 기능 변화 정리
   FR-AV-001-1, FR-AV-001-2 : 
     문서 요약을 요청하고 문서파일을 첨부하기로 하였으나
     바뀐 phi3-mini 모델은 문서파일을 입력 받지 못한다.
   FR-AV-002-1, FR-AV-002-2 :
     문서 번역을 요청하고 문서파일을 첨부하기로 하였으나
     바뀐 phi3-mini 모델은 문서파일을 입력 받지 못한다.
   FR-AV-003-1, FR-AV-003-2 :
     명령으로 PC를 제어하기로 했으나
     바뀐 phi3-mini 모델은 chat 모델로
     명령의 내용이 아닌 대화 응답으로 결과를 받는다.
   FR-AV-004, FR-AV-005 :
     문서 내용에 관한 검색을 하기로 하였으나
     바뀐 phi3-mini 모델은 문서를 처리하지 못한다.


