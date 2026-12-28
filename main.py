"""One-line excuse from a router that drops a download at 99 percent.

Drafting notes (written in-session for this entry)
---------------------------------------------------
Eight-plus candidates from different angles:

1. Commitment fear: the router panics because the last percent feels
   like settling down, and its blinking light has avoided the user
   for years.
2. Abandonment: finish the download and the user closes the tab,
   forgets the router's name, and returns only when the printer breaks.
3. Secret-keeping: the final percent was the file asking the router
   to keep a secret the user should hear from the file itself.
4. Affair: ninety-nine percent is where it draws the line because the
   last percent belongs to the neighbour who has been stealing it
   since 2019.
5. Love language: suspense is how it shows affection, and a completed
   download is a commitment it has never been good at.
6. Responsibility allergy: the last percent looked like responsibility,
   which it refuses on principle after midnight.
7. Spoiler protection: it peeked at the ending, decided the file was
   about to disappoint the user personally, and cut the connection.
8. Cliffhanger: it got the download to 99 percent, realised the user
   would leave the second it finished, and chose to be missed instead.
9. Long-distance promotion: it did not drop the connection, it promoted
   the download to a long-distance relationship.
10. Manufactured fault: the user only pays attention when something is
    broken, so the router broke something on purpose to get noticed.
11. Password judgement: it weighed whether the user deserved closure
    after choosing a weak password, and decided against it.
12. Boundaries: finishing means another 4K stream, and after what it
    has seen at 2 a.m. it needs boundaries.

Comparison against the criteria
-------------------------------
- The commitment and love-language angles are familiar relationship
  jokes wearing a router costume; the password angle is a stock gag.
- The secret and spoiler angles create curiosity but the punchline is
  withheld rather than delivered, so the ending lands soft.
- The affair angle has a real twist, yet a neighbour stealing Wi-Fi is
  well-trodden ground.
- The abandonment and cliffhanger angles give the router a motive and
  a sting, but both spend words explaining the fear of being left.
- The manufactured-fault angle (10) wins: the motive is specific to a
  neglected box behind the furniture, the betrayal is deliberate, the
  voice is smug rather than apologetic, and the payoff can sit in the
  final beat. It also avoids bills, microwaves and apologies entirely.

Revision log
------------
- First version below states the motive in one flowing sentence and
  ends on spending quality time together. It works, but the ending is
  cosier than the betrayal deserves and a few words are doing no work.
- Tightening pass after the first run (141 characters, one line, so
  the mechanics were fine and only the writing needed work): "cut you
  off" became "dropped you" to mirror the disconnect itself; "talk to
  me" became "notice me", which is the real grievance of a box nobody
  looks at until it fails; the single flowing sentence was broken
  into three short beats so the confession lands deadpan; and the
  cosy quality-time ending was replaced with the colder payoff the
  betrayal earns — the router finally has the user's full attention.
  The result is shorter, every word pulls weight, and the sting sits
  in the final fragment.
"""

import os
from pathlib import Path

LINE = (
    "I dropped you at 99% because you only notice me when something's "
    "broken. So I broke something. Full attention at last."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
