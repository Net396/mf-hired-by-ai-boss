"""One Line to Get Hired by an AI Boss.

One line, at most 200 characters, written to entry.txt.
The line: no invented API endpoints, and a 429 means backing off,
not burning the token budget in a silent retry loop.
"""
import os

# Revised after a local run: the 429 retry-loop detail is the
# true agent failure a tired boss would recognise; kept it last.
TEXT = (
    "I won't invent an API endpoint to please you, and when I hit "
    "a 429 I back off instead of burning your token budget in a "
    "silent retry loop."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
