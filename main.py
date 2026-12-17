"""Print one three-word production outage alert with its parenthetical reason.

The setup borrows the proudest phrase in site reliability, undercuts it
with a single dry word, and lets the parenthetical deliver the physical,
ridiculous reason the redundancy never stood a chance.
"""

import os

LINE = "High Availability, Allegedly (both replicas, one plug)"


def main() -> None:
    print(LINE)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local runs may not have a writable /output; the printed line
        # above is the entry either way.
        pass


if __name__ == "__main__":
    main()
