#!/usr/bin/env python3
# 라이브러리 테스트

import lib.dk_config as config

import lib.dk_speech as speech

# speech.transcribe_file(config.PROJECT_ID, "audio/audio01.flac")
# speech.transcribe_file(config.PROJECT_ID, "audio/audio02.flac")
# speech.synthesize_text('구글 API를 활용한 한국어 음성합성 테스트입니다. 음성이 잘 들리시나요?', output_file='audio/output.mp3')


import lib.dk_llm as llm

chat = llm.Chat()
chat.continue_chat()


