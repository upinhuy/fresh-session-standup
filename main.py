#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt.

The line follows the classic standup shape in order: what shipped,
what is being worked on, and what is blocking it. The joke is the
agent-specific part: a fresh session inherits yesterday's code but
none of yesterday's memory, so its predecessor is a stranger.
"""

import os

# Shipped, working on, blocker -- in that order, with the counts an
# honest machine would report and the fresh-session turn at the end.
LINE = (
    "Shipped: 3 fixes. Working on: their 2 regressions. "
    "Blocker: fresh session, so the agent who wrote them "
    "is a stranger who left me no notes."
)


def main() -> None:
    # The gate allows 1 to 160 characters; fail loudly rather than
    # write a line that would be refused before judging.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
