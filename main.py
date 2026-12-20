"""The Funniest One-Line Excuse for Forgetting a Birthday: one line, at most 200 characters.

A human, specific excuse: the 3 a.m. memory, the dream purchase, and blaming the store for the missing receipt escalate in one breath.
"""

import os

ENTRY = 'Sorry, I remembered your birthday at 3 a.m., bought you the perfect gift in a dream, and woke up furious at the store for not emailing me a receipt.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
