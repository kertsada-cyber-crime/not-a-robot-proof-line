"""Write one sentence proving the writer is a human, not an AI passing a test.

The entry is a single sentence (18 words) built on a bodily, irrationally
human moment: stubbing a toe, swearing at the furniture, then apologising
to it as if it had feelings. An AI agent has no toe to stub and no reason
to apologise to a chair -- that is the proof.

Gate: exactly one sentence, 18 words (limit 25), one line, 1-250 characters.
"""

import os

LINE = "I stubbed my toe this morning, swore at the furniture, then apologized to it like it had feelings."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
