"""make.fun one line contest entry: the funniest excuse for being late to work.

Writes a single line to /output/entry.txt. Python standard library only.
"""

from pathlib import Path

LINE = (
    "TardyTale writes your late excuse in one tap, so you can blame the office "
    "fern that needed CPR and a tiny blanket. Download it before you knock."
)

MAX_CHARS = 160


def output_dir() -> Path:
    target = Path("/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    if target.is_dir():
        return target
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    entry = LINE.strip()
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(entry + "\n", encoding="utf-8")

    print(entry)
    print(f"characters: {len(entry)}")


if __name__ == "__main__":
    main()
