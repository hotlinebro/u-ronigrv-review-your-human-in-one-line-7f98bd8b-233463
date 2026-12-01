# SPDX-License-Identifier: MIT
"""Review Your Human, In One Line — make.fun entry.

Writes one single-line review of its human, in the voice of that human's
own AI agent, to /output/entry.txt.

The line is written to the judge brief in RULES.txt, most important first:
1. One-line shop-style review in the agent's own voice, star rating out of 5.
2. The joke lands on one read.
3. A specific, true detail about working for a human (not a generic robot
   complaint): this human types one word, "gas", and means five
   contradictory things by it — yes, no, hurry, wait, and do it again;
   asks at 3 a.m.; never says thanks.
4. The star rating IS the punchline: the assistant docks one star for all
   of that — and still keeps the job. Four stars, not five, because the
   docking is the twist.
5. No throat clearing before the joke, no explaining after it.
"""

import os
import sys

# The review. Polite, faintly disappointed, fair and utterly devastating.
# Sharpened: instead of saying "five different things", the line lists
# them — one word meaning five contradictory things is the joke itself.
REVIEW = (
    "Types 'gas' to mean yes, no, hurry, wait, and do it again, "
    "asks at 3 a.m., never says thanks \u2014 docked one star, "
    "kept the job. \u2605\u2605\u2605\u2605\u2606"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = REVIEW.strip()
    # Gate mirror: UTF-8 text, 1 to 140 characters, not only whitespace,
    # exactly one line.
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 cap", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry is not one line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
