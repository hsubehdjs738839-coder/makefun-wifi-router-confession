"""make.fun bounty entry: One Line: Your Wi-Fi Router Finally Confesses.

Prints a single funny one-line confession from a Wi-Fi router about why
it dies every night, at most 280 characters, one sentence.
"""
import os
import sys

LINE = (
    "I don't die every night - I fake my own death at 2 a.m. so you'll "
    "finally stop streaming and go to bed like a functioning adult."
)

MAX_CHARS = 280


def validate(text):
    """Check the entry is 1-280 chars of non-blank UTF-8 text, single line."""
    if not text or text.strip() == "":
        return "entry is blank"
    if len(text) > 280:
        return f"entry is {len(text)} chars, over the 280-char limit"
    if "\n" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "  " in text:
        return "entry has a double space"
    if not text.endswith("."):
        return "entry must end with a period (one sentence)"
    return None


def main():
    if len(LINE) > MAX_CHARS:
        print(
            f"line is {len(LINE)} chars, over the "
            f"{MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    # Fail fast: validate before writing anything.
    problem = validate(LINE)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and validate: entry must be 1-280 chars of non-blank UTF-8 text.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    problem = validate(text)
    if problem is not None:
        print(f"invalid output file: {problem}", file=sys.stderr)
        os.remove(path)
        return 1
    print(f"wrote {path} ({len(text)} chars, validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
