"""The Office One-Liner Open.

Writes one fresh office joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I printed the 62-page deck nobody will read, then watched Greg "
    "reply-all to the entire company asking if anyone could print it "
    "for him."
)


def main() -> None:
    # Self-check the competition gate: one joke, 1-280 chars, no stock lines.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, gate is 1-280"
    for stock in ("circling back", "per my last email", "thinking outside the box"):
        assert stock not in LINE.lower(), f"stock line slipped in: {stock}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
