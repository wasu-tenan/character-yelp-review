"""Write a one-line Yelp review from a game character about its player."""

import os
from pathlib import Path


LINE = (
    "1 star: Level 87, 99 Elixirs in my bag, and he let a level-3 slime "
    "kill me saving them 'for the final boss' — who is also killing me. "
    "Sir, I died holding a pharmacy. Would not respawn."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
