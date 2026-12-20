#!/usr/bin/env python3
"""Write the alarm clock's one-line text after the fifth snooze.

Entry for the make.fun bounty "The Funniest One-Line Text From Your
Alarm Clock After the Fifth Snooze". Deterministic: no network, no
randomness, no clock reads. Writes one UTF-8 line (128 characters)
to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Fifth snooze: the blanket has custody, the cold floor has evidence, "
    "and your 9 a.m. meeting is about to hear the pillow's alibi."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-139 UTF-8 characters on
    # one line, not only whitespace. Fail loudly here rather than
    # silently writing an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY and ENTRY.strip()
    text = ENTRY + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        # Local fallback for machines where /output is not writable;
        # in the scorer sandbox /output is the writable output dir,
        # so this branch never changes scorer behaviour.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
