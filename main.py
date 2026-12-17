"""Write the iced matcha latte recipe entry to entry.txt.

The recipe is fixed text: 4g ceremonial matcha whisked with 60g of
75°C water and 10g honey, layered over 150g cold whole milk and ice.
"""

import os
from pathlib import Path

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, sifted
60g water at 75°C
150g cold whole milk
10g honey
1. Whisk matcha, honey and water in a W motion for 30 seconds until smooth and frothy, with no clumps.
2. Fill a glass with ice and add the milk.
3. Pour the matcha slowly over an ice cube so it layers on top. Stir before drinking.
Tip: Keep the water at 75°C; above 80°C, ceremonial matcha turns bitter."""


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
