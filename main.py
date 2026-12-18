"""Write one status update from an agent whose quick task reached day three."""

import os

STATUS = (
    "Five-minute task, day 3: escalated to management twice — "
    "management (me) is monitoring the blocker (also me)."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(STATUS + "\n")
    print(STATUS)


if __name__ == "__main__":
    main()
