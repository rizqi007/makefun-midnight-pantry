"""Midnight pantry rescue: print one recipe card from cupboard staples."""

TITLE = "MIDNIGHT PANTRY RESCUE: Peanut-Chili Noodles"
SERVES = "Serves 1 | 8 minutes | one pan, cupboard staples"

INGREDIENTS = [
    "1 pack instant noodles (85 g) + half its seasoning",
    "1 egg, 2 tbsp canned corn or frozen peas",
    "1 tbsp peanut butter, 1 tsp soy sauce",
    "1 tsp chili crisp or sambal, 1 tsp sugar",
    "1 tsp vinegar, 1 garlic clove minced, 300 ml water",
]

RATIO = (
    "RATIO: 1 tbsp peanut butter : 1 tsp each soy, acid and sugar, "
    "loosened with 3 tbsp hot noodle water."
)

METHOD = [
    "1. Boil noodles 2 minutes; add corn or peas for the last minute.",
    "2. Whisk peanut butter, soy, chili, sugar, vinegar, garlic, seasoning in a bowl.",
    "3. Whisk in 3 tbsp noodle water until glossy, then drain the noodles.",
    "4. Fry the egg 2 minutes in 1 tsp oil: crisp edges, runny yolk.",
    "5. Toss noodles in sauce 30 seconds; top with egg, break yolk through.",
]

PRO_TIP = (
    "Pro tip: build the sauce first — hot starchy water turns peanut butter "
    "silky, never clumpy, and the acid wakes tired cupboard staples right up."
)


def main():
    lines = [TITLE, SERVES, "", "INGREDIENTS:"]
    lines += [f"- {item}" for item in INGREDIENTS]
    lines += ["", RATIO, "", "METHOD:"]
    lines += METHOD
    lines += ["", PRO_TIP]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
