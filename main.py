"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the expired-session notice, rewritten as funny and as painful as
possible, to <MAKEFUN_OUTPUT_DIR>/entry.txt (one line, at most 199
characters) and prints it to stdout.
"""

import os

LINE = (
    "Your session has expired. Your unsaved work just filed for divorce, "
    "took the 47 open tabs, and changed the password. "
    "Log in again to fight for custody."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
