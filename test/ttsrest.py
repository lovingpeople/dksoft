import os
import requests
import json
import base64

def synthesize_text(text, output_file='output.mp3'):
    """텍스트를 음성으로 변환하는 함수
    Args:
        text (str): 변환할 텍스트
        output_file (str, optional): 출력 파일 이름. Defaults to 'output.mp3'.
    """

    # 서비스 계정 키 파일 경로 설정
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "~/.config/gcloud/legacy_credentials/danielsoft365@gmail.com/adc.json"

    # API 엔드포인트
    url = 'https://texttospeech.googleapis.com/v1/text:synthesize'

    # 요청 헤더 설정
    headers = {
        'Authorization': 'Bearer $(gcloud auth application-default print-access-token)',
        'Content-Type': 'application/json'
    }

    # 요청 데이터 생성
    data = {
        'input': {'text': text},
        'voice': {
            'languageCode': 'ko-KR',
            'name': 'ko-KR-Standard-A'
        },
        'audioConfig': {
            'audioEncoding': 'MP3'
        }
    }

    # POST 요청 보내기
    response = requests.post(url, headers=headers, json=data)

    # 응답 확인
    if response.status_code == 200:
        # 음성 데이터 추출 및 저장
        audio_content = base64.b64decode(response.json()['audioContent'])
        with open(output_file, 'wb') as f:
            f.write(audio_content)
        print(f"Audio content written to file \"{output_file}\"")
    else:
        print(f"Request failed with status code {response.status_code}: {response.text}")

# 사용 예시
text = "안녕하세요, Google Cloud Text-to-Speech를 사용하여 음성을 합성합니다."
synthesize_text(text)
