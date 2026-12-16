"""News card, 1080x1350: photo on top, category tag, big condensed headline (*words* in yellow),
one-line summary, source footer.
Usage: python3 news.py out.png photo.jpg "TAG" "Headline with *key words*" "Short summary" "Source: PTI" [person.jpg]
person.jpg: a person tied to the story, shown in a ringed circle on the right (never the accused or a victim).
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
from design import fit, tokens, circle

W, H, M = 1080, 1350, 56
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IN = "/usr/share/fonts/opentype/inter/"
YEL, RED, WHITE, NAVY = (255, 214, 0), (226, 35, 42), (255, 255, 255), (0, 0, 0)
PHOTO_H = 800

def layout(d, text, size, width):
    font = ImageFont.truetype(ANTON, size)
    sp = d.textlength(" ", font=font)
    lines, line, lw = [], [], 0
    for word, hi in tokens(text.upper()):
        ww = d.textlength(word, font=font)
        if line and lw + sp + ww > width:
            lines.append(line); line, lw = [], 0
        line.append((word, hi, ww)); lw += (sp if lw else 0) + ww
    lines.append(line)
    return font, sp, lines

def news(out, photo, tag, headline, summary, source, person=""):
    im = Image.new("RGB", (W, H), NAVY)
    ph = ImageEnhance.Contrast(fit(photo, W, PHOTO_H)).enhance(1.08)
    im.paste(ph, (0, 0))
    # photo melts into the navy panel
    fade = Image.linear_gradient("L").resize((W, 300))
    im.paste(Image.new("RGB", (W, 300), NAVY), (0, PHOTO_H - 300), fade)
    top = Image.linear_gradient("L").rotate(180).resize((W, 180)).point(lambda v: int(v * 0.6))
    im.paste(Image.new("RGB", (W, 180), (0, 0, 0)), (0, 0), top)
    if person:  # circle sits above the headline block so it never covers text
        circle(im, person, W - M - 150, 545, 150, ring=10)
    d = ImageDraw.Draw(im)

    # brand
    bf = ImageFont.truetype(IN + "InterDisplay-Black.otf", 30)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rounded_rectangle([M, 48, M + bw + 34, 100], radius=10, fill=YEL)
    d.text((M + 17, 74), "MY BOMBAY", font=bf, fill=NAVY, anchor="lm")

    # headline: biggest size that fits in 3 lines
    size = 112
    while True:
        font, sp, lines = layout(d, headline, size, W - 2 * M)
        if len(lines) <= 3 or size <= 72: break
        size -= 4
    assert len(lines) <= 3, "headline too long: cut it to fit 3 lines"
    lh = int(size * 1.12)
    sf = ImageFont.truetype(IN + "Inter-Medium.otf", 36)
    # bottom-anchored block so long and short headlines both sit just under the photo
    y = PHOTO_H - 80

    # category tag
    tf = ImageFont.truetype(IN + "InterDisplay-Black.otf", 30)
    tw = d.textlength(tag.upper(), font=tf)
    d.rounded_rectangle([M, y - 70, M + tw + 40, y - 18], radius=8, fill=RED)
    d.text((M + 20, y - 44), tag.upper(), font=tf, fill=WHITE, anchor="lm")

    for line in lines:
        x = M
        for word, hi, ww in line:
            d.text((x, y), word, font=font, fill=YEL if hi else WHITE)
            x += ww + sp
        y += lh

    # summary: one or two lines
    words, cur, out_lines = summary.split(), "", []
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=sf) > W - 2 * M: out_lines.append(cur); cur = w_
        else: cur = t
    out_lines.append(cur)
    assert len(out_lines) <= 2, "summary too long: keep it to 2 lines"
    y += 36
    for ln in out_lines:
        d.text((M, y), ln, font=sf, fill=(215, 215, 215)); y += 50
    assert y <= H - 110, "text runs into the footer: shorten headline or summary"

    # footer
    d.line([M, H - 92, W - M, H - 92], fill=(55, 55, 55), width=2)
    ff = ImageFont.truetype(IN + "Inter-SemiBold.otf", 28)
    left = "@mybombay.in"
    assert d.textlength(left, font=ff) + d.textlength(source, font=ff) + 40 <= W - 2 * M, "source too long for footer"
    d.text((M, H - 52), left, font=ff, fill=(175, 175, 175), anchor="lm")
    d.text((W - M, H - 52), source, font=ff, fill=(175, 175, 175), anchor="rm")
    im.save(out)

if __name__ == "__main__":
    news(*sys.argv[1:])
