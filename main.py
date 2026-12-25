"""One-line ramen recipe entry.

Draft candidates workshopped (char counts verified in-session):
1. (206) Simmer pork bones and chicken wings 8 hours for tonkotsu, season
   with soy tare, boil thin noodles 45 seconds, top with chashu, ajitama,
   scallions and pickled ginger, and torch the chashu fat before serving.
   -> Over the limit and not cookable tonight.
2. (158) Boil instant noodles in water, add the seasoning packet, crack in
   an egg, top with scallions and hot sauce, and eat straight from the pot
   for maximum comfort.
   -> Cookable but vague; no real broth build or memorable trick.
3. (200) Simmer 500ml chicken stock 15 min with ginger, garlic, shiitake;
   season with 3 tbsp soy, 1 tbsp mirin, sesame oil; boil fresh ramen
   90 sec; top 6½-min egg, scallions, nori, chili crisp; pre-warm bowl.
   -> Complete, but semicolons read like a list and the trick is weak.
4. (193) Fry garlic and ginger in sesame oil, add 500ml chicken-dashi,
   2 tbsp miso, 1 tbsp soy, 1 tsp sugar; boil fresh ramen 90 sec; top with
   6½-min egg, corn, scallions, nori; finish black-garlic oil.
   -> Concrete, but the finish is a garnish, not a memorable trick.
5. WINNER (198): toasting the miso builds the broth, tahini faking
   tonkotsu richness is the specific, surprising trick, quantities and
   both timings (90 sec noodles, 6½-min egg) make it cookable tonight,
   and it flows as one sentence with no list punctuation.
"""

import os
from pathlib import Path

LINE = (
    "Toast 2 tbsp miso, garlic, ginger in sesame oil, whisk in 500ml "
    "chicken-dashi and 1 tbsp tahini to fake tonkotsu richness, boil fresh "
    "ramen 90 sec, top with 6½-min egg, scallions, nori, chili crisp."
)


def validate_line(line):
    """Assert the entry obeys the gate: one line, one sentence, <=200 chars."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 200, f"entry is {len(line)} chars, limit is 200"
    assert line.endswith(".") and line.count(".") == 1, "one sentence only"
    return len(line)


def main():
    validate_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # No trailing newline: the gate counts every character in the file.
    path.write_text(LINE, encoding="utf-8")
    return path


if __name__ == "__main__":
    main()
