"""Release Notes From Real Life — one brutally honest changelog line.

The program assembles a single changelog line about the snooze-button
habit and writes it to /output/entry.txt. Stdlib only: no network, no
clock, no randomness, so the output bytes are identical on every run.
"""

import os

# --- the line, in three beats -------------------------------------------
#
# Beat 1 states the "fix", beat 2 reports what the user actually did,
# beat 3 is the punchline, and it lands last on purpose: the user did
# not learn from the fix, they filed a request for more of the bug.

VERSION = "v2.4.2"
THE_FIX = "Snooze capped at 9 presses per morning."
THE_TRUTH = "User burned all 9 by 07:12 and woke at 09:47."
THE_ASK = "Filed a feature request: raise the cap."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160  # the bounty's gate: 1 to 160 characters, one line


def build_line() -> str:
    """Join the three beats into the single changelog line."""
    return " ".join((f"{VERSION}: {THE_FIX}", THE_TRUTH, THE_ASK))


def check_line(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    line = build_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
