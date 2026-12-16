"""Adds a yellow "SWIPE" pill with an arrow to a carousel cover (news.py card, 1080x1350).
Usage: python3 swipe.py card.png out.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

IN = "/usr/share/fonts/opentype/inter/"
YEL, BLACK = (255, 214, 0), (0, 0, 0)

def swipe(src, out):
    im = Image.open(src).convert("RGB")
    assert im.size == (1080, 1350), "expects a news.py card"
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(IN + "InterDisplay-Black.otf", 44)
    tw = d.textlength("SWIPE", font=f)
    # pill sits in the empty black band above the footer line (y 1258)
    w, h, r, y = int(tw) + 150, 96, 1024, 1130
    x = r - w
    d.rounded_rectangle([x, y, r, y + h], radius=h // 2, fill=YEL)
    d.text((x + 40, y + h // 2), "SWIPE", font=f, fill=BLACK, anchor="lm")
    ax, cy = x + 40 + tw + 24, y + h // 2  # arrow: shaft + head, drawn (fonts may lack the glyph)
    d.rectangle([ax, cy - 6, ax + 44, cy + 6], fill=BLACK)
    d.polygon([(ax + 34, cy - 22), (ax + 62, cy), (ax + 34, cy + 22)], fill=BLACK)
    im.save(out)

if __name__ == "__main__":
    swipe(sys.argv[1], sys.argv[2])
