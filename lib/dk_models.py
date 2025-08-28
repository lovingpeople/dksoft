from pydantic import BaseModel, Field

# Tool Search

class ParamItem(BaseModel):
    date: dict[str, str] | None = Field(default=None)
    keyword: str | None = Field(default=None)


class HistoryItem(BaseModel):
    intent: str | None = Field(default=None)
    param: ParamItem | None = Field(default=None)
    system_action: str | None = Field(default=None)
    search_id: str | None = Field(default=None)


class Context(BaseModel):
    file_path_list: list[str] | None = Field(default=None)
    history: list[HistoryItem] | None = Field(default=None)
    doc_list: list[str] | None = Field(default=None)


class InputData(BaseModel):
    type: str
    data: str
    locale: str


class SearchModel(BaseModel):
    context: Context
    input: InputData


class Status(BaseModel):
    code: int
    message: str


class ResponseModel(BaseModel):
    status: Status
    intent: str
    param: dict[str, str]
    system_action: str
    search_id: str | None = Field(default=None)


# Tool Execute

class ExecuteStreamModel(BaseModel):
    intent: str
    param: ParamItem
    system_action: str
    search_id: str


# Tool Stop

class StopModel(BaseModel):
    input: InputData


# Speech STT

class SpeechSTTInputModel(BaseModel):
    input_audio_file_path: str
    input_encoding: str | None = Field(default=None)
    input_sample_rate: int | None = Field(default=None)
    output_file_path: str | None = Field(default=None)
    language_code: str | None = Field(default=None)
    options: str | None = Field(default=None)

class SpeechSTTOutputModel(BaseModel):
    result: str
    error_code: int | None = Field(default=None)
    error_str: str | None = Field(default=None)
    speech2text: str | None = Field(default=None)


# Speech TTS

class SpeechTTSInputModel(BaseModel):
    text: str
    output_file_path: str | None = Field(default=None)
    output_encoding: str | None = Field(default=None)
    output_sample_rate: int | None = Field(default=None)
    language_code: str | None = Field(default=None)
    voice_preset: str | None = Field(default=None)
    speaker: str | None = Field(default=None)
    options: str | None = Field(default=None)

class SpeechTTSOutputModel(BaseModel):
    result: str
    error_code: int | None = Field(default=None)
    error_str: str | None = Field(default=None)
    text2speech: str | None = Field(default=None)


# Speech Chat

class SpeechChatInputModel(BaseModel):
    input_audio_file_path: str
    input_encoding: str | None = Field(default=None)
    input_sample_rate: int | None = Field(default=None)
    language_code: str | None = Field(default=None)
    output_file_path: str | None = Field(default=None)
    output_encoding: str | None = Field(default=None)
    output_sample_rate: int | None = Field(default=None)
    voice_preset: str | None = Field(default=None)
    speaker: str | None = Field(default=None)
    options: str | None = Field(default=None)

class SpeechChatOutputModel(BaseModel):
    result: str
    error_code: int | None = Field(default=None)
    error_str: str | None = Field(default=None)
    speech2text: str | None = Field(default=None)
    response_text: str | None = Field(default=None)
    text2speech: str | None = Field(default=None)

# Predifined Staus Code list

STATUS_SUCCESS = 200
STATUS_UNSUPPORTED = 300
STATUS_ERROR = 400

