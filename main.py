"""Revision: draft was a generic film-review gag. Sharpened with a star
rating up front (critic voice), a concrete agent-filled year (47 side
quests, 3 a.m. contests), and the punchline moved to the unscheduled
sleep at the very end so the turn lands in one breath."""

import os

TEXT = (
    "Two stars: he hired an AI agent to fix his life; it automated 47 side "
    "quests, entered him in contests at 3 a.m., and still couldn't schedule sleep."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(TEXT) <= LIMIT, f"{len(TEXT)} chars over limit {LIMIT}"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
