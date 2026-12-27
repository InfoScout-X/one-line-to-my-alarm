"""One Line You Say to Your Alarm Clock.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "Five more minutes and I swear I'll become a morning person, hydrate, journal, and stop setting you like a liar at 6:30."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Half-asleep bargaining: escalating self-improvement promises traded for five minutes.
