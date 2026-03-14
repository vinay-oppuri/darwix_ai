"""
schemas.py - Pydantic request / response models.
"""

from pydantic import BaseModel, Field


class SpeakRequest(BaseModel):
    """Payload for the POST /speak endpoint."""

    text: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="The text to be converted into expressive speech.",
        examples=["This is amazing news!"],
    )


class SpeakResponse(BaseModel):
    """Response returned by POST /speak."""

    emotion: str = Field(
        ...,
        description="Detected emotion: HAPPY, NEUTRAL, or FRUSTRATED.",
    )
    audio_file: str = Field(
        ...,
        description="Relative path to the generated WAV file.",
    )
