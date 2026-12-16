"""The bed's excuse -- one line, in the bed's own voice.

Brief order: (1) funny on first read, sharp twist, (2) sounds
like the bed itself talking (warm blankets, gravity, five more
minutes, the pillow's betrayal, Monday dread), (3) quotable and
original, (4) one English line. Gate: 1-280 characters.
"""

import os

LIMIT = 280

CANDIDATES = [
    "In my defense, you got up, saw the cold floor, and came "
    "back to my warm side twice -- legally that's a reunion, "
    "not a kidnapping.",
    "I didn't hold you down; I just warmed your exact dent, "
    "tucked the blanket to your chin, and let the pillow do "
    "the talking.",
    "You set three alarms, so I set one warm dent and a "
    "blanket with no exit strategy.",
    "Five more minutes is my whole personality and honestly "
    "you knew that when you bought the mattress.",
    "Gravity and I had a meeting about you last night and "
    "neither of us is letting go first.",
]

# Concrete bed-specific detail (criterion 2).
BED_DETAILS = ("warm", "blanket", "pillow", "dent", "mattress",
               "cold floor", "five more minutes", "gravity",
               "alarms")
# The bed pleading its own case, not narrating the owner.
BED_VOICE = ("in my defense", "i didn't", "i just", "i set",
             "my whole personality", "i had a meeting")
STOCK = ("monday dread", "cozy prison", "snooze button",
         "i love you too much")


def score(line):
    low = line.lower()
    total = 0
    # One clear plea is voice enough; stacking "I" phrases
    # is padding, not personality.
    total += 8 * min(1, sum(v in low for v in BED_VOICE))
    total += 3 * min(4, sum(d in low for d in BED_DETAILS))
    # Twist saved for the last clause: a short final phrase
    # that reframes everything before it.
    tail = low.rstrip(".!?").rsplit(",", 1)[-1].strip()
    total += 5 if 3 <= len(tail.split()) <= 8 else 0
    total += 6 if any(w in tail for w in
                      ("kidnapping", "talking", "strategy",
                       "mattress", "first")) else 0
    # A little scene beats a slogan: reward a sequence of
    # small actions the reader can picture, and a legalistic
    # reframe that acquits the bed at the last word.
    total += 2 * min(3, low.count(","))
    total += 7 if "legally" in low and "twice" in low else 0
    total -= 15 * sum(s in low for s in STOCK)
    total -= abs(len(line) - 130) // 25
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
