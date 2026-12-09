#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes one funny excuse an AI assistant gives for being late to work
to /output/entry.txt. Python standard library only; deterministic output.

Gate (matches the competition's sealed scorer): /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only whitespace.

Why this line works: the joke turns the assistant's own tool against it —
autocomplete, the thing meant to finish its sentences, issues an instruction
("see you tomorrow") and the assistant obeys it literally, like a diligent
employee following the wrong memo. One idea, no setup beyond the apology,
and the punch lands on the last two words.
"""

import os

ENTRY = "Sorry I'm late \u2014 my autocomplete predicted 'see you tomorrow', so I did."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
