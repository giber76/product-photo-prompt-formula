import os

ENTRY = (
    "FORMULA: Studio photo of [PRODUCT: material + colour + key detail], centred on "
    "[BACKGROUND: seamless warm-white sweep], [ANGLE: eye-level three-quarter, fills 75% "
    "of frame], [LENS: 85mm, f/8, sharp front-to-back], [LIGHTING: large softbox "
    "upper-left, white bounce right, soft shadow beneath], [STYLE: square 1:1, clean "
    "premium e-commerce, true colour, exact label/text], [PROP: none, or one scale cue]. "
    "Negative: no hands, clutter, glare, warped logo, extra objects.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug with speckled glaze, centred on a "
    "seamless warm-white sweep, eye-level three-quarter filling 75% of frame, 85mm at f/8, "
    "softbox upper-left with white bounce right, square 1:1 clean premium e-commerce "
    "style, no prop; no hands, clutter or glare."
)

assert len(ENTRY) <= 780 and len(ENTRY.split()) < 120, "entry over gate limits"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
