#!/usr/bin/env python3
"""Entry for make.fun's Baccarat Rouge 540: Write the Home Recipe bounty.

Writes one short DIY recipe that recreates the Baccarat Rouge 540 scent
at home from its public notes to /output/entry.txt.

Gate: UTF-8 text of 1-1000 characters, not only whitespace.
"""

import os

RECIPE = (
    "Baccarat Rouge 540 at Home \u2014 DIY Eau de Parfum (inspired-by blend, "
    "not the Maison's formula)\n"
    "\n"
    "CONCENTRATE (~5.7 mL oils + 0.3 g ambroxan): saffron tincture 2.0 mL "
    "(0.05 g threads steeped in alcohol); jasmine absolute "
    "1.0 mL; amberwood oil 0.8 mL; ambergris accord 0.7 mL; fir balsam "
    "absolute 0.5 mL; cedarwood oil 0.5 mL; sugar-cane absolute 0.1 mL; "
    "oakmoss absolute 0.1 mL; ambroxan 0.3 g.\n"
    "\n"
    "METHOD: 1) Dissolve ambroxan in the saffron tincture. "
    "2) Add jasmine, amberwood and ambergris accord. 3) Stir in fir "
    "balsam, cedarwood, sugar-cane and oakmoss. 4) Macerate 21 days, cool "
    "and dark, shaking daily. 5) Dilute 6 mL concentrate with 24 mL "
    "perfumer's alcohol for 30 mL eau de parfum at 20%. "
    "Rest 48 hours, filter, bottle.\n"
    "\n"
    "WEAR & STORE: Two sprays on warm skin; let it dry, do not rub. "
    "Amber glass, cool and dark; use within 12 months. "
    "Patch-test 24 hours first; keep from flames, children and eyes. "
    "After the 48-hour rest, smell it: one scent means settled; "
    "separate sharp notes mean rest longer."
)

# The gate requires UTF-8 text of 1-1000 characters, not only whitespace.
assert 1 <= len(RECIPE) <= 1000, "entry must be 1-1000 characters"
assert RECIPE.strip(), "entry must not be only whitespace"
assert abs(6.0 / (6.0 + 24.0) - 0.20) < 1e-9, "dilution must be 20%"
assert abs(2.0 + 1.0 + 0.8 + 0.7 + 0.5 + 0.5 + 0.1 + 0.1 - 5.7) < 1e-9
RECIPE.encode("utf-8")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
