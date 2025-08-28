#
# Google Cloud Speech-to-Text RPC API 와 
# Text-to-Speech API를 활용한
# 음성 인식 및 합성 함수들
#

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.cloud import texttospeech


MALE   = texttospeech.SsmlVoiceGender.MALE
FEMALE = texttospeech.SsmlVoiceGender.FEMALE


# STT (Speech to Text): 음성 파일을 텍스트로 변환

def transcribe_file( 
    project_id: str,
    audio_file: str,
    language_code="ko-KR"
) -> cloud_speech.RecognizeResponse:
    # Instantiates a client
    client = SpeechClient()

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        content = f.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=[language_code],
        model="long",
        features=cloud_speech.RecognitionFeatures(
            # Enable automatic punctuation
            enable_automatic_punctuation=True,
        ),
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{project_id}/locations/global/recognizers/_",
        config=config,
        content=content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")
        return result.alternatives[0].transcript

    return ""


# TTS (Text to Speech): 텍스트를 합성 음성 오디오로 변환

def synthesize_text(text,
                    output_file="output.mp3",
                    language_code="ko-KR",
                    name="ko-KR-Neural2-A",
                    ssml_gender=FEMALE
                    ):
    client = texttospeech.TextToSpeechClient()

    input_text = texttospeech.SynthesisInput(text=text)

    # Note: the voice can also be specified by name.
    # Names of voices can be retrieved with client.list_voices().
    voice = texttospeech.VoiceSelectionParams(
        language_code=language_code,
        name=name,
        ssml_gender=ssml_gender,
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        request={"input": input_text, "voice": voice, "audio_config": audio_config}
    )

    # The response's audio_content is binary.
    with open(output_file, "wb") as out:
        out.write(response.audio_content)
        print('Audio content written to file', output_file, '!')


