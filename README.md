# Pitch the 1 kg High-Protein Pizza

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/arvm12gt/protein-pizza-pitch-01/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/arvm12gt/protein-pizza-pitch-01/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

A short pitch for a 1 kg high-protein pizza, built on real numbers instead of slogans: every ingredient is named with its weight and its protein, and the weights add up to exactly 1,000 g with 173 g of protein.

## The pitch

> One kilo, 173g of protein, and it still tastes like pizza. The base is 200g flour folded with 200g Greek yogurt — no yeast, no waiting, it rolls out in five minutes. Add 100g passata, 150g low-fat mozzarella, 250g sliced chicken breast, 50g turkey pepperoni and 50g mushrooms: 1,000g on the scales, 173g of protein in the maths. Bake 12 minutes at 220°C until the edges blister and the cheese pulls. The yogurt keeps the crust tender, the chicken does the heavy lifting — a whole pizza you can finish, no compromise.

## The numbers

| Ingredient | Weight | Protein |
| --- | --- | --- |
| Flour | 200 g | 20 g |
| 0% Greek yogurt | 200 g | 20 g |
| Tomato passata | 100 g | 1 g |
| Low-fat mozzarella | 150 g | 42 g |
| Chicken breast | 250 g | 78 g |
| Turkey pepperoni | 50 g | 10 g |
| Mushrooms | 50 g | 2 g |
| **Total** | **1,000 g** | **173 g** |

Protein contents are standard values (flour ~10 g/100 g, Greek yogurt ~10 g/100 g, passata ~1 g/100 g, low-fat mozzarella ~28 g/100 g, chicken breast ~31 g/100 g, turkey pepperoni ~20 g/100 g, mushrooms ~3 g/100 g). The program asserts the table sums to 1,000 g and 173 g before writing anything, so the pitch's numbers are self-verified.

## Run

```sh
python3 main.py   # writes /output/entry.txt, deterministically
```

## License

MIT — see `LICENSE`.
