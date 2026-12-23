#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Santal 33 formula.
Writes the recipe (<=1000 characters) to entry.txt in the output directory."""

import os

ENTRY = "Sandalwood at the Kitchen Table — an original blend inspired by Santal 33's public notes, not its proprietary formula. One 50 g bottle at 20%: weigh on a 0.01 g scale into a glass beaker, base first. Base (the woody hum): sandalwood accord 3.2 g, ambroxan 10% in DPG 1.6 g, cedarwood (Atlas) 0.9 g, leather accord 0.5 g, papyrus accord 0.4 g. Heart (powdery green): iris accord 1.1 g, violet leaf 0.3 g. Top (the sparkle): cardamom oil 0.7 g, bergamot FCF 0.8 g, pink pepper 0.3 g, clary sage 0.2 g. Scent total 10.0 g; stir, then add 40.0 g perfumer's alcohol (190-proof ethanol) and stir until clear. Funnel into an amber spray bottle, label with the date, and macerate 3 weeks in a dark cupboard, shaking gently every day; rest 3 more days before wearing — the cardamom settles and the sandalwood turns creamy. Safety: patch-test one spray inside the elbow and wait 24-48 h; skip it if it itches or reddens. Never apply undiluted oils to skin; keep away from flame, eyes, children and broken skin."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
