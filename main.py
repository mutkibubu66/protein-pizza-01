"""Pitch the 1 kg High-Protein Pizza.

Writes a short, convincing pitch for a 1 kg high-protein pizza recipe
to /output/entry.txt. The sealed gate requires UTF-8 text of 1 to 600
characters, not only whitespace -- this script validates that before
writing.
"""

import os

PITCH = (
    "One kilo, 135 g of protein, and it still tastes like a Friday-night pizza. "
    "The crust is a Greek-yogurt dough -- 300 g fat-free Greek yogurt folded into "
    "250 g self-raising flour -- so it's soft, chewy, and already carrying "
    "about 50 g of protein. On top: 120 g tomato sauce, 180 g low-fat mozzarella "
    "and 150 g grilled chicken breast, finished with cherry tomatoes and oregano. "
    "That's roughly 135 g of protein across the whole 1 kg pizza, baked in a "
    "home oven at 220 C in 18 minutes. No powders, no weird ingredients -- just "
    "a proper pizza that happens to hit your macros."
)


def main() -> None:
    pitch = PITCH.strip()
    if not pitch or len(pitch) > 600:
        raise ValueError(
            f"pitch must be 1-600 characters, got {len(pitch)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pitch)
    print(f"Wrote {len(pitch)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
