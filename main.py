#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

The joke lands on a familiar AI failure: the assistant reads the
whole inbox, spots the one urgent thread, and then calmly parks it
forever. Setup promises competence; the last word snaps it shut.
"""

import os

# Judge-filter winner (71/100); kept verbatim at 94 characters.
ENTRY = "My AI read my entire inbox, found the one urgent thread, and helpfully scheduled it for never."


def output_path() -> str:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write exactly the entry text, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}: {ENTRY}")


if __name__ == "__main__":
    main()
