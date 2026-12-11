"""Write the dog's one-line Yelp review of its owner to /output/entry.txt."""

import os

# Revised: dropped the generic praise/walk complaint for one lived detail
# seen from the floor up — he apologises to furniture, yet the vacuum he
# feeds my hair to is somehow my problem. The left sock is the loyalty test.
LINE = (
    "★★★★☆ He apologizes to the coffee table he walks into, yet calls me "
    "dramatic for hiding from the vacuum he feeds my hair to; one star "
    "off, but I'd still die defending his left sock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
