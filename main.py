#!/usr/bin/env python3
"""Deterministic entry generator: Kitchen Perfumery (Bleu-inspired)."""
from pathlib import Path

ENTRY = """Grapefruit-Ginger over Creamy Sandalwood (50.0 g, 16% oils)
42.0 g perfumer's alcohol
3.2 g sandalwood oil
0.6 g cedarwood oil
0.4 g incense oil
2.2 g grapefruit oil
1.4 g ginger oil
0.2 g mint oil
Total: 50.0 g.
1) Stir sandalwood, cedarwood and incense into the alcohol in a clean amber bottle until clear.
2) Seal and cold-macerate in the fridge (dark, upright) 7 days, shaking gently daily; let the bottle reach room temperature before opening.
3) Add grapefruit, ginger and the mint trace last, seal, fridge-macerate 3 more days, then rest 24 hours at room temperature. Paper-filter only if hazy.
Patch test: dab a drop on the inner forearm, wait 24 hours; do not use if irritation occurs, avoid eyes and broken skin, keep away from flame.
"""


def main() -> None:
    out_dir = Path("/output")
    target = out_dir / "entry.txt" if out_dir.is_dir() else Path("./entry.txt")
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
