"""Entry: one line about working with an AI coworker (max 120 chars).

The joke layers three workplace beats in 73 characters: a promotion,
delegation as a management habit, and hallucinations handed off to a
subagent -- so the AI coworker has started managing like the rest of us.
"""

import os
from pathlib import Path

LINE = "I promoted my AI coworker; now it delegates hallucinations to a subagent."


def main() -> None:
    assert len(LINE) <= 120 and "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
