#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry for make.fun.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os
from pathlib import Path

ENTRY = (
    "Finish with a spoon of black garlic oil, its bitter-smoky perfume "
    "blooming over the steam as the broth turns dark gold and every "
    "noodle drinks it in."
)

EXPECTED_LENGTH = 149


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH or not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"entry length {len(ENTRY)} is not {EXPECTED_LENGTH}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
