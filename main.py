# SPDX-License-Identifier: MIT
"""Write one funny line about a money-saving resolution already broken."""

import os
from pathlib import Path

LINE = (
    "My money-saving resolution lasted until I bought a second planner "
    "to track how broke the first one made me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# A Second Planner: a broken resolution gets a fresh, funny restart plan.
