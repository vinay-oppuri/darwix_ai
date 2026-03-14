# The Empathy Engine

An offline, emotion-aware Text-to-Speech (TTS) service that actually listens to the tone of your text. 

When you type something, the engine detects your emotion (Happy, Neutral, or Frustrated) and automatically changes the speaking rate, pitch, and voice profile to match.

## How it works

1. **Emotion Detection:** We use VADER to analyze the sentiment of your text.
2. **Voice Setup:** Depending on the emotion, we map different settings behind the scenes.
3. **Speech Synthesis:** We use Microsoft's neural voices (`edge-tts`) to generate high-quality expressive audio.

## Running the project

You'll need Python 3.11+ and `uv` to run this quickly.

1. Install dependencies:
   ```bash
   uv sync
   ```

2. Start the interactive app (UI):
   ```bash
   uv run app.py
   ```
   *This starts the simple Streamlit interface at `http://localhost:8501`*

3. (Optional) Run just the backend API:
   ```bash
   uv run uvicorn app.main:app
   ```
   *This starts the FastAPI server at `http://127.0.0.1:8000` where you can hit the `/speak` endpoint.*

## API Usage

If you are just using the backend REST API:

```bash

curl -X POST http://127.0.0.1:8000/speak \
  -H "Content-Type: application/json" \
  -d '{"text": "This is amazing news!"}'


```

You can then listen to the file by navigating directly to `http://127.0.0.1:8000/play/audio_1234567.mp3` in your browser.

## Built with

- **Streamlit** for the UI
- **FastAPI** for the backend interface
- **edge-tts** for voice synthesis
- **vaderSentiment** for emotion detection

---
*Created by O. Vinay Reddy (AD23B1039)*