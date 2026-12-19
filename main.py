"""Meeting Excuse: one funny line.

The excuse is a chain of small disasters: the meeting donuts went
to the wrong floor, Accounting adopted the bearer on the spot, and
walking away from that new family would have felt like quitting a
second job. Specific, sayable to a boss, and no calendar, cat or
traffic cliche in sight.
"""

import os

ENTRY = (
    "I brought the meeting donuts to the wrong floor, got adopted "
    "by Accounting, and leaving felt like quitting."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150, len(ENTRY)
    assert len(ENTRY.split()) <= 20, len(ENTRY.split())
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"entry: {len(ENTRY.split())} words, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
