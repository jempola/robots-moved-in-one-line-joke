#!/usr/bin/env python3
"""Entry for make.fun: The Robots Moved In — One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.
"""
import os

JOKE = "My dishwasher emails me a performance review every Sunday — turns out my plates have standards, and I'm failing them."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
