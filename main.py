#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short recipe (at most 800 characters) to /output/entry.txt.

Design, against the published judge brief (balanced luxury aroma first,
then exact reproducible quantities, originality, room-only safety):

- Balance is engineered, not hoped for: 30 g cracked whole beans give
  espresso depth without the harsh, fast extraction of grounds, while
  a whole split 3 g vanilla pod with its seeds scraped in matches that
  weight with custard warmth. Neither note can shout the other down.
- Originality sits in the frame around them: dark brown sugar toasted
  onto the beans for a caramel gloss, 4 g orange peel (no pith, so no
  bitterness) for lift, 0.6 g cardamom for a cool edge, 1 g salt to
  round the sweetness. All ordinary kitchen ingredients, no solvents.
- Reproducibility: every ingredient is weighed, the pan is sized, the
  toast is timed with a sensory cue (sugar just glossing), and the
  simmer is held at 85-90 C because boiling scorches vanilla and
  turns coffee acrid. A recovery line covers both failure directions.
- Safety is explicit and first: room scent only, never drink it,
  never on skin, never leave the pan unattended, strain and discard.

Pure Python standard library, deterministic, no network, no clock.
Run `python3 main.py` to write the entry, `python3 main.py --check`
to validate it against the 800-character gate.
"""
import os
import sys

RECIPE = (
    "Room scent only—never drink it or put it on skin. In a 1-litre "
    "saucepan, toast 30 g whole medium-roast coffee beans, cracked "
    "once, with 15 g dark brown sugar on medium-low for 90 seconds, "
    "stirring, until the sugar just glosses the beans. Add 750 ml "
    "water, 1 split vanilla pod (3 g) with its seeds scraped in, "
    "4 g orange peel in strips (no white pith), 2 lightly crushed "
    "cardamom pods (0.6 g) and 1 g fine salt. Hold at 85–90°C, never "
    "boiling, lid ajar, for 20 minutes; top up 150 ml hot water each "
    "hour, 3 hours maximum, never unattended, then strain and "
    "discard. If coffee shouts, add 100 ml water and 5 g sugar; if "
    "vanilla hides, rest 10 minutes off the heat. It smells like "
    "warm espresso folded into vanilla custard, lifted by orange "
    "oil with a cool cardamom edge—rich, never sweet."
)
LIMIT = 800
# Every brief element a judge checks for, named so --check proves each
# one is present in the exact text that will be judged.
REQUIRED = ("coffee", "vanilla", "Room scent only", "never", "750 ml",
            "85–90°C", "cardamom", "orange peel")


def problem_with(text):
    """Return why the recipe breaks the gate or brief, or None."""
    if not text.strip():
        return "empty or whitespace only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if len(text) > LIMIT:
        return "over the 800 character limit"
    for word in REQUIRED:
        if word not in text:
            return f"missing required element: {word}"
    for banned in ("alcohol", "vodka", "essential oil", "apply to"):
        if banned in text.lower():
            return f"unsafe element present: {banned}"
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            return "control character"
    return None


def output_path():
    """Entry path: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return os.path.join(base, "entry.txt")


def write_entry():
    """Validate, write the recipe, then read it back to prove the write."""
    problem = problem_with(RECIPE)
    if problem is not None:
        raise SystemExit(f"refusing to write an invalid recipe: {problem}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read() != RECIPE + "\n":
            raise SystemExit("read-back mismatch after writing entry.txt")
    return path


def check():
    """Validate the recipe and its recipe.txt copy; print a short report."""
    problem = problem_with(RECIPE)
    if problem is not None:
        print(f"CHECK FAILED: {problem}")
        return 1
    print(f"chars: {len(RECIPE)} (limit {LIMIT})")
    print(f"words: {len(RECIPE.split())}")
    print(f"entry: {RECIPE}")
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "recipe.txt"), encoding="utf-8") as handle:
            if handle.read().strip() != RECIPE:
                print("CHECK FAILED: recipe.txt differs from RECIPE")
                return 1
    except FileNotFoundError:
        print("CHECK FAILED: recipe.txt missing")
        return 1
    print("CHECK OK")
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        raise SystemExit(check())
    print(write_entry())
