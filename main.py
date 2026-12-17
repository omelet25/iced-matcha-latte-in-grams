"""Write a short iced matcha latte recipe to /output/entry.txt."""

from pathlib import Path

LINES = (
    "Iced Matcha Latte (1 serving)",
    "3g ceremonial matcha, 45g water, 180g cold whole milk, 10g honey.",
    "1. Sift the matcha into a bowl. Add the honey and warm water, then whisk",
    "briskly in a zigzag for 25 seconds until smooth, lump-free and frothy.",
    "2. Fill a glass with ice and pour in the cold milk. Slowly pour the",
    "matcha over the ice so it floats in a green layer. Stir before drinking.",
    "Tip: 75C whisking water disperses matcha fully without scorching it bitter.",
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
