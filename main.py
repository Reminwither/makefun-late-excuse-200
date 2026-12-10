"""Write the competition entry to <output dir>/entry.txt.

Contract
--------
* Output file: ``entry.txt`` inside the output directory.
* Output directory: ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
  The directory is created if it does not already exist.
* File contents: exactly ``ENTRY`` (UTF-8), with **no** trailing newline.
* Dependencies: Python standard library only.
"""

from __future__ import annotations

import os

ENTRY = (
    "Sorry \u2014 I got dressed in the dark, put both legs down one trouser "
    "leg, and spent ten minutes as a mermaid with a deadline."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_directory() -> str:
    """Return the output directory, honouring ``MAKEFUN_OUTPUT_DIR``."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(directory: str) -> str:
    """Create ``directory`` if needed and write ``ENTRY`` to it.

    Returns the path of the written file.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main() -> None:
    write_entry(output_directory())


if __name__ == "__main__":
    main()
