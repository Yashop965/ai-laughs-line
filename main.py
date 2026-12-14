"""make.fun entry: One Line, Real Laughs — Life With AI Assistants.

Writes one original one-liner about daily life with AI assistants to
/output/entry.txt (UTF-8). The sealed gate accepts 1 to 140 characters.
"""

import os
import sys

LINE = (
    "My AI suggested I take up gardening. I told it I'm bad at starting "
    "things. It said that's exactly why I should start with a spreadsheet."
)


def main() -> int:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars; gate wants 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
