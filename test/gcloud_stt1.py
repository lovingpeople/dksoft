
import argparse

from google.cloud import speech
from google.cloud import texttospeech

# 로컬 파일에서 동기 음성인식 수행

def transcribe_file(speech_file: str,
                    encoding=speech.RecognitionConfig.AudioEncoding.FLAC,
                    sample_rate_hertz=44100,
                    language_code="ko-KR"
                    ) -> speech.RecognizeResponse:
    client = speech.SpeechClient()

    with open(speech_file, "rb") as audio_file:
        content = audio_file.read()

    audio = speech.RecognitionAudio(content=content)
    config = speech.RecognitionConfig(
        encoding=encoding, 
        sample_rate_hertz=sample_rate_hertz,
        language_code=language_code,
    )

    response = client.recognize(config=config, audio=audio)

    # Each result is for a consecutive portion of the audio. Iterate through
    # them to get the transcripts for the entire audio file.
    for result in response.results:
        # The first alternative is the most likely one for this portion.
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response


# 원격 파일에서 동기 음성 인식 수행

def transcribe_gcs(gcs_uri: str,
                   encoding=speech.RecognitionConfig.AudioEncoding.FLAC,
                   sample_rate_hertz=44100,
                   language_code="ko-KR"
                   ) -> speech.RecognizeResponse:
    client = speech.SpeechClient()

    audio = speech.RecognitionAudio(uri=gcs_uri)
    config = speech.RecognitionConfig(
        encoding=encoding, 
        sample_rate_hertz=sample_rate_hertz,
        language_code=language_code,
    )

    response = client.recognize(config=config, audio=audio)

    # Each result is for a consecutive portion of the audio. Iterate through
    # them to get the transcripts for the entire audio file.
    for result in response.results:
        # The first alternative is the most likely one for this portion.
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response


# 텍스트를 합성 음성 오디오로 변환

def synthesize_text(text,
                    output_file="output.mp3",
                    language_code="ko-KR",
                    name="ko-KR-Neural2-A",
                    ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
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

# Following is to test functions
# ------------------------------
# transcribe_file('audio/audio01.flac')
# transcribe_file('audio/audio02.flac')
# synthesize_text('구글 API를 활용한 한국어 음성합성 테스트입니다. 음성이 잘 들리시나요?',
#                output_file='audio/output.mp3')
