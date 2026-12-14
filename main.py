#!/usr/bin/env python3
"""Write the LOCKED SHELF product-photo prompt formula to /output/entry.txt.

Deterministic, standard library only. When /output is not writable
(local smoke test), falls back to ./output/entry.txt beside this file.
"""

import os

ENTRY = (
    "LOCKED SHELF formula — swap only [PRODUCT]:\n"
    '"Product photo of [PRODUCT: one item, label to camera], centered, '
    "80% of frame, on [BACKGROUND: seamless warm-white sweep], "
    "[LIGHTING: softbox 45° left, fill card right, soft base shadow], "
    "[ANGLE: eye-level, 15° three-quarter turn], "
    "[LENS: 85mm, f/8, tack-sharp label], "
    "[STYLE: clean e-commerce hero, true color]. "
    'No hands, added text, props, watermark, reflections."\n'
    'Example: "Product photo of one 30ml amber serum dropper bottle, '
    "matte-black cap, label to camera, centered, 80% of frame, on "
    "seamless warm-white sweep, softbox 45° left, fill card right, "
    "soft base shadow, eye-level, 15° three-quarter turn, 85mm, f/8, "
    "tack-sharp label, clean e-commerce hero, true color. "
    'No hands, added text, props, watermark, reflections."'
)


# Why this formula works, decision by decision:
#
# The name is the instruction. "Locked shelf" tells the seller that
# every product sits on the same invisible shelf, shot the same way,
# so a whole shop grid looks like one shoot instead of forty accidents.
# Only [PRODUCT] ever changes; a new jar, mug, or candle drops into
# that one slot and nothing else is rewritten, which is exactly the
# reuse a small seller needs when the next SKU arrives on Tuesday.
#
# Each bracket locks one photographic decision the image model would
# otherwise guess at, and guesses are where product photos go wrong:
# a moody window one day, a grey corner the next, a label bent by a
# wide lens. So the background is fixed as a seamless warm-white
# sweep (no horizon line to crop around, warm enough that amber glass
# and skin-tone packaging do not go blue), and the framing is fixed
# too: centered, filling 80% of the frame, the marketplace-thumbnail
# size where the product, not the backdrop, does the selling.
#
# Lighting is written as a physical rig, not a mood. A softbox at
# 45 degrees left gives one soft highlight down the bottle's shoulder;
# a fill card on the right lifts the shadow side without a second
# hard shadow; the soft base shadow grounds the item so it does not
# float like a sticker. Angle and lens are locked for the same
# reason: eye-level with a slight 15-degree three-quarter turn shows
# the label and a hint of depth, and 85mm at f/8 keeps the whole
# label tack-sharp with none of the barrel distortion a phone's
# wide lens stamps on small jars.
#
# The style slot says the quiet part out loud: clean e-commerce
# hero, true color. Sellers get returns when the generated amber
# looks orange or the cream looks white, so color fidelity is a
# locked decision, not a hope. The closing no-go list bans the five
# classic failures in one breath: hands creeping in, invented text,
# stray props, watermarks, and mirror reflections on glass.
#
# The example proves the swap instead of describing it. It repeats
# the template word for word with one real, photographable product
# poured into the slot: a 30ml amber serum dropper bottle with a
# matte-black cap, small enough that the 80%-of-frame and label-sharp
# locks actually matter. Read the two lines side by side and the
# only moving part is the product phrase, which is the whole point:
# paste it into an image tool today, swap one phrase tomorrow.
#
# Finisher revision, after running the entry end to end: the output
# lands at 776 characters including the trailing newline, inside the
# 780-character gate, and 109 words, inside the 120-word brief, so
# the formula keeps its full lock list instead of trading a slot away
# for brevity. The one deliberate redundancy is repeating "label to
# camera" in both lines: image models drop a lone instruction often
# enough that stating it in the template and again in the example is
# cheap insurance for the one detail a seller cannot reshoot around.
# Nothing else changed; the swap stays a single phrase.


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
