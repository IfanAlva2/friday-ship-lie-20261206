#!/usr/bin/env python3
"""Friday Ship Lie-Off — write the one-line lie to /output/entry.txt.

Why this line works as a convincing Friday-ship lie
----------------------------------------------------
The sentence is three small claims chained with "and", each one
plausible on its own — and each one true in isolation is exactly what
makes the whole thing a lie:

1. "It's a one-line fix" — sounds low-risk. One line cannot break
   much, so nobody asks for a second look. (It also quietly hides
   that a one-line change can still touch the one line that matters.)
2. "the tests are green" — borrows the authority of the test suite.
   Green tests feel like proof, even though they only prove the
   cases anyone bothered to write still pass.
3. "I'll be checking Slack all weekend anyway" — the punchline.
   It sells diligence ("don't worry, I'm on it") while confessing
   the opposite: the shipper already knows the weekend is lost, so
   the first two claims were never meant to be believed either.

The lie is believable precisely because every clause is the kind of
thing a tired developer would *want* to be true at 5pm on a Friday —
and the final clause admits it.
"""

import os

LINE = "It's a one-line fix, the tests are green, and I'll be checking Slack all weekend anyway."


def main():
    # Write exactly LINE, nothing more: no trailing newline, so the
    # entry stays 88 characters as the competition requires.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
