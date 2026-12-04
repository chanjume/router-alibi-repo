#!/usr/bin/env python3
"""Write one WiFi router alibi one-liner to /output/entry.txt.

Entry: the router excuses itself to Mara for dropping her bank call.
Named person (Mara), one measurable number (47 saved passwords forgotten),
and a second escalating, irreversible beat (it rebooted twice, then wiped
the passwords it was supposed to guard). One sentence, one line, 140 max.
"""
import os

LINE = "Sorry, Mara — I dropped your call with the bank at 9:41 to update my firmware, then rebooted twice and forgot 47 of your saved passwords."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, limit 140"
    assert LINE.count(".") >= 1, "entry must read as a finished sentence"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    main()
