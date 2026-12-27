"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "Sister's dots stopped at 22:04; she'd added Mum to the chat, "
    "and Mum was already typing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
