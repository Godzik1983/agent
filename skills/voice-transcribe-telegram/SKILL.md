---
name: voice-transcribe-telegram
description: Transcribe inbound voice/audio files (especially Telegram .ogg/.opus voice messages) into text using local faster-whisper (offline, no cloud API). Use when user sends a voice note and asks to convert it to text, summarize spoken content, or extract key points from audio.
---

Transcribe Telegram voice messages to text.

## Requirements

- Python 3.8+.
- ffmpeg installed.
- `faster-whisper` installed in local venv (`/root/.openclaw/workspace/.venv`).

## Usage

```bash
python3 skills/voice-transcribe-telegram/scripts/transcribe_audio.py \
  --file /path/to/voice.ogg
```

Optional language hint:

```bash
python3 skills/voice-transcribe-telegram/scripts/transcribe_audio.py \
  --file /path/to/voice.ogg --language ru
```

## Output

Script prints JSON:

- `ok`: boolean
- `text`: transcription text
- `model`: model name
- `language`: detected/requested language
- `error`: present when failed

## Notes

- Accepts common audio containers (`.ogg`, `.opus`, `.mp3`, `.wav`, `.m4a`).
- Keep responses concise; if user asks, provide full transcript and short summary.
