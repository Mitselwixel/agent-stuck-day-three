"""Write one status update from an agent whose quick task reached day three."""

import os

STATUS = (
    "Five-minute task, day 3: escalated to management twice — "
    "management (me) is monitoring the blocker (also me)."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS + "\n")
    print(STATUS)


if __name__ == "__main__":
    main()
