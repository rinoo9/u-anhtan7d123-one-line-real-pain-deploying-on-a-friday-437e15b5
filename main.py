# SPDX-License-Identifier: MIT
"""Write the one-line entry for the Friday deploy bounty."""

import os

ENTRY = (
    "I deployed Friday at 4:58 p.m.; by 5:03 I was telling Mom "
    "her birthday dinner had a live status page and a rollback plan for the cake."
)


def main():
    # The grader reads entry.txt from the output directory it provides.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
