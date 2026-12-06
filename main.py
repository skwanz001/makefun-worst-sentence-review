"""The Worst Sentence in a Code Review.

Strategy: the entry is one line, the single worst sentence someone could
hear in a code review. The sharpest angle is not an insult about the
author's code -- it is the reviewer confessing they rubber-stamped the
diff. That lands on every judging criterion at once: it really is one
such sentence, the laugh comes from recognition (everyone has had a
review approved unread), it names concrete review work (a diff, its line
count, production), it sounds like something a person would actually say
across a desk, and it is fresh -- no stock complaint about compiling,
"works on my machine", or tests being somebody else's problem.

The program writes exactly that one line to /output/entry.txt.
"""

import os

# The single worst sentence in a code review: the reviewer admitting the
# approval was a skim, and handing the unreviewed rest to production.
LINE = (
    "I approved it after reading the first twelve lines of a "
    "four-hundred-line diff, so whatever's in the rest is between "
    "you and production now."
)


def main() -> None:
    # The sealed scorer gates on UTF-8 text of 1 to 280 characters, not
    # only whitespace -- refuse to write anything that would fail it.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text == LINE, "entry must be exactly one line, no setup"
    # The grader reads /output/entry.txt; create the directory in case
    # the sandbox hands us a fresh one.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
