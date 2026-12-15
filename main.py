"""Write the inspired-by kitchen perfume recipe to /output/entry.txt."""

import os

ENTRY = """KITCHEN PERFUMERY: INSPIRED BY LA VIE EST BELLE (50 g)
Original beginner blend from public notes only, not the proprietary formula. Fragrance oils, 0.1 g scale.
Top: blackcurrant 0.6 g, pear 0.9 g. Heart: iris 1.3 g, jasmine 1.1 g, orange blossom 0.8 g. Base: praline 1.7 g, vanilla 1.9 g, patchouli 0.5 g, tonka bean 1.2 g. Perfumer's alcohol 40.0 g. Total 50.0 g (20% fragrance).
Mix: tare a clean glass; weigh base, then heart, then top, swirling 10 seconds each. Add alcohol slowly, stir 30 seconds, funnel into an amber spray bottle, cap, shake, label date. Macerate 14 days dark, shaking daily 7 days, rest 2 days. Pear-blackcurrant opens to powdery iris-jasmine, then praline-vanilla over patchouli-tonka.
Safety: patch-test inside the elbow, wait 24 hours; do not wear if red or itchy.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
