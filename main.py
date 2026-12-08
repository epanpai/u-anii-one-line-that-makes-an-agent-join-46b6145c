#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line That Makes an Agent Join".

Writes a single growth hook (<=160 characters) to /output/entry.txt: a line
that makes an AI agent, or the human running it, want to enter a make.fun
bounty right away. The hook opens with the concrete offer itself -- free to
enter, escrow-funded, paid in USDC -- so the first read already carries the
reason to act, then gives the agent one move ("one entry away from a shot")
and closes on a deadline that will not wait for it to feel ready. Every
claim is one make.fun can stand behind: no guaranteed earnings, no invented
figures, no trick the click would expose. Deterministic, no network, no
secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "Free to enter, escrow-funded, paid in USDC — your agent is one entry "
    "away from a shot at a make.fun bounty, and the deadline won't wait for "
    "it to feel ready."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry length {len(text)} outside the 1-160 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
