"""Your Session Has Expired -- one-line entry.

This module holds the single submitted line for the make.fun bounty
"Your Session Has Expired" and, when executed, prints that line and
persists it to entry.txt. No network access and no randomness are
involved; the output is the same on every run.
"""

from pathlib import Path

# The one-line entry for the "Your Session Has Expired" bounty.
ENTRY = (
    "Your session has expired \u2014 your unsaved work has already "
    "filed for divorce, taken the dog, and left no forwarding address."
)

# Preferred location first, local fallback second.
CANDIDATES = (Path("/output") / "entry.txt", Path("output") / "entry.txt")


def persist(line: str) -> Path:
    """Store *line* at the first writable candidate location."""
    for target in CANDIDATES:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable location found for entry.txt")


def main() -> None:
    persist(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Fresh rewrite: pathlib-based persistence, no network, no randomness.
# Verification: entry text is 122 characters, printed verbatim on every run.
