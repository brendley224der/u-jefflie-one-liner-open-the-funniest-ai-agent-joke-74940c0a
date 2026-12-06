#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents (one line, at most 280 characters)
to /output/entry.txt. Pure standard library only.
"""

import os

JOKE = (
    "I asked my AI agent to double-check its answer, so it apologized twice, "
    "invented a citation, and confidently confirmed the answer it had just made up."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
