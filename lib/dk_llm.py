#!/usr/bin/env python3
# Copyright (C) 2024 Intel Corporation
# SPDX-License-Identifier: Apache-2.0

import argparse
import openvino_genai as ov_genai
from lib.dk_config import *


class Chat:
    def __init__(self, 
        llm_model_dir=LLM_MODEL_DIR, 
        device='CPU',   # GPU can be used as well
        max_new_tokens=256
    ):
        self.pipe = ov_genai.LLMPipeline(llm_model_dir, device)

        self.config = ov_genai.GenerationConfig()
        self.config.max_new_tokens = max_new_tokens

        self.is_busy = False

    def streamer(self, subword):
        print(subword, end='', flush=True)
        # Return flag corresponds whether generation should be stopped.
        # False means continue generation.
        return False

    def generate(self, prompt):
        try:
            if self.is_busy == False:
                self.is_busy = True
                self.pipe.start_chat()
                response = self.pipe.generate(prompt, self.config)
                self.pipe.finish_chat()
                self.is_busy = False
                return True, response
            else:
                return False, ""
        except Exception as e:
            self.is_busy = False
            return False, ""


    def finish(self):
        self.pipe.finish_chat()


    def continue_chat(self):
        while True:
            prompt = input('question: ')
            if prompt == 'Stop':
                break
            print(self.generate(prompt))
            print('\n----------')
        self.finish()



