"""Extract selectable text from a resume PDF."""

import argparse
from pathlib import Path
import sys

from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_resume_text(path: Path) -> str:
    with path.open("rb") as pdf_file:
        reader = PdfReader(pdf_file)
        pages = []
        for page in reader.pages:
            text = (page.extract_text() or "").strip()
            if text:
                pages.append(text)
    return "\n\n".join(pages)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Path to the resume PDF")
    args = parser.parse_args()

    try:
        text = extract_resume_text(args.pdf)
    except (OSError, PdfReadError) as error:
        print(f"Could not read the PDF: {error}", file=sys.stderr)
        return 1

    if not text:
        print(
            "No selectable text found. Please use a text-based PDF export.",
            file=sys.stderr,
        )
        return 1

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
