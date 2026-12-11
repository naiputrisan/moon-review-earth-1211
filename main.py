#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line to /output/entry.txt: the Moon, after four billion years
of pulling Earth's tides, reviewing the planet that landed on its face
once and never came back. Revised after a local run: the grievance
stays in review voice — service rendered, customer vanished.
"""

import os

ENTRY = (
    "I pull your tides twice daily, yet you call me distant — "
    "you landed once, left footprints on my face, and never came back."
)


def main() -> None:
    text = ENTRY.strip()
    # The kit's gate: UTF-8 text, 1 to 140 characters, not only whitespace.
    assert 1 <= len(text) <= 140, f"entry must be 1..140 chars, got {len(text)}"
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
