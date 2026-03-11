#!/usr/bin/env python3
import argparse
import json
import mimetypes
import os
import sys
import urllib.request
import urllib.error
import uuid

API_URL = "https://api.openai.com/v1/audio/transcriptions"
MODEL = "gpt-4o-mini-transcribe"


def _multipart_form(fields, files, boundary=None):
    if boundary is None:
        boundary = f"----OpenClawBoundary{uuid.uuid4().hex}"

    lines = []
    for name, value in fields.items():
        lines.append(f"--{boundary}")
        lines.append(f'Content-Disposition: form-data; name="{name}"')
        lines.append("")
        lines.append(str(value))

    for field_name, file_path, content_type in files:
        filename = os.path.basename(file_path)
        with open(file_path, "rb") as f:
            data = f.read()
        lines.append(f"--{boundary}")
        lines.append(
            f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"'
        )
        lines.append(f"Content-Type: {content_type}")
        lines.append("")
        lines.append(data)

    lines.append(f"--{boundary}--")
    lines.append("")

    body = bytearray()
    for part in lines:
        if isinstance(part, bytes):
            body.extend(part)
        else:
            body.extend(part.encode("utf-8"))
        body.extend(b"\r\n")

    content_type_header = f"multipart/form-data; boundary={boundary}"
    return bytes(body), content_type_header


def transcribe(file_path: str, api_key: str, language: str | None = None):
    if not os.path.exists(file_path):
        return {"ok": False, "error": "file_not_found"}

    ctype = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
    fields = {
        "model": MODEL,
        "response_format": "json",
    }
    if language:
        fields["language"] = language

    body, ctype_header = _multipart_form(
        fields=fields,
        files=[("file", file_path, ctype)],
    )

    req = urllib.request.Request(API_URL, method="POST", data=body)
    req.add_header("Authorization", f"Bearer {api_key}")
    req.add_header("Content-Type", ctype_header)

    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {
                "ok": True,
                "text": data.get("text", ""),
                "model": MODEL,
                "language": language,
            }
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="ignore") if hasattr(e, "read") else str(e)
        return {"ok": False, "error": f"http_{e.code}", "detail": detail}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main():
    p = argparse.ArgumentParser(description="Transcribe audio to text via OpenAI API")
    p.add_argument("--file", required=True, help="Path to audio file")
    p.add_argument("--language", default=None, help="Optional language hint, e.g. ru")
    args = p.parse_args()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print(json.dumps({"ok": False, "error": "missing_env_OPENAI_API_KEY"}, ensure_ascii=False))
        sys.exit(2)

    result = transcribe(args.file, api_key, args.language)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result.get("ok") else 1)


if __name__ == "__main__":
    main()
