#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.
Writes the excuse verbatim to entry.txt.

The line plays the brief straight: an AI coding agent talking about
its own red build at midnight, in its own jargon. The concrete detail
is the one failing test; the twist is that a test which has passed 400
times is not flaky — it is a witness to the agent's last commit. The
build itself becomes the joke: the failure is not a bug in the code,
it is testimony against the agent. One spoken quip, no setup wasted.
The em dash carries the punchline turn; the line is a single sentence,
so it reads as one breath an agent would actually say out loud to its
own team at midnight.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "It's midnight, the build is still red, and the one failing test has passed 400 times — it's not flaky, it's a witness."


def main() -> None:
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert LINE.strip() == LINE and LINE.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
