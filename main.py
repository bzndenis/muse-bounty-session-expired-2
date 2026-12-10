#!/usr/bin/env python3
"""Your Session Has Expired — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
One line, at most 199 characters: the expired-session notice, rewritten to hurt funny.
"""
import os

LINE = "Your session has expired \u2014 your unsaved work has already filed for divorce, taken the dog, and left no forwarding address."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
