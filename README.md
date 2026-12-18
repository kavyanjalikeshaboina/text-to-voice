# 🔊 Text to Voice

Convert text into natural-sounding speech in 14 languages, including **Hindi, Telugu, Tamil, Bengali** and more.

## Features
- Type text **or** upload a `.txt` file
- 14 languages (10 Indian + 4 foreign)
- English accents: Indian, American, British, Australian
- Normal / slow speed
- Play in browser and download as **MP3**
- **No API key required** (needs internet)

## Setup
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
streamlit run app.py
```

## How It Works
1. Text is split into small sentences (gTTS does this automatically).
2. Each piece is sent to Google Translate's speech engine.
3. MP3 audio pieces are joined and returned.

General TTS pipeline: **Text → Normalization → Phonemes → Acoustic model (spectrogram) → Vocoder → Audio waveform**

## Tech Stack
| Part | Tool |
|------|------|
| UI | Streamlit |
| TTS | gTTS (Google Text-to-Speech) |

## Offline Alternative
Want it without internet? Use `pyttsx3` (uses your OS voices):
```python
import pyttsx3
engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.save_to_file("Hello world", "out.mp3")
engine.runAndWait()
```
For more natural AI voices, look at **Coqui XTTS** or **Piper TTS** (local neural TTS).

## Ideas to Extend
- PDF to audiobook
- Voice cloning with XTTS
- Combine with the Voice-to-Text project for a speech translator