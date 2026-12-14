"""Write the one-line Taste of Home entry to the output path.

The entry is a single home-recipe line (197 characters, within the
competition's 200-character limit) naming a dish and the one trick
that makes it taste like home. The program is deterministic, uses
only the standard library, and makes no network calls: every run
writes exactly the same line.

By default the line goes to ``/output/entry.txt``; setting the
``OUTPUT_DIR`` environment variable redirects it to
``$OUTPUT_DIR/entry.txt`` for local checks.
"""

import os
from pathlib import Path

LINE = (
    "Mum's pork & chive dumplings taste of home: she seals each pleat "
    "with ginger water squeezed from the filling, so the first steaming "
    "bite floods, scalds, and reignites the vinegar-vs-chilli-oil war."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_PATH = Path("/output") / OUTPUT_FILENAME


def main() -> None:
    """Write LINE (plus a trailing newline) to the output path."""
    output_dir = os.environ.get("OUTPUT_DIR")
    output_path = (
        Path(output_dir) / OUTPUT_FILENAME if output_dir else DEFAULT_OUTPUT_PATH
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
