"""Product Photo Prompt Formula entry. Deterministic, standard library only.
Writes the entry text (at most 780 characters) to /output/entry.txt.
"""
import os
TEXT = 'FORMULA: Studio photo of [product: material/color/size] centered on [seamless background color], [hero angle: 45°/front/top], [85mm, f/8], softbox left + fill right, gentle shadow, sharp label, true colors, props: [1-2 scale cues], no hands/text/watermark, square crop, e-commerce hero.\nEXAMPLE: Studio photo of matte-black 350ml steel bottle centered on warm-grey seamless background, 45° hero angle, 85mm f/8, softbox left + fill right, gentle shadow, sharp logo, true colors, one coffee-bean cluster for scale, no hands/text/watermark, square crop.'
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
if __name__ == "__main__":
    main()
