#!/usr/bin/env python3
import argparse
import json
import os
import sys


def transcribe_local(file_path: str, language: str | None = None, model_size: str = "small"):
    if not os.path.exists(file_path):
        return {"ok": False, "error": "file_not_found"}

    try:
        from faster_whisper import WhisperModel
    except Exception:
        return {"ok": False, "error": "missing_faster_whisper"}

    try:
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        segments, info = model.transcribe(file_path, language=language, vad_filter=True)
        text = " ".join(s.text.strip() for s in segments if s.text).strip()
        return {
            "ok": True,
            "text": text,
            "model": f"faster-whisper:{model_size}",
            "language": getattr(info, "language", language),
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main():
    p = argparse.ArgumentParser(description="Transcribe audio to text via local faster-whisper")
    p.add_argument("--file", required=True, help="Path to audio file")
    p.add_argument("--language", default=None, help="Optional language hint, e.g. ru")
    p.add_argument("--model", default="small", help="Model size: tiny/base/small/medium/large-v3")
    args = p.parse_args()

    result = transcribe_local(args.file, args.language, args.model)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result.get("ok") else 1)


if __name__ == "__main__":
    main()
