"""Generate a Good Girl-inspired DIY kitchen perfumery recipe."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = (
    "Good Girl-Inspired Kitchen Perfume (40.0 g | 15% Eau de Parfum)\n"
    "\n"
    "Formula (IFRA-compliant, alcohol-soluble cosmetic oils):\n"
    "- Top (0.9 g): Almond 0.4 g, Coffee 0.5 g\n"
    "- Heart (2.1 g): Tuberose 0.9 g, Jasmine sambac 1.2 g\n"
    "- Base (3.0 g): Tonka bean 1.2 g, Cacao 0.6 g, Vanilla 1.2 g\n"
    "- Carrier (34.0 g): Perfumer's alcohol (95% neutral)\n"
    "Total: 6.0 g concentrate (15%) + 34.0 g carrier = 40.0 g (~48 mL)\n"
    "\n"
    "Mixing & Maceration:\n"
    "1. Work in a ventilated, flame-free area with a 0.01 g scale and clean 60 mL dark glass bottle.\n"
    "2. Weigh base, heart, then top oils (tare before each). Swirl 30 s to blend oils.\n"
    "3. Slowly add 34.0 g perfumer's alcohol; cap tightly and swirl 60 s (do not shake).\n"
    "4. Label date. Macerate/cure 3-4 weeks in a cool, dark cabinet (15-20 C), swirling weekly so notes marry.\n"
    "\n"
    "Safety: Patch test 1 drop on inner forearm; wait 24 h and stop if irritated. "
    "Flammable: keep away from flame, heat, sparks, eyes, broken skin, children & pets. "
    "External use only; do not ingest.\n"
)


def main() -> None:
    char_count = len(RECIPE)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Recipe length {char_count} is outside the allowed "
            f"{MIN_CHARS}-{MAX_CHARS} character range."
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
