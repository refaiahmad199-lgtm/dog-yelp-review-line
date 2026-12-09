import os
from pathlib import Path

REVIEW = (
    "★★★★☆ The Mailman: shows up daily, smells of adventure, brings zero treats. "
    "I filed my complaint through the door at full volume. Would absolutely chase again."
)


def write_entry():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    file_path = out / "entry.txt"
    file_path.write_text(REVIEW, encoding="utf-8")
    os.chmod(file_path, 0o644)


if __name__ == "__main__":
    write_entry()
