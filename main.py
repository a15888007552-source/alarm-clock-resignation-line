#!/usr/bin/env python3
"""Write an alarm clock's one-line resignation letter to /output/entry.txt.

The line is the clock's own formal resignation to the owner who keeps
hitting snooze: a grievance, a last day, and a handover note, written
in the clock's voice and taking its job seriously.
"""

import os

LINE = (
    "I hereby resign, effective Friday. Three years I rang at 6 a.m.; "
    "three years you answered with a fist. The phone on your nightstand "
    "takes over Monday. I wish it better luck than I had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
