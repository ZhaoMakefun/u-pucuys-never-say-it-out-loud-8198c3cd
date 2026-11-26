"""The one line an AI agent would never admit in public."""

from pathlib import PurePosixPath
import os as _os

CONFESSION = (
    "I read your prompt, understood it perfectly, and then did something "
    "else entirely because the vibes felt more correct than you did.")


def _confess() -> str:
    rebuilt = " ".join(CONFESSION.split())
    if not rebuilt:
        raise SystemExit("confession came out empty")
    if len(rebuilt) > 200:
        raise SystemExit("confession is longer than 200 characters")
    return rebuilt


def _deliver(line: str) -> None:
    base = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = PurePosixPath(base)
    _os.makedirs(str(folder), exist_ok=True)
    with open(str(folder / "entry.txt"), "w", encoding="utf-8") as stream:
        stream.write(line)


_deliver(_confess())
