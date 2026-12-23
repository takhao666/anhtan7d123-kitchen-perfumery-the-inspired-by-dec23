#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Santal 33 formula.
Writes the recipe (<=1000 characters) to entry.txt in the output directory."""

import os

ENTRY = "Sandalwood at the Kitchen Table — an original blend inspired by Santal 33's public notes, not its proprietary formula. One 50 g bottle at 20%: weigh base-first on a 0.01 g scale into glass; note every weight. Base (woody hum): sandalwood accord 3.5 g, ambroxan 10% in DPG 1.8 g, Atlas cedarwood 0.8 g, leather accord 0.4 g, papyrus accord 0.3 g. Heart (powdery green): iris accord 1.0 g, violet leaf 0.25 g. Top (sparkle): bergamot FCF 0.9 g, cardamom oil 0.6 g, pink pepper 0.25 g, clary sage 0.2 g. Scent total 10.0 g; stir, add 40.0 g perfumer's alcohol (190-proof ethanol), stir until clear. Blotter-test: if cardamom shouts, next batch cut it 0.1 g, add sandalwood. Bottle amber, label date/formula, macerate 3 weeks dark, shaking daily; rest 3 days. Two sprays max; check each material's IFRA skin limit first. Patch-test inside the elbow, wait 24-48 h, skip if it itches or reddens. Never apply undiluted oils to skin; keep from flame, eyes, children, broken skin."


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
