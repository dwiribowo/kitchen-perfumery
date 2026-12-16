"""Kitchen perfumery recipe — make.fun bounty entry.

Writes the recipe to /output/entry.txt and prints it.
"""

import os

LINE = "Blue Kitchen (10 g): lemon oil 1.2 g, grapefruit oil 1.0 g, mint oil 0.3 g, ginger oil 0.5 g, cedarwood oil 2.0 g, sandalwood oil 1.5 g, incense oil 0.5 g, perfumer's alcohol 3.0 g. Add oils to alcohol, swirl, rest 48 hours, macerate 2 weeks in a dark bottle, shaking daily. Patch-test on inner elbow for 24 hours; stop if irritation occurs."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
