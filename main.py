"""Write the Fresh Start entry line."""

import os
from pathlib import Path

LINE = (
    "You don't need a new identity by Friday; keep one small promise today, "
    "then another tomorrow, until trust in yourself has evidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
