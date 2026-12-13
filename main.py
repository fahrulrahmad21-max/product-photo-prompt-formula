"""Product photo prompt formula plus one filled example, at most 780 characters."""

import os

SLOTS = (
    "[PRODUCT] on [SURFACE], [BACKGROUND colour] seamless backdrop, "
    "[LIGHT: softbox left 45 degrees], [ANGLE: 3/4 eye-level], "
    "[LENS: 85mm f/8], [PROPS: 1-2, blurred behind], [MOOD], photorealistic, "
    "label tack-sharp, no text, no hands, square crop, "
    "negative space in top third."
)
EXAMPLE = (
    "Matte black ceramic mug on wet slate, warm beige seamless backdrop, "
    "softbox left 45 degrees plus white bounce right, 3/4 eye-level, "
    "85mm f/8, one steam curl, blurred coffee beans behind, cosy morning "
    "mood, photorealistic, glaze tack-sharp, no text, no hands, square crop, "
    "negative space in top third."
)


def build_entry() -> str:
    """Combine the reusable slot formula with its filled example."""
    return f"FORMULA: '{SLOTS}' EXAMPLE: '{EXAMPLE}'"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 780, len(entry)
    assert len(entry.split()) < 120, len(entry.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
