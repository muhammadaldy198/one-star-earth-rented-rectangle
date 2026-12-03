"""One-star review of Earth, filed by a disappointed alien tourist."""

import os

ENTRY = (
    "I rented an empty rectangle for my vehicle, returned two minutes "
    "late, and found a second, more expensive rectangle of paper. "
    "One star; hospitality has a meter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 250 and ENTRY.count(". ") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
