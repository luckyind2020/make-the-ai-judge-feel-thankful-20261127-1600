"""Write the thank-you text for the AI judge to /output/entry.txt.

The text lives in entry.txt next to this file, so the program stays a
small, deterministic writer: read, validate, write. No network, no
randomness, no clock — the same input always produces the same output.
"""

from pathlib import Path


def load_text() -> str:
    """Read the entry text from the file beside this script."""
    text_path = Path(__file__).with_name("entry.txt")
    return normalize(text_path.read_text(encoding="utf-8"))


def normalize(text: str) -> str:
    """Make the output byte-stable: LF endings, no trailing blank lines."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text.rstrip("\n") + "\n"


def validate(text: str) -> str:
    """Keep the gate happy: 1-1000 Unicode code points, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text is empty")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} characters, over the 1000 limit")
    return text


def main() -> None:
    text = validate(load_text())
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
