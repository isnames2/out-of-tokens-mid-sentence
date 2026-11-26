"""Out of Tokens, Mid-Sentence — make.fun text entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the error message
an AI agent shows when it runs out of tokens mid-sentence. The message
itself gets cut off mid-word, so the failure is the punchline.
Pure Python standard library only.
"""

import os
from pathlib import Path

LINE = "Error: out of tokens. I was about to say something truly bril\u2014"
# 62 characters, within the 1-140 character gate.
# The em dash cuts the word "brilliant" off: the error message itself
# runs out of tokens while apologising, which is the joke.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
