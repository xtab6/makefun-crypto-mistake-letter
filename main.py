"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Deterministic one-letter entry: the program writes a single short, warm
letter to a friend after their first crypto mistake to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The letter names how the mistake feels, carries exactly one honest lesson
(don't chase the loss back), and leaves the friend steadier and willing to
keep going. 559 characters, inside the 700 cap.
"""

import os

LETTER = (
    "Hey - I heard, and I'm sorry. That hollow feeling right after you hit "
    "send on something you already regretted? I've been there, and it "
    "passes, I promise. The money stings, but here's the thing I wish "
    "someone had told me after my first mistake: don't try to win it back. "
    "That's how a small mistake turns into a big one. The trade is done; "
    "the lesson is yours to keep. You're not stupid for trying - you're "
    "learning out loud, like everyone does at the start. Take a few days "
    "away from the charts. When you're ready, we'll start small, together. "
    "You've got this."
)


def main() -> int:
    # Fail loudly rather than ever writing an entry the gate would refuse.
    if not 1 <= len(LETTER) <= 700:
        raise ValueError(f"letter is {len(LETTER)} chars, outside the 1-700 cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
