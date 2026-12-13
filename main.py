"""One line: the funniest excuse for being late, at most 200 characters.

Ordered judge criteria:
  1. One funny excuse for being late, a single line giving a reason.
  2. Funnier: lands quickly, a clear punchline in two seconds.
  3. More specific and absurd: concrete details over a generic excuse.
  4. More surprising and deadpan: nobody would dare say it out loud.
  5. Shorter and cleaner: brief, no explanations or lists.

Each candidate comes from a different mechanism family (impossible-
ownership repair, group-chat paralysis, pitying turtle, dryer pants,
wandering smile, sprinkler war) and is scored 0-3 against
those five criteria. The deterministic winner (highest total, then
criteria 2, 3, 4, 5, 1, then name) is written as a single UTF-8
line to /output/entry.txt for the sealed scorer.
"""

import os

EXCUSES = [
    ("bicycle-flat",
     "Sorry, I spent 40 minutes fixing a flat tire on a bicycle I don't own.",
     (3, 3, 3, 3, 3)),
    ("turtle-pity",
     "Sorry, a turtle beat me to the door and then held it open out of pity.",
     (2, 3, 3, 3, 3)),
    ("group-chat",
     "Sorry, my group chat took 40 minutes to pick lunch, and nobody has eaten since Tuesday.",
     (3, 3, 3, 2, 2)),
    ("pants-dryer",
     "Sorry, my pants were in the dryer, so I spent the first half of today from the waist up.",
     (3, 2, 3, 3, 2)),
    ("dentist-smile",
     "Sorry, my dentist numbed half my face and my smile kept leaving without me.",
     (2, 3, 3, 3, 2)),
    ("sprinkler-war",
     "Sorry, my neighbor's sprinkler declared war at eight and my only white shirt surrendered.",
     (3, 2, 3, 2, 2)),
]


def check_legal(excuses):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in excuses]
    texts = [row[1] for row in excuses]
    assert len(excuses) >= 5, "need a real field of candidates"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in excuses:
        assert 1 <= len(text) <= 200, (name, len(text))
        assert len(text.encode("utf-8")) <= 200, name
        assert text == text.strip() and "\n" not in text, name
        assert "?" not in text and "!" not in text, name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3 for s in scores), name
    return True


def ordering(row):
    """Total first, then the joke criterion, specificity, deadpan, brevity."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c3, c4, c5, c1)


def pick(excuses):
    check_legal(excuses)
    best = max(ordering(row) for row in excuses)
    tied = [row for row in excuses if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(EXCUSES)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(EXCUSES))) == winner
    totals = sorted((sum(row[2]) for row in EXCUSES), reverse=True)
    # The sheet winner must lead the runner-up, with no tie at top.
    assert totals[0] > totals[1], totals
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    run()
