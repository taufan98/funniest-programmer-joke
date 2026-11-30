# The One-Liner Room: Funniest Programmer Joke — make.fun bounty
# u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802
#
# Writes one original programmer joke to the output entry file.
# The joke: code that works on the first try is suspicious, not lucky —
# every programmer's first instinct is to hunt for what must be broken.
# The twist lands in the last clause ("looking for what I broke"),
# it reads like something said out loud at a desk, and every word
# earns its place. One line, 80 characters, no trailing newline.

import os
from pathlib import Path

LINE = (
    "The code worked first try. "
    "I spent the rest of the day looking for what I broke."
)


def main() -> None:
    text = LINE
    # Gate: 1-140 characters, exactly one line, no surrounding whitespace.
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry line must be 1-140 characters, got {len(text)}")
    if text.strip() != text or "\n" in text:
        raise SystemExit("entry line must be a single line with no surrounding whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read back and confirm the file holds exactly the validated line.
    if target.read_text(encoding="utf-8") != text:
        raise SystemExit("written entry does not match the validated line")
    print(f"Wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
