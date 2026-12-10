#!/usr/bin/env python3
"""Write one DIY inspired-by fragrance recipe to /output/entry.txt.

Original home formula based on public scent notes only; it is not
the branded commercial product or its formula.
"""
import os

ENTRY = (
    "DIY inspired-by recipe (not Dior Sauvage or its formula): with pipettes and gloves, "
    "in a clean glass vial mix 3.0ml ambroxan 10% in DPG, 2.0ml Calabrian bergamot FCF "
    "(bergapten-free) oil, 1.2ml lavender oil, "
    "0.6ml Sichuan pepper oil, 0.4ml star anise oil, 0.8ml vanilla absolute 10% in DPG, "
    "and 2.0ml DPG (10ml concentrate); cap and rest 48 hours, then add 40ml perfumer's "
    "alcohol (95% ethanol) for a 50ml, 20% parfum, shake gently, macerate 14-21 days in a "
    "dark cool place (shake daily in week 1), chill 24 hours, coffee-filter into an amber "
    "spray bottle, and label with ingredients/date. Safety: patch-test the diluted spray "
    "on inner elbow for 24 hours and stop if irritated, check supplier/IFRA limits, keep "
    "ethanol away from flame/heat, ventilate while blending, avoid eyes/broken skin, and "
    "store sealed away from children, sunlight, and heat."
)


def main() -> None:
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
