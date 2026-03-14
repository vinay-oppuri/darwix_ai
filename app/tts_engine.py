import asyncio
import time
from pathlib import Path

import edge_tts

from app.config import OUTPUT_DIR, VOICE_PROFILES


class TTSEngine:
    def __init__(self, voice: str = "en-US-GuyNeural") -> None:
        self.voice = voice

    async def _generate_audio_async(self, text: str, emotion: str, output_path: Path) -> None:
        profile = VOICE_PROFILES.get(emotion, VOICE_PROFILES["NEUTRAL"])
        voice = profile.get("voice", self.voice)
        
        communicate = edge_tts.Communicate(
            text=text,
            voice=voice,
            rate=profile["rate"],
            pitch=profile["pitch"],
            volume=profile["volume"]
        )
        await communicate.save(str(output_path))

    def generate_speech(self, text: str, emotion: str) -> Path:
        timestamp = int(time.time() * 1000)
        filename = f"audio_{timestamp}.mp3"
        output_path: Path = OUTPUT_DIR / filename

        try:
            asyncio.run(self._generate_audio_async(text, emotion, output_path))
        except Exception as exc:
            raise RuntimeError(f"Edge-TTS synthesis failed: {exc}") from exc

        if not output_path.exists():
            raise RuntimeError(
                f"TTS engine failed to create audio file: {output_path}"
            )

        return output_path