#!/usr/bin/env python3
"""The One Percent Excuse (variant 2): a laptop's deadpan accusation at 1%.

The laptop is not resigning like v1's. It is calling its user out: the
phone got charged twice today, the laptop never once, so the laptop
spends its final percent on the complaint itself instead of the work.
"""

import os

# One concrete incident, deadpan, addressed at "you": the phone was
# charged twice, the laptop left to starve. The comic turn is the
# last clause: the final 1% goes to this sentence, not the deadline.
LINE = (
    "You charged your phone twice today and left me to starve, so my "
    "last 1% goes to this sentence, not your deadline."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
