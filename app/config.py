from pathlib import Path

BASE_DIR: Path = Path(__file__).resolve().parent.parent
OUTPUT_DIR: Path = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VOICE_PROFILES: dict[str, dict] = {
    "HAPPY": {
        "voice": "en-US-AvaNeural",
        "rate": "+15%",
        "pitch": "+10Hz",
        "volume": "+0%",
    },
    "NEUTRAL": {
        "voice": "en-US-AvaNeural",
        "rate": "+0%",
        "pitch": "+0Hz",
        "volume": "+0%",
    },
    "FRUSTRATED": {
        "voice": "en-US-AvaNeural",
        "rate": "-15%",
        "pitch": "-10Hz",
        "volume": "+0%",
    },
}

HAPPY_THRESHOLD: float = 0.5
FRUSTRATED_THRESHOLD: float = -0.5
