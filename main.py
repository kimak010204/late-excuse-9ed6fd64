"""Write one deadpan late excuse (1-200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late. The self-checkout accused me of stealing a $0.38 banana, "
    "and I stayed to clear my name in front of a teenager."
)


def main():
    assert 1 <= len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
