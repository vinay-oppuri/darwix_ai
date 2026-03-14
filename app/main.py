from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.emotion_detector import EmotionDetector
from app.schemas import SpeakRequest, SpeakResponse
from app.tts_engine import TTSEngine
from app.config import OUTPUT_DIR


app = FastAPI()

detector = EmotionDetector()
tts = TTSEngine()



# SPEAK
@app.post("/speak", response_model=SpeakResponse)

def speak(payload: SpeakRequest) -> dict[str, Any]:
    emotion: str = detector.detect_emotion(payload.text)

    try:
        audio_path = tts.generate_speech(payload.text, emotion)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    relative = audio_path.relative_to(audio_path.parent.parent)

    return {
        "emotion": emotion,
        "audio_file": str(relative).replace("\\", "/"),
    }




# PLAY
@app.get("/play/{filename}")

async def play(filename: str) -> FileResponse:
    if "/" in filename or "\\" in filename or ".." in filename:
        raise HTTPException(status_code=400, detail="Invalid filename.")

    file_path: Path = OUTPUT_DIR / filename

    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail=f"Audio file '{filename}' not found.",
        )

    return FileResponse(
        path=str(file_path),
        media_type="audio/mpeg",
        filename=filename,
    )