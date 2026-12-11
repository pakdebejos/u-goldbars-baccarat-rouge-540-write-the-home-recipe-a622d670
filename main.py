"""Baccarat Rouge 540: Write the Home Recipe - Variant B (weighed amber recipe): one-line entry for make.fun.

The program writes exactly one line - a weighed home perfumery recipe for a warm amber scent with maceration and safety notes - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 686 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = "Warm Amber 540, a home perfumer's recipe for 30 ml: Weigh 1.2 g ambroxan, 0.6 g Iso E Super, 0.9 g Hedione, 0.25 g ethyl maltol, 0.15 g saffron accord, 0.2 g jasmine absolute (diluted 10% in alcohol), 0.1 g fir resinoid and 0.2 g cedarwood Virginia oil into a glass bottle. Add perfumer's alcohol to 30 ml total, cap tightly, and shake until the crystals dissolve. Macerate 3 weeks in the dark, shaking every few days, then chill overnight and coffee-filter if cloudy. The result opens bright and slightly medicinal from saffron, turns airy-floral, and dries to the sweet amber-wood cloud people recognise. Patch-test, label, keep away from flame; inspired-by, not the original formula."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
