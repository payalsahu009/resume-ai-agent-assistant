"""Summarise a resume PDF with local Ollama."""

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
from urllib.request import Request, urlopen

from pypdf.errors import PdfReadError

from candidate_profile import CandidateProfile, REVIEW_PROMPT
from extract_resume_text import extract_resume_text


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:1.7b"
PROMPT_PATH = Path(__file__).with_name("prompts") / "resume_summary.txt"
LIST_FIELDS = ("education", "skills", "work_and_internships", "projects")
PROFILE_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": ["string", "null"]},
        **{name: {"type": "array", "items": {"type": "string"}} for name in LIST_FIELDS},
    },
    "required": ["name", *LIST_FIELDS],
    "additionalProperties": False,
}


def parse_profile(content: str) -> CandidateProfile:
    data = json.loads(content)
    if not isinstance(data, dict) or set(data) != set(PROFILE_SCHEMA["required"]):
        raise ValueError("The model must return exactly the five candidate profile fields.")
    if data["name"] is not None and not isinstance(data["name"], str):
        raise ValueError("The name must be text or null.")
    for name in LIST_FIELDS:
        values = data[name]
        if not isinstance(values, list) or not all(isinstance(value, str) for value in values):
            raise ValueError(f"{name} must be a list of strings.")
    return CandidateProfile(**data)


def summarise_resume(resume_text: str) -> CandidateProfile:
    if not resume_text.strip():
        raise ValueError("No selectable text found. Please use a text-based PDF export.")

    prompt = PROMPT_PATH.read_text(encoding="utf-8")
    payload = {
        "model": MODEL,
        "stream": False,
        "think": False,
        "format": PROFILE_SCHEMA,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": resume_text},
        ],
    }
    request = Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=120) as response:
        result = json.load(response)
    message = result.get("message") if isinstance(result, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Ollama returned no summary text.")
    return parse_profile(content)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Path to the resume PDF")
    args = parser.parse_args()

    try:
        profile = summarise_resume(extract_resume_text(args.pdf))
    except (OSError, PdfReadError, ValueError) as error:
        print(f"Could not summarise the resume: {error}", file=sys.stderr)
        return 1

    print(json.dumps(asdict(profile), indent=2))
    print(f"\n{REVIEW_PROMPT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
