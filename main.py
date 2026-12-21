"""Write one funny snooze excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Please, five more minutes — yesterday-me committed the late night, "
    "and today-me is an innocent bystander begging for witness protection."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
