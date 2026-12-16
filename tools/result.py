"""Match result card, 1080x1350: stadium photo tinted in the winner's colours, huge "X WIN" line,
two score blocks, top performers, series status. No player photo needed.
Usage: python3 result.py out.png stadium.jpg "INDIA" "win by 52 runs" "IND" "397/8" "50 ov" "SL" "345/10" "48.2 ov" \
       "Rohit 179 · Ishan 64" "Series level 1-1" [winner_colour_hex]
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
from design import fit

W, H, M = 1080, 1350, 60
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
IN = "/usr/share/fonts/opentype/inter/"
YEL, WHITE = (255, 214, 0), (255, 255, 255)
COLOURS = {"INDIA": "1e5bd8", "SRI LANKA": "0f2a6b", "AUSTRALIA": "f2b705", "ENGLAND": "1c2d6b",
           "PAKISTAN": "0b6b3a", "SOUTH AFRICA": "0b6b3a", "NEW ZEALAND": "111111"}
f = lambda p, s: ImageFont.truetype(p, s)
hexrgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def fitted(d, text, path, size, width):
    while d.textlength(text, font=f(path, size)) > width and size > 40: size -= 4
    return f(path, size)

def result(out, photo, winner, margin, t1, s1, o1, t2, s2, o2, stars, series, colour=""):
    col = hexrgb(colour or COLOURS.get(winner.upper(), "1e5bd8"))
    im = ImageEnhance.Color(fit(photo, W, H)).enhance(0.6).convert("RGBA")
    tint = Image.new("RGBA", (W, H), col + (150,))
    shade = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(60 + v * 0.7))
    im = Image.alpha_composite(im, tint)
    im.paste((0, 0, 0, 255), (0, 0), shade)  # darker toward the bottom for the score blocks
    d = ImageDraw.Draw(im)

    # brand + result label
    bf = f(IN + "InterDisplay-Black.otf", 30)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rounded_rectangle([M, 52, M + bw + 34, 104], radius=10, fill=YEL)
    d.text((M + 17, 78), "MY BOMBAY", font=bf, fill=(18, 18, 18), anchor="lm")
    lf = f(IN + "InterDisplay-Black.otf", 28)
    lw = d.textlength("FULL TIME", font=lf)
    d.rounded_rectangle([W - M - lw - 34, 52, W - M, 104], radius=10, fill=(226, 35, 42))
    d.text((W - M - 17, 78), "FULL TIME", font=lf, fill=WHITE, anchor="rm")

    # hero: WINNER / WIN, with a soft glow
    big = fitted(d, winner.upper(), ANTON, 230, W - 2 * M)
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    gd.text((W / 2, 300), winner.upper(), font=big, fill=200, anchor="mm")
    gd.text((W / 2, 500), "WIN!", font=f(ANTON, 220), fill=200, anchor="mm")
    im.paste((0, 0, 0, 255), (0, 0), glow.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 300), winner.upper(), font=big, fill=WHITE, anchor="mm")
    d.text((W / 2, 500), "WIN!", font=f(ANTON, 220), fill=YEL, anchor="mm")
    mf = fitted(d, margin.upper(), POP, 46, W - 2 * M)
    d.text((W / 2, 650), margin.upper(), font=mf, fill=WHITE, anchor="mm")

    # score blocks
    bw_ = (W - 2 * M - 30) // 2
    for i, (t, s, o) in enumerate(((t1, s1, o1), (t2, s2, o2))):
        x = M + i * (bw_ + 30)
        win = t.upper() in winner.upper() or winner.upper().startswith(t.upper())
        box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(box).rounded_rectangle([x, 740, x + bw_, 990], 26, fill=(0, 0, 0, 165),
                                              outline=YEL + (255,) if win else (255, 255, 255, 90), width=4 if win else 2)
        im = Image.alpha_composite(im, box)
        d = ImageDraw.Draw(im)
        d.text((x + bw_ / 2, 790), t.upper(), font=f(POP, 40), fill=YEL if win else (210, 210, 210), anchor="mm")
        d.text((x + bw_ / 2, 878), s, font=fitted(d, s, ANTON, 110, bw_ - 40), fill=WHITE, anchor="mm")
        d.text((x + bw_ / 2, 955), o, font=f(IN + "Inter-SemiBold.otf", 30), fill=(200, 200, 200), anchor="mm")

    # stars + series
    sf = fitted(d, stars, POP, 40, W - 2 * M)
    d.text((W / 2, 1060), stars, font=sf, fill=WHITE, anchor="mm")
    srf = f(IN + "InterDisplay-Bold.otf", 34)
    sw = d.textlength(series.upper(), font=srf)
    d.rounded_rectangle([(W - sw) / 2 - 26, 1120, (W + sw) / 2 + 26, 1180], radius=30, fill=YEL)
    d.text((W / 2, 1150), series.upper(), font=srf, fill=(18, 18, 18), anchor="mm")
    d.line([M, 1240, W - M, 1240], fill=(255, 255, 255, 60), width=2)
    ff = f(IN + "Inter-SemiBold.otf", 26)
    d.text((M, 1285), "@mybombay.in", font=ff, fill=(190, 190, 190), anchor="lm")
    d.text((W - M, 1285), "📷 Rep. image (Pexels)".replace("📷 ", ""), font=ff, fill=(190, 190, 190), anchor="rm")
    im.convert("RGB").save(out)

if __name__ == "__main__":
    result(*sys.argv[1:])
