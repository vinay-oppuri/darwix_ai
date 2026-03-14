"""
tts_engine.py - Edge-TTS based text-to-speech engine.

Uses Microsoft Edge Neural Voices to provide expressive, 
emotion-aware speech synthesis.
"""

import asyncio
import time
from pathlib import Path

import edge_tts

from app.config import OUTPUT_DIR, VOICE_PROFILES


class TTSEngine:
    """Wraps edge-tts to produce high-quality expressive speech audio files.

    Utilizes pitch, rate, and volume parameters to modulate 
    speech based on the detected emotion.
    """

    def __init__(self, voice: str = "en-US-GuyNeural") -> None:
        """Initialize the TTS engine.
        
        Args:
            voice: The Edge-TTS neural voice to use.
        """
        self.voice = voice

    async def _generate_audio_async(self, text: str, emotion: str, output_path: Path) -> None:
        """Asynchronous implementation of speech generation using native parameters and dynamic voices."""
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
        """Convert *text* to speech and save it as an MP3 file.

        Args:
            text:    The text to synthesise.
            emotion: Detected emotion label (HAPPY | NEUTRAL | FRUSTRATED).

        Returns:
            An absolute :class:`~pathlib.Path` pointing to the output file.

        Raises:
            RuntimeError: If the TTS engine fails to save the audio file.
        """
        timestamp = int(time.time() * 1000)
        filename = f"audio_{timestamp}.mp3"
        output_path: Path = OUTPUT_DIR / filename

        try:
            # Wrap the async call for the synchronous API
            asyncio.run(self._generate_audio_async(text, emotion, output_path))
        except Exception as exc:
            raise RuntimeError(f"Edge-TTS synthesis failed: {exc}") from exc

        if not output_path.exists():
            raise RuntimeError(
                f"TTS engine failed to create audio file: {output_path}"
            )

        return output_path
