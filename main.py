#!/usr/bin/env python3
"""Write one rescue plan for an oversalted pot of vegetable soup.

The method is dilution without waste: swap a third of the salty soup
for hot unsalted liquid and quick vegetables, keep the removed third
as salty stock for later, then balance what is left with a little
acid, sweetness and fat. A second, smaller swap is the fallback if
the first taste is still too salty.
"""

import os
from pathlib import Path

PLAN = (
    "1. Boil a kettle. Ladle 1 litre (about a third) into a jug; "
    "chill or freeze it as salty stock for later—nothing wasted.\n"
    "2. Top up with 1 litre hot unsalted water or stock and 300g "
    "quick vegetables: grated carrot, zucchini or frozen peas. "
    "Simmer 8 minutes.\n"
    "3. Stir in 2 teaspoons lemon juice or vinegar, 1 teaspoon "
    "sugar, 1 tablespoon olive oil or butter and black pepper. Taste.\n"
    "4. If still too salty, swap another 500ml for hot water and "
    "simmer 2 minutes. Serve over unsalted rice, pasta or bread.\n"
    "Why it works: replacing a third cuts the salt by a third; "
    "acid, sweetness and fat soften the rest."
)


def check(plan: str) -> None:
    # Competition caps: at most 120 words; gate is 1 to 780 characters.
    assert len(plan.split()) <= 120, len(plan.split())
    assert 1 <= len(plan) <= 780, len(plan)
    assert plan.strip() == plan and plan.strip()
    # Four numbered steps, then one closing why-it-works line.
    lines = plan.splitlines()
    assert len(lines) == 5, lines
    for number, line in enumerate(lines[:4], start=1):
        assert line.startswith(f"{number}. "), line
    assert lines[4].startswith("Why it works: "), lines[4]
    # Real amounts and times a stressed cook can follow.
    for token in ("1 litre", "300g", "8 minutes", "2 teaspoons",
                  "1 teaspoon", "1 tablespoon", "500ml", "2 minutes"):
        assert token in plan, token
    # No brands and no links.
    assert "http" not in plan and "www." not in plan
    # The removed soup is saved, not thrown away: least waste.
    assert "nothing wasted" in plan and "salty stock" in plan


def main() -> None:
    check(PLAN)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PLAN, encoding="utf-8")
    print(PLAN)
    print(f"[{len(PLAN.split())} words, {len(PLAN)} characters]")


if __name__ == "__main__":
    main()
