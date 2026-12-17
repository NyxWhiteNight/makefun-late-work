"""Write the late-to-work excuse line to the entry file."""

import os
from pathlib import Path

LINE = "I wasn't late for work. I was aggressively early for tomorrow's shift."
MAX_CHARS = 140


def main() -> None:
    if not LINE.strip():
        raise ValueError("line must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters; limit is {MAX_CHARS}")
    if "http" in LINE.lower():
        raise ValueError("line must not contain a link")
    if LINE != LINE.strip():
        raise ValueError("line must not have surrounding whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
