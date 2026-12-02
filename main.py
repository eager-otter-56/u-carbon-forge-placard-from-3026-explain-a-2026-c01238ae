#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card (a single sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os
import stat

TEXT = (
    "This self-propelled floor disc cleaned the dwelling unattended, "
    "mapping each room and ingesting cables, coins and socks, yet spent "
    "much of each day trapped beneath the sofa, beeping until it was "
    "lifted free by a resident who had, in most cases, given it a name."
)


def check_gate(text: str) -> None:
    # Kit gate: UTF-8 text of 1 to 280 characters, not only white space,
    # and the brief requires a single sentence.
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry is only white space"
    body = text[:-1] if text.endswith(".") else text
    assert text.endswith(".") and not any(p in body for p in ".!?"), (
        "entry must be exactly one sentence"
    )


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
