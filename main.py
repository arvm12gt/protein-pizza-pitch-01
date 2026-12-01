#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch to /output/entry.txt. The pitch is built on
real numbers, not slogans: every ingredient is named with its weight
and its protein, and the weights add up to exactly 1,000 g with
173 g of protein. The numbers below are honest, standard values:
flour ~10 g protein/100 g, 0% Greek yogurt ~10 g/100 g, passata
~1 g/100 g, low-fat mozzarella ~28 g/100 g, chicken breast
~31 g/100 g, turkey pepperoni ~20 g/100 g, mushrooms ~3 g/100 g.
"""

import os

TEXT = (
    "One kilo, 173g of protein, and it still tastes like pizza. The base is "
    "200g flour folded with 200g Greek yogurt \u2014 no yeast, no waiting, it "
    "rolls out in five minutes. Add 100g passata, 150g low-fat mozzarella, "
    "250g sliced chicken breast, 50g turkey pepperoni and 50g mushrooms: "
    "1,000g on the scales, 173g of protein in the maths. Bake 12 minutes at "
    "220\u00b0C until the edges blister and the cheese pulls. The yogurt "
    "keeps the crust tender, the chicken does the heavy lifting \u2014 a "
    "whole pizza you can finish, no compromise."
)


# (weight_g, protein_g) per ingredient, standard values rounded
# to the nearest gram. The pitch's numbers are checked against
# this table before anything is written.
INGREDIENTS = [
    ("flour", 200, 20),
    ("Greek yogurt", 200, 20),
    ("passata", 100, 1),
    ("low-fat mozzarella", 150, 42),
    ("chicken breast", 250, 78),
    ("turkey pepperoni", 50, 10),
    ("mushrooms", 50, 2),
]


def main() -> None:
    # Self-gate: the sealed scorer requires UTF-8 text of 1-600
    # characters, not only whitespace.
    body = TEXT.strip()
    assert 1 <= len(body) <= 600, f"pitch is {len(body)} chars"
    assert body.strip(), "pitch is blank"
    # The pitch claims 1,000g and 173g of protein: prove it from
    # the ingredient table, so a typo in the text cannot ship.
    total_weight = sum(w for _, w, _ in INGREDIENTS)
    total_protein = sum(p for _, _, p in INGREDIENTS)
    assert total_weight == 1000, f"ingredients weigh {total_weight}g"
    assert total_protein == 173, f"ingredients carry {total_protein}g protein"
    assert "1,000g" in body and "173g" in body, "pitch lost its numbers"
    # OUTPUT_DIR is overridable for local testing; the grader uses
    # /output. Never remove, rename or re-permission the directory
    # itself — it may be a root-owned mount point.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
