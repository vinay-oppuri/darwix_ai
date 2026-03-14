# 🎙️ The Empathy Engine — Giving AI a Human Voice

> **An offline, emotion-aware Text-to-Speech service built with FastAPI, VADER, and pyttsx3.**  
> Type text → detect emotion → modulate voice → hear the difference.

---

## ✨ Features

| Feature | Detail |
|---|---|
| 🧠 Emotion Detection | VADER sentiment analysis maps text → HAPPY / NEUTRAL / FRUSTRATED |
| 🎚️ Voice Modulation | Rate and volume adjust automatically per emotion |
| 🔊 Speech Synthesis | High-quality neural voices via `edge-tts` (Expressive) |
| 📁 Audio Export | Timestamped MP3 files saved to `output/` |
| 🌐 Web Interface | Premium Streamlit UI with emotion-aware feedback |
| 📡 REST API | Clean JSON-based endpoints (FastAPI) |

---

## 🏗️ Architecture

```
empathy-engine/
│
├── app/
│   ├── __init__.py
│   ├── main.py            ← FastAPI app (REST API)
│   ├── streamlit_app.py   ← NEW: Streamlit premium frontend
│   ├── schemas.py         ← Pydantic request/response models
│   ├── emotion_detector.py← VADER-based emotion classification
│   ├── tts_engine.py      ← pyttsx3 speech generation
│   └── config.py          ← Paths, thresholds, voice profiles
│
├── output/                ← Generated WAV files land here
│   └── .gitkeep
│
├── pyproject.toml         ← uv-compatible project config
├── .gitignore
└── README.md
```

### Data Flow

```
POST /speak
   │
   ▼
SpeakRequest (text)
   │
   ▼
EmotionDetector.detect_emotion()   ← VADER compound score
   │
   ▼
TTSEngine.generate_speech()        ← pyttsx3 with emotion profile
   │
   ▼
output/audio_<timestamp>.wav
   │
   ▼
SpeakResponse { emotion, audio_file }
```

---

## 🎭 Emotion → Voice Mapping

| Emotion | VADER Compound | Speech Rate | Volume |
|---|---|---|---|
| 😊 HAPPY | ≥ 0.5 | +15% | +10% |
| 😐 NEUTRAL | -0.5 to 0.5 | +0% | +0% |
| 😤 FRUSTRATED | ≤ -0.5 | -15% | -10% |

---

## 🚀 Installation & Running

### Prerequisites

- **Python 3.11+**
- **[uv](https://docs.astral.sh/uv/)** package manager

Install `uv` if you don't have it:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/your-username/empathy-engine.git
cd empathy-engine

# 2. Install dependencies with uv
uv sync

# 3. Start the Application (UI included)
uv run python run.py

# OR: Start the FastAPI REST Server
uv run uvicorn app.main:app --reload
```

The server starts at **http://127.0.0.1:8000**

---

## 🖥️ Streamlit Interface

Open your browser and navigate to the Streamlit URL provided in the terminal (usually `http://localhost:8501`).

You'll see the premium UI — type any text, press **Generate Speech**, and the audio plays right in the browser with the detected emotion displayed.

---

## 📡 REST API (FastAPI)

While the Streamlit app is the primary frontend, you can still use the FastAPI backend for JSON-based integration.

---

## 📡 API Reference

### `POST /speak`

Detect emotion and generate speech audio.

**Request**

```bash
curl -X POST http://127.0.0.1:8000/speak \
  -H "Content-Type: application/json" \
  -d '{"text": "This is absolutely amazing!"}'
```

**Response**

```json
{
  "emotion": "HAPPY",
  "audio_file": "output/audio_1710000000000.wav"
}
```

---

### More Examples

```bash
# FRUSTRATED example
curl -X POST http://127.0.0.1:8000/speak \
  -H "Content-Type: application/json" \
  -d '{"text": "This is terrible. Nothing ever works."}'

# NEUTRAL example
curl -X POST http://127.0.0.1:8000/speak \
  -H "Content-Type: application/json" \
  -d '{"text": "The meeting is scheduled for Tuesday."}'
```

---

### `GET /play/{filename}`

Stream and play a generated audio file.

```bash
curl http://127.0.0.1:8000/play/audio_1710000000000.wav --output speech.wav
```

Or open directly in your browser:

```
http://127.0.0.1:8000/play/audio_1710000000000.wav
```

---

### `GET /docs`

Auto-generated interactive API documentation (Swagger UI).

```
http://127.0.0.1:8000/docs
```

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| **Streamlit** | Premium frontend interface |
| **FastAPI** | Modern async web framework |
| **uvicorn** | ASGI server |
| **edge-tts** | Microsoft Edge Neural TTS |
| **vaderSentiment** | Rule-based sentiment analysis |
| **pydantic v2** | Data validation |
| **uv** | Ultra-fast package manager |

---

## 📋 Requirements

All dependencies are declared in `pyproject.toml` and managed by `uv`:

```toml
fastapi >= 0.110.0
uvicorn[standard] >= 0.29.0
edge-tts >= 6.1.10
vaderSentiment >= 3.3.2
pydantic >= 2.6.0
```

> **Note:** `edge-tts` requires an internet connection to access Microsoft's neural voice API.

---

## 📄 License

MIT — free to use, modify, and distribute.

---

*Built for "The Empathy Engine" hackathon submission. 🚀*
