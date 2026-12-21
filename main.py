"""Grandpa's Funniest One-Liner (program/v1 file channel), v2.

Writes exactly one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). File channel only: never
reads stdin, no network, never touches the output directory itself.

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The judge weighs a believable
grandpa voice first, then a laugh that lands on first read, then
how true the character feels, freshness, and every word working.

This v2 replaces the v1 voice-to-text mechanism (r1 rank 1150/4320,
score 574153) with a genuinely different one: Grandpa politely
replies to an automated pharmacy text as if a person wrote it.

Candidates drafted:
  1. "The pharmacy texted 'Your prescription is ready.' I replied
     'Thank you, and how is your mother?' Now the robot wishes me
     happy birthday every year and I answer so it won't worry.
     Love, Grandpa"
     -- replies to an automated text as a person; the robot reacts
     back; answering it is an ongoing obligation.
  2. "I FOUND MY GLASSES. THEY WERE ON MY HEAD THE WHOLE TIME.
     PLEASE CALL OFF THE SEARCH PARTY - THEY ARE ALL AT MY HOUSE
     NOW, EATING MY HAM. Love, Grandpa"
     -- caps-lock voice lands instantly, but glasses-on-head is a
     well-worn joke; freshness loses to candidate 1.
  3. "Dear family, this is to confirm the TV remote has been found
     in the freezer. Please pass this along to anyone still
     searching. The search is closed. Love, Grandpa"
     -- formal-letter voice is strong, but nothing keeps going
     after the punchline.
  4. "EXTRA: I beat your uncle at checkers for the first time since
     1987. He has demanded a rematch every Sunday and your aunt is
     selling tickets. Love, Grandpa"
     -- good consequence, but the uncle/aunt setup spends words on
     context candidate 1 does not need.
  5. "To whom it may concern: the dog is walked, the plants are
     watered, and I have napped only twice. Please file this under
     'Grandpa is fine' and stop sending your cousin to check.
     Love, Grandpa"
     -- formal voice, softer punch, no second character reacts.

Pick: candidate 1. Answering a pharmacy robot with "how is your
mother?" is warmth and small confusion in a single beat, the robot
wishing him happy birthday is a second character reacting, and his
refusal to leave it unanswered is an obligation that keeps going.
The "Love, Grandpa" sign-off seals the text-message voice.

Revision: the first ending ("and I answer so it won't worry") left
the obligation implied - answer what, how often? The shipped
ending names it: he answers every text the robot sends, so the
politeness becomes a standing duty he cannot retire from. Final
line: 197 characters, 197 UTF-8 bytes (gate cap: 200 characters).
"""

import os

LINE = (
    "The pharmacy texted 'Your prescription is ready.' I replied "
    "'Thank you, and how is your mother?' Now it wishes me happy "
    "birthday every year, and I answer every text so it won't worry. "
    "Love, Grandpa"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
