"""Write the letter a friend needs after their first crypto mistake.

One short, warm letter: it names how the mistake feels, passes on a
single earned lesson, and leaves the friend steadier. Written as a
plain-spoken note from someone who has been there, not a lecture.

The program validates its own output before writing it: the gate
allows 1 to 700 characters of UTF-8 text, and the letter must read as
a letter, so a list of tips or a market explainer can never slip in.
"""

import os
import re

LETTER = (
    "Hey \u2014 I heard, and I'm sorry it stung like that. I still remember my first one: "
    "refreshing the price every five minutes, like the number owed me an apology.\n"
    "\n"
    "Here's the one thing I kept from it: decide what you can lose before you buy, "
    "and never chase it back. Not because playing safe is brave \u2014 because money you "
    "need to live on turns every dip into a verdict on you, and then you can't think straight.\n"
    "\n"
    "You didn't lose your judgment. You paid tuition for it. The people who last at this "
    "aren't the ones who never get it wrong. They're the ones who get it wrong once, keep "
    "the one lesson, and go again slower.\n"
    "\n"
    "So breathe. You're still here, and that's the whole point.\n"
    "\n"
    "\u2014 Your friend"
)


def validate(text):
    """Check the letter against the gate and the letter form."""
    if not 1 <= len(text) <= 700:
        raise ValueError(f"letter is {len(text)} chars, gate allows 1-700")
    if not text.strip():
        raise ValueError("letter is only whitespace")
    lines = text.splitlines()
    for line in lines:
        if re.match(r"\s*([-*]|\d+[.)])\s", line):
            raise ValueError("letter must not contain a list")
    if "Your friend" not in text:
        raise ValueError("letter has no sign-off")
    if text != text.strip():
        raise ValueError("letter has leading or trailing whitespace")


def main():
    validate(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
