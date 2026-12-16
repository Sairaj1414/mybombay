"""Daily Mumbai weather card, 1080x1350: giant temperature hero, condition tag, stat blocks.
Usage: python3 weather.py out.png photo.jpg HIGH LOW "Condition" RAIN% "WIND km/h" "THU · 17 DEC" "tip line"
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
from design import fit

W, H, M = 1080, 1350, 48
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
YEL, INK, WHITE = (255, 214, 0), (18, 18, 18), (255, 255, 255)
f = lambda path, s: ImageFont.truetype(path, s)

def gradient(h, a0, a1):
    g = Image.linear_gradient("L").resize((W, h))
    return g.point(lambda v: int(a0 + (a1 - a0) * v / 255))

def weather(out, photo, high, low, cond, rain, wind, date, tip=""):
    im = ImageEnhance.Contrast(fit(photo, W, H)).enhance(1.1).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shade.paste((0, 0, 0, 255), (0, 0, W, 420), gradient(420, 170, 0))        # top, for brand + title
    shade.paste((0, 0, 0, 255), (0, 560, W, H), gradient(H - 560, 0, 235))    # bottom, for stats
    im = Image.alpha_composite(Image.alpha_composite(im, Image.new("RGBA", (W, H), (0, 0, 0, 60))), shade)
    d = ImageDraw.Draw(im)

    # brand pill + date
    bf = f(ANTON, 40)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rectangle([M, M, M + bw + 36, M + 62], fill=YEL)
    d.text((M + 18, M + 31), "MY BOMBAY", font=bf, fill=INK, anchor="lm")
    df = f(POP, 30)
    d.text((W - M, M + 31), date.upper(), font=df, fill=WHITE, anchor="rm")

    # title
    d.text((W / 2, 250), "MUMBAI WEATHER", font=f(ANTON, 84), fill=WHITE, anchor="mm")

    # giant temperature with soft shadow and teal/orange offset outline
    tf, temp, cy = f(ANTON, 430), f"{high}°", 560
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).text((W / 2, cy + 10), temp, font=tf, fill=200, anchor="mm")
    im.paste((0, 0, 0, 255), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    d.text((W / 2 - 9, cy - 9), temp, font=tf, fill=(40, 220, 220), anchor="mm")
    d.text((W / 2 + 9, cy + 9), temp, font=tf, fill=(255, 110, 40), anchor="mm")
    d.text((W / 2, cy), temp, font=tf, fill=WHITE, anchor="mm")

    # condition tag
    cf = f(ANTON, 92)
    c = cond.upper()
    cw = d.textlength(c, font=cf)
    d.rectangle([(W - cw) / 2 - 28, 820, (W + cw) / 2 + 28, 940], fill=YEL)
    d.text((W / 2, 880), c, font=cf, fill=INK, anchor="mm")

    # stat blocks
    stats = [("LOW", f"{low}°C"), ("RAIN", f"{rain}%"), ("WIND", wind)]
    gap, bw_ = 24, (W - 2 * M - 2 * 24) // 3
    lf, vf = f(POP, 30), f(ANTON, 76)
    boxes = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # separate layer so the fill really blends
    for i in range(3):
        x = M + i * (bw_ + gap)
        ImageDraw.Draw(boxes).rounded_rectangle([x, 990, x + bw_, 1175], 22, fill=(0, 0, 0, 150), outline=(255, 255, 255, 110), width=3)
    im = Image.alpha_composite(im, boxes)
    d = ImageDraw.Draw(im)
    for i, (label, val) in enumerate(stats):
        x = M + i * (bw_ + gap)
        d.text((x + bw_ / 2, 1035), label, font=lf, fill=(200, 200, 200), anchor="mm")
        vfs = vf
        while d.textlength(val, font=vfs) > bw_ - 30: vfs = f(ANTON, vfs.size - 4)
        d.text((x + bw_ / 2, 1115), val, font=vfs, fill=WHITE, anchor="mm")

    if tip:
        tf2 = f(POP, 34)
        assert d.textlength(tip, font=tf2) <= W - 2 * M, "tip line too long for one line"
        d.text((W / 2, 1245), tip, font=tf2, fill=YEL, anchor="mm")
    im.convert("RGB").save(out)

if __name__ == "__main__":
    weather(*sys.argv[1:])
