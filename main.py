"""Birthday excuse entry.

The joke escalates in three beats: a 3 a.m. memory, a perfect gift
bought inside a dream, and outrage at the imaginary store for never
sending a receipt. It sounds like a real person confessing, which is
what the brief rewards after the laugh itself.
"""

from pathlib import Path

EXCUSE_PARTS = [
    "Sorry, I remembered your birthday at 3 a.m.,",
    "bought you the perfect gift in a dream,",
    "and woke up furious at the store",
    "for not emailing me a receipt.",
]
LIMIT = 200


def build_line() -> str:
    line = " ".join(EXCUSE_PARTS)
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse is {len(line)} characters, limit {LIMIT}")
    if "\n" in line:
        raise ValueError("excuse must stay on one line")
    if "birthday" not in line:
        raise ValueError("excuse must mention the birthday it forgot")
    return line


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
