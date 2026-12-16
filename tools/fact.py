"""Carousel inside slide, 1080x1350, same look as news.py: photo on top, number, big heading, body text.
Usage: python3 fact.py out.png <photo.jpg | -> "<NUMBER e.g. 01 or STEP 1>" "Heading with *key words*" "Body, max ~4 lines" "<source>"
Photo "-" = text only (use when no photo of the SAME place/subject exists).
Add the swipe pill on every slide except the last: python3 swipe.py out.png out.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont
from design import wrap, show
from news import W, H, M, IN, YEL, WHITE, NAVY, layout

PH = 680

def fact(out, photo, num, heading, body, source):
    im = Image.new("RGB", (W, H), NAVY)
    top = 170
    if photo != "-":
        im.paste(show(photo, W, PH), (0, 0))
        fade = Image.linear_gradient("L").resize((W, 140))  # photo melts into black, like news.py
        im.paste(Image.new("RGB", (W, 140), NAVY), (0, PH - 140), fade)
        top = PH - 170
    d = ImageDraw.Draw(im)
    bf = ImageFont.truetype(IN + "InterDisplay-Black.otf", 30)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rounded_rectangle([M, 48, M + bw + 34, 100], radius=10, fill=YEL)
    d.text((M + 17, 74), "MY BOMBAY", font=bf, fill=NAVY, anchor="lm")

    nf = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", 150)
    d.text((M, top), num.upper(), font=nf, fill=YEL, stroke_width=4, stroke_fill=NAVY)
    y = top + 210
    font, sp, lines = layout(d, heading, 84, W - 2 * M)
    assert len(lines) <= 3, "heading too long: max 3 lines"
    for line in lines:
        x = M
        for word, hi, ww in line:
            d.text((x, y), word, font=font, fill=YEL if hi else WHITE); x += ww + sp
        y += 96
    y += 40
    sf = ImageFont.truetype(IN + "Inter-Medium.otf", 40)
    for ln in wrap(d, body, sf, W - 2 * M):
        d.text((M, y), ln, font=sf, fill=(225, 225, 225)); y += 56
    assert y <= 1125, "body too long: it would hit the swipe pill"

    d.line([M, H - 92, W - M, H - 92], fill=(55, 55, 55), width=2)
    ff = ImageFont.truetype(IN + "Inter-SemiBold.otf", 28)
    assert d.textlength("@mybombay.in", font=ff) + d.textlength(source, font=ff) + 40 <= W - 2 * M, "source too long"
    d.text((M, H - 52), "@mybombay.in", font=ff, fill=(175, 175, 175), anchor="lm")
    d.text((W - M, H - 52), source, font=ff, fill=(175, 175, 175), anchor="rm")
    im.save(out)

if __name__ == "__main__":
    fact(*sys.argv[1:])
