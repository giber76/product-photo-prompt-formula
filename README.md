# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/giber76/product-photo-prompt-formula/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/giber76/product-photo-prompt-formula/reward.svg)

A reusable fill-in AI image prompt formula for studio-quality e-commerce
product photos. Every photographic decision is a labelled slot with a locked
default — product, background, angle, lens, lighting, style, prop — plus a
negative prompt, so a seller swaps only the bracketed product details.
Includes one filled example (a matte sage ceramic mug).

## How to use it

1. Copy the FORMULA line into any image tool.
2. Swap only the bracketed slots: name your product's material, colour and
   key detail, and keep or change each locked photographic default
   (background, angle, lens, lighting, style, prop).
3. Keep the negative line — it blocks hands, clutter, glare and warped logos.

The EXAMPLE line shows the same slots resolved for one specific product
(a matte sage ceramic mug), so you can see exactly what a filled-in
formula looks like before adapting it to your own listing.

## Run it

Run `python3 main.py`; it writes the formula to `/output/entry.txt`
(110 words, 760 characters — under the 120-word and 780-character gates).
No dependencies; Python 3 standard library only.
