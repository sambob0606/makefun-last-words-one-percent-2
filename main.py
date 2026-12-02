"""Emit the final line for the Last Words at One Percent bounty."""

import os

LINE = (
    "You ignored 99 chances to find a cord, so my last percent "
    "dies holding your boarding pass and 47 open tabs."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    emit()
