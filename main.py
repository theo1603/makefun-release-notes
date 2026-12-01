"""Write one brutally honest changelog line to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

ENTRY = "v2.4.1: Patched snooze loop — alarm rings once at 07:00; user wakes at 09:47 anyway. Bug #SNOOZE-9 closed as wontfix."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
