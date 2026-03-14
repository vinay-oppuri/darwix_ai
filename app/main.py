from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse

from app.emotion_detector import EmotionDetector
from app.schemas import SpeakRequest, SpeakResponse
from app.tts_engine import TTSEngine
from app.config import OUTPUT_DIR


app = FastAPI()

_detector = EmotionDetector()
_tts = TTSEngine()

# ─────────────────────────────────────────────────────────────────────────────
# HTML test interface
# ─────────────────────────────────────────────────────────────────────────────

_HTML_UI = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>The Empathy Engine</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
      font-family: 'Segoe UI', system-ui, sans-serif;
      color: #e2e8f0;
    }

    .card {
      background: rgba(255,255,255,0.06);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 20px;
      padding: 48px 40px;
      width: 100%;
      max-width: 560px;
      box-shadow: 0 25px 60px rgba(0,0,0,0.5);
      transition: box-shadow 0.3s ease;
    }
    .card:hover { box-shadow: 0 30px 80px rgba(0,0,0,0.6); }

    .logo {
      font-size: 2.6rem;
      text-align: center;
      margin-bottom: 6px;
    }
    h1 {
      text-align: center;
      font-size: 1.5rem;
      font-weight: 700;
      background: linear-gradient(90deg, #a78bfa, #60a5fa);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      margin-bottom: 4px;
    }
    .subtitle {
      text-align: center;
      font-size: 0.85rem;
      color: rgba(226,232,240,0.5);
      margin-bottom: 32px;
    }

    label {
      display: block;
      font-size: 0.8rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      color: #94a3b8;
      margin-bottom: 8px;
    }

    textarea {
      width: 100%;
      min-height: 130px;
      resize: vertical;
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 12px;
      padding: 14px 16px;
      color: #e2e8f0;
      font-size: 0.95rem;
      line-height: 1.6;
      transition: border-color 0.2s, box-shadow 0.2s;
      outline: none;
    }
    textarea:focus {
      border-color: #818cf8;
      box-shadow: 0 0 0 3px rgba(129,140,248,0.2);
    }

    button {
      margin-top: 18px;
      width: 100%;
      padding: 14px;
      border: none;
      border-radius: 12px;
      cursor: pointer;
      font-size: 1rem;
      font-weight: 700;
      letter-spacing: 0.03em;
      background: linear-gradient(90deg, #6366f1, #8b5cf6);
      color: #fff;
      transition: opacity 0.2s, transform 0.15s, box-shadow 0.2s;
      box-shadow: 0 4px 20px rgba(99,102,241,0.45);
    }
    button:hover:not(:disabled) { opacity: 0.9; transform: translateY(-2px); box-shadow: 0 8px 28px rgba(99,102,241,0.55); }
    button:active:not(:disabled) { transform: translateY(0); }
    button:disabled { opacity: 0.5; cursor: not-allowed; }

    #status {
      margin-top: 20px;
      padding: 12px 16px;
      border-radius: 10px;
      font-size: 0.9rem;
      display: none;
      align-items: center;
      gap: 10px;
    }
    #status.info  { background: rgba(99,102,241,0.15); border: 1px solid rgba(99,102,241,0.3); color: #a5b4fc; display: flex; }
    #status.error { background: rgba(239,68,68,0.12);  border: 1px solid rgba(239,68,68,0.3);  color: #fca5a5; display: flex; }

    .emotion-badge {
      display: inline-block;
      padding: 3px 12px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
    }
    .HAPPY      { background: #16a34a22; border: 1px solid #16a34a55; color: #4ade80; }
    .NEUTRAL    { background: #2563eb22; border: 1px solid #2563eb55; color: #60a5fa; }
    .FRUSTRATED { background: #dc262622; border: 1px solid #dc262655; color: #f87171; }

    #result {
      margin-top: 24px;
      padding: 20px;
      border-radius: 14px;
      background: rgba(255,255,255,0.04);
      border: 1px solid rgba(255,255,255,0.1);
      display: none;
    }
    #result .row {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 14px;
    }
    #result .row span { color: #94a3b8; font-size: 0.82rem; }

    audio {
      width: 100%;
      margin-top: 4px;
      border-radius: 8px;
      outline: none;
    }
    audio::-webkit-media-controls-panel { background: rgba(255,255,255,0.08); }

    .spinner {
      width: 16px; height: 16px;
      border: 2px solid rgba(165,180,252,0.3);
      border-top-color: #a5b4fc;
      border-radius: 50%;
      animation: spin 0.7s linear infinite;
      flex-shrink: 0;
    }
    @keyframes spin { to { transform: rotate(360deg); } }
  </style>
</head>
<body>
  <div class="card">
    <div class="logo">🎙️</div>
    <h1>The Empathy Engine</h1>
    <p class="subtitle">Emotion-aware AI voice — 100% offline</p>

    <label for="inputText">Your message</label>
    <textarea id="inputText" placeholder="Type something... e.g. "This is absolutely incredible!""></textarea>

    <button id="generateBtn" onclick="generate()">✨ Generate Speech</button>

    <div id="status"></div>

    <div id="result">
      <div class="row">
        <span>Detected emotion</span>
        <span id="emotionBadge" class="emotion-badge"></span>
      </div>
      <label style="margin-bottom:6px;">Audio playback</label>
      <audio id="audioPlayer" controls></audio>
    </div>
  </div>

  <script>
    async function generate() {
      const text = document.getElementById('inputText').value.trim();
      const btn   = document.getElementById('generateBtn');
      const status = document.getElementById('status');
      const result = document.getElementById('result');

      if (!text) {
        showStatus('Please enter some text first.', 'error');
        return;
      }

      btn.disabled = true;
      result.style.display = 'none';
      showStatus('<div class="spinner"></div> Detecting emotion and generating speech…', 'info');

      try {
        const res = await fetch('/speak', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text })
        });

        if (!res.ok) {
          const err = await res.json().catch(() => ({ detail: 'Unknown error' }));
          throw new Error(err.detail || `HTTP ${res.status}`);
        }

        const data = await res.json();

        // Update emotion badge
        const badge = document.getElementById('emotionBadge');
        const emojiMap = { HAPPY: '😊 HAPPY', NEUTRAL: '😐 NEUTRAL', FRUSTRATED: '😤 FRUSTRATED' };
        badge.textContent = emojiMap[data.emotion] || data.emotion;
        badge.className = 'emotion-badge ' + data.emotion;

        // Update audio player
        const fname = data.audio_file.split(/[\\/]/).pop();
        const player = document.getElementById('audioPlayer');
        player.src = '/play/' + fname;
        player.load();

        status.style.display = 'none';
        result.style.display = 'block';
      } catch (err) {
        showStatus('❌ ' + err.message, 'error');
      } finally {
        btn.disabled = false;
      }
    }

    function showStatus(html, type) {
      const el = document.getElementById('status');
      el.innerHTML = html;
      el.className = 'status ' + type;
      el.style.display = 'flex';
    }

    // Allow Ctrl+Enter to submit
    document.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') generate();
    });
  </script>
</body>
</html>
"""

# ─────────────────────────────────────────────────────────────────────────────
# Endpoints
# ─────────────────────────────────────────────────────────────────────────────


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def root() -> HTMLResponse:
    """Serve the interactive web test interface."""
    return HTMLResponse(content=_HTML_UI)


@app.post(
    "/speak",
    response_model=SpeakResponse,
    summary="Generate emotion-aware speech",
    description=(
        "Accepts text, detects its emotional tone using VADER sentiment "
        "analysis, modulates voice parameters accordingly, and returns a "
        "path to the generated MP3 file."
    ),
)
def speak(payload: SpeakRequest) -> dict[str, Any]:
    """Detect emotion and generate expressive speech audio.

    Args:
        payload: JSON body containing the text to synthesise.

    Returns:
        A :class:`~app.schemas.SpeakResponse` with *emotion* and *audio_file*.

    Raises:
        HTTPException 500: If the TTS engine encounters an error.
    """
    emotion: str = _detector.detect_emotion(payload.text)

    try:
        audio_path = _tts.generate_speech(payload.text, emotion)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    # Return a relative path  (output/audio_<ts>.wav)
    relative = audio_path.relative_to(audio_path.parent.parent)

    return {
        "emotion": emotion,
        "audio_file": str(relative).replace("\\", "/"),
    }


@app.get(
    "/play/{filename}",
    summary="Stream a generated audio file",
    description="Returns the MP3 file by filename so it can be played in a browser.",
)
async def play(filename: str) -> FileResponse:
    """Stream a previously generated WAV file.

    Args:
        filename: The bare filename (e.g. ``audio_1710000000000.mp3``).

    Returns:
        A :class:`~fastapi.responses.FileResponse` with the MP3 audio.

    Raises:
        HTTPException 404: If the requested file does not exist.
        HTTPException 400: If the filename contains path traversal characters.
    """
    # Guard against path traversal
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
