"""Too Big for the Phone — Grandpa's Funniest One-Liner entry.

Writes the single-line joke to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output), exactly as the grader expects.
"""

import os

# Grandpa vs. the tomato that has been lifting weights since June.
ONE_LINER = (
    "I tried to send a picture of my tomato, but it was too big for the phone. "
    "Picture a tomato that's been lifting weights since June."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
