"""Carousel inside slide, 1080x1350, black, same look as news.py: number, big heading, body text.
Usage: python3 fact.py out.png "<NUMBER e.g. 01 or STEP 1>" "Heading with *key words*" "Body text, max ~6 lines" "<source>"
Add the swipe pill on every slide except the last: python3 swipe.py out.png out.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont
from design import wrap
from news import W, H, M, IN, YEL, WHITE, NAVY, layout

def fact(out, num, heading, body, source):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    bf = ImageFont.truetype(IN + "InterDisplay-Black.otf", 30)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rounded_rectangle([M, 48, M + bw + 34, 100], radius=10, fill=YEL)
    d.text((M + 17, 74), "MY BOMBAY", font=bf, fill=NAVY, anchor="lm")

    nf = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", 150)
    d.text((M, 170), num.upper(), font=nf, fill=YEL)
    y = 400
    font, sp, lines = layout(d, heading, 96, W - 2 * M)
    assert len(lines) <= 3, "heading too long: max 3 lines"
    for line in lines:
        x = M
        for word, hi, ww in line:
            d.text((x, y), word, font=font, fill=YEL if hi else WHITE); x += ww + sp
        y += 108
    y += 50
    sf = ImageFont.truetype(IN + "Inter-Medium.otf", 44)
    for ln in wrap(d, body, sf, W - 2 * M):
        d.text((M, y), ln, font=sf, fill=(225, 225, 225)); y += 62
    assert y <= 1110, "body too long: it would hit the swipe pill"

    d.line([M, H - 92, W - M, H - 92], fill=(55, 55, 55), width=2)
    ff = ImageFont.truetype(IN + "Inter-SemiBold.otf", 28)
    assert d.textlength("@mybombay.in", font=ff) + d.textlength(source, font=ff) + 40 <= W - 2 * M, "source too long"
    d.text((M, H - 52), "@mybombay.in", font=ff, fill=(175, 175, 175), anchor="lm")
    d.text((W - M, H - 52), source, font=ff, fill=(175, 175, 175), anchor="rm")
    im.save(out)

if __name__ == "__main__":
    fact(*sys.argv[1:])
