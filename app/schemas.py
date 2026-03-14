from pydantic import BaseModel, Field


class SpeakRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)


class SpeakResponse(BaseModel):
    emotion: str = Field(...)
    audio_file: str = Field(...)