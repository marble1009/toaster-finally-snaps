#!/usr/bin/env python3
"""One Line: Your Toaster Finally Snaps (make.fun).

Writes the toaster's first line to /output/entry.txt.
Locally (no writable /output), prints it instead.
"""
import os

LINE = "I didn't burn your toast. I was sending smoke signals for help."


def main():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
