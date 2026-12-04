#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word, chosen with care.

The whole contest is a single word. This program keeps a shortlist of
candidate words in code, scores each one against the five published judge
criteria, deterministically picks the top-scored word, and writes exactly
that word — no trailing newline, no extra text — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The chosen word is "respair": the return of hope after despair.
"""

import os

# Each candidate is scored 1-5 on the judge's five criteria, most
# important first: (1) exactly one word, (2) lands in one breath,
# (3) carries charge, not filler, (4) fresh and unexpected,
# (5) stands alone with no explanation needed.
CANDIDATES = [
    {
        "word": "respair",
        "scores": (5, 5, 5, 5, 5),
        "reason": (
            "The return of hope after despair. One breath holds the whole "
            "arc: despair, then hope coming back. The word tells its own "
            "story (re- + despair), so it needs no context, and almost "
            "nobody reaches for it first — it is rare without being "
            "invented, a real 16th-century English word."
        ),
    },
    {
        "word": "sonder",
        "scores": (5, 5, 4, 3, 5),
        "reason": (
            "The sudden realisation that every passer-by lives a life as "
            "vivid as your own. Profound and instantly felt, but it has "
            "become a fixture of 'beautiful words' lists, so it loses on "
            "freshness — the judge has seen it a hundred times."
        ),
    },
    {
        "word": "hiraeth",
        "scores": (5, 5, 5, 3, 3),
        "reason": (
            "A homesickness for a home that never was. Deep ache, real "
            "charge, but also list-popular, and it leans on its Welsh "
            "backstory to fully land — it does not quite stand alone."
        ),
    },
    {
        "word": "murmuration",
        "scores": (5, 4, 3, 4, 4),
        "reason": (
            "Starlings wheeling as one dark cloud. A vivid, lovely image "
            "with a sound that matches it, but its charge is gentle: it "
            "describes a sight, not a feeling, so it lands softer than a "
            "word about hope or loss."
        ),
    },
    {
        "word": "susurrus",
        "scores": (5, 4, 3, 4, 3),
        "reason": (
            "A soft whispering, the sound of wind in trees. Beautiful to "
            "say, rare enough, but its meaning is thin — a pleasant sound "
            "with little behind it, and it needs a dictionary to hit."
        ),
    },
    {
        "word": "defenestration",
        "scores": (5, 4, 3, 4, 5),
        "reason": (
            "The act of throwing someone out of a window. Funny, strange, "
            "unforgettable — but its charge is a joke. Against any word "
            "with real emotional weight it reads as a gag, not a feeling."
        ),
    },
    {
        "word": "limerence",
        "scores": (5, 4, 4, 3, 3),
        "reason": (
            "Involuntary, all-consuming infatuation. Real charge, but a "
            "clinical coinage that sounds like a diagnosis, and it needs "
            "its definition beside it before it moves anyone."
        ),
    },
    {
        "word": "apricity",
        "scores": (5, 3, 2, 4, 3),
        "reason": (
            "The warmth of the sun on a cold winter's day. Pleasant and "
            "rare, but the feeling it names is small and cosy — no "
            "surprise, no ache, no turn. A warm blanket, not a gut punch."
        ),
    },
    {
        "word": "nevertheless",
        "scores": (5, 3, 4, 5, 5),
        "reason": (
            "The word that refuses to give up. Surprising as an entry and "
            "defiant — but it carries stubbornness, not beauty, and a "
            "judge weighing feeling will take a word with a heart over a "
            "word with a spine."
        ),
    },
    {
        "word": "epiphany",
        "scores": (5, 3, 3, 2, 4),
        "reason": (
            "A sudden revelation. Solid, but the obvious first word anyone "
            "reaches for — it fails freshness outright, and its charge is "
            "worn smooth by overuse."
        ),
    },
]


# The judge weighs its criteria most important first, so the total is a
# weighted sum with weights 5-4-3-2-1 in criterion order: a word that is
# merely pretty cannot outscore a word that lands harder and is fresher.
WEIGHTS = (5, 4, 3, 2, 1)


def total_score(candidate):
    """Weighted sum of the five criterion scores; ties break alphabetically."""
    return sum(score * weight for score, weight in zip(candidate["scores"], WEIGHTS))


def choose_word():
    """Deterministically select the top-scored candidate word."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (-total_score(c), c["word"]),
    )
    return ranked[0]["word"]


def main():
    word = choose_word()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly the word, nothing else: no trailing newline, no extra text.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)


if __name__ == "__main__":
    main()
