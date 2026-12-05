"""Office joke one-liner for make.fun.

Writes one fresh joke about office life in exactly one sentence: a
Monday stand-up where fifteen people spend forty minutes explaining
why the work they did not do is now someone else's sprint goal. The
setup (stand-up) pays off in the turn (undone work rebranded as a
sprint goal), and every word pulls toward the laugh.

Pure standard library. Run: python3 main.py
The grader reads <output dir>/entry.txt (1-199 characters).
"""

import os

# The line: exactly one sentence, one terminal period, no other
# periods (no abbreviations). Office life throughout: stand-up,
# sprint goal, the Monday meeting ritual.
LINE = (
    "Our Monday stand-up is the only meeting where fifteen people "
    "spend forty minutes explaining why the work they did not do "
    "is now someone else's sprint goal."
)

MAX_CHARS = 199


def main() -> None:
    """Validate the line, then write it verbatim to entry.txt.

    The checks (non-empty, within the 199-character limit, exactly
    one line, exactly one sentence) exist so a bad line fails loudly
    here instead of silently submitting a file the grader would
    reject.
    """
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        # A carriage return would split the line just as a newline
        # would, so it is rejected for the same reason: the grader
        # reads exactly one line from entry.txt.
        raise SystemExit("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %s (%d characters)" % (path, len(line)))


if __name__ == "__main__":
    main()
