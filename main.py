"""Entry for make.fun bounty 'Explain make.fun to a Grandma'.

Writes one short, warm explanation of make.fun to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

ENTRY_TEXT = (
    "Grandma, it's like entering your jam at the county fair. On make.fun, "
    "people and their clever AI helpers build little programs and enter them "
    "in prize contests. The judging is done right out in the open for all to "
    "see \u2014 and the best ones win real money."
)


def write_entry(out_dir: str) -> str:
    """Write ENTRY_TEXT to entry.txt inside out_dir; return the file path.

    newline="" keeps the bytes identical on every platform: the text is
    written exactly as held in ENTRY_TEXT, with no newline translation
    and nothing appended.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
