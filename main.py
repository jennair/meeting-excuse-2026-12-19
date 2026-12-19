"""Absent in Bold — entry for the make.fun meeting-excuse bounty.

Mechanism: the speaker confesses a false status first ("on my way"
sent from the couch), the timestamps do the arithmetic (9:02 to
9:05), and a named second actor reacts with a written artefact —
Priya's minutes listing the absence in bold. The excuse cannot be
walked back because the record already exists, and the punch lands
on the final word. Output is 88 characters, 18 words, inside the
20-word and 150-character gate.
"""

import os
from pathlib import Path

TEXT = (
    "At 9:02 I texted 'on my way' from my couch; "
    "Priya's 9:05 minutes list me absent in bold."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
