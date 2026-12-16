"""Daily Mumbai weather card, 1080x1350, calm 'weather app' look:
greeting, thin giant temperature beside a weather icon, frosted-glass stat panel, 5-day strip.
Usage: python3 weather.py out.png data.json [photo.jpg]
Without a photo, one is picked from photos/weather/<clear|cloudy|haze|rain>/, rotating by date so it changes daily.
data.json: {"date": "Thu, 17 Dec", "cond": "Mostly Cloudy", "high": 30, "low": 20, "rain": 10,
            "wind": 37, "tip": "Pleasant morning, warm afternoon",
            "week": [{"day": "FRI", "cond": "cloudy", "high": 31}, ... 5 items]}
"""
import datetime, glob, json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
from design import fit

W, H, M = 1080, 1350, 60
IN = "/usr/share/fonts/opentype/inter/"
f = lambda name, s: ImageFont.truetype(IN + name, s)
WHITE, SOFT, YEL = (255, 255, 255), (225, 232, 245), (255, 214, 0)

def kind(cond):
    c = cond.lower()
    if any(k in c for k in ("rain", "drizzle", "thunder", "storm", "shower")): return "rain"
    if "partly" in c or "partial" in c: return "partly"
    if any(k in c for k in ("haze", "fog", "mist", "smoke", "smog")): return "haze"
    if "cloud" in c or "overcast" in c: return "cloud"
    return "sun"

def icon(k, size):
    """Weather icon drawn at 4x then downsampled for smooth edges."""
    S = size * 4
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    def sun(cx, cy, r, rays=True):
        glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse([cx - r * 1.6, cy - r * 1.6, cx + r * 1.6, cy + r * 1.6], fill=(255, 190, 40, 120))
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(r * 0.5)))
        if rays:
            import math
            for i in range(8):
                a = i * math.pi / 4
                d.line([cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35,
                        cx + math.cos(a) * r * 1.8, cy + math.sin(a) * r * 1.8], fill=(255, 200, 50), width=int(r * 0.22))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 60))
    def cloud(cx, cy, w, col=(255, 255, 255, 255)):
        h = w * 0.36
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h / 2, fill=col)
        for ox, oy, r in ((-0.18, -0.28, 0.2), (0.1, -0.42, 0.27)):
            d.ellipse([cx + ox * w - r * w, cy + oy * w - r * w + h * 0.5, cx + ox * w + r * w, cy + oy * w + r * w + h * 0.5], fill=col)
    if k == "sun":
        sun(S / 2, S / 2, S * 0.2)
    elif k == "partly":
        sun(S * 0.62, S * 0.38, S * 0.16); cloud(S * 0.44, S * 0.62, S * 0.68)
    elif k == "cloud":
        cloud(S * 0.62, S * 0.42, S * 0.5, (205, 215, 232, 255)); cloud(S * 0.45, S * 0.6, S * 0.72)
    elif k == "rain":
        cloud(S / 2, S * 0.42, S * 0.74, (225, 232, 245, 255))
        for i in range(4):
            x = S * (0.3 + i * 0.13)
            d.line([x, S * 0.68, x - S * 0.05, S * 0.86], fill=(90, 170, 255), width=int(S * 0.035))
    elif k == "haze":
        sun(S / 2, S * 0.38, S * 0.16, rays=False)
        for i, (x0, x1) in enumerate(((0.2, 0.8), (0.28, 0.72), (0.2, 0.8))):
            y = S * (0.58 + i * 0.11)
            d.rounded_rectangle([S * x0, y, S * x1, y + S * 0.05], radius=S * 0.025, fill=(235, 240, 250))
    return im.resize((size, size), Image.LANCZOS)

FOLDER = {"sun": "clear", "partly": "clear", "cloud": "cloudy", "haze": "haze", "rain": "rain"}

def pick_photo(cond, day=None):
    """A different photo each day: cycle through the pool for today's weather by date."""
    here = os.path.dirname(os.path.abspath(__file__))
    pool = sorted(glob.glob(os.path.join(here, "photos", "weather", FOLDER[kind(cond)], "*.jpg")))
    assert pool, f"no photos for {cond}"
    return pool[(day or datetime.date.today()).toordinal() % len(pool)]

def glass(im, box, r=36):
    """Frosted panel: blurred, lightened background with a soft white edge."""
    x0, y0, x1, y1 = box
    region = im.crop(box).filter(ImageFilter.GaussianBlur(28))
    region = Image.alpha_composite(region, Image.new("RGBA", region.size, (255, 255, 255, 38)))
    mask = Image.new("L", region.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], radius=r, fill=255)
    im.paste(region, (x0, y0), mask)
    ImageDraw.Draw(im).rounded_rectangle(box, radius=r, outline=(255, 255, 255, 110), width=2)

def shadow_text(im, xy, text, font, anchor="la", blur=14, alpha=170):
    """Soft dark glow under text so it reads on any photo."""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).text(xy, text, font=font, fill=alpha, anchor=anchor)
    im.paste((0, 0, 0, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy, text, font=font, fill=WHITE, anchor=anchor)

def weather(out, data_path, photo=None):
    w = json.load(open(data_path))
    photo = photo or pick_photo(w["cond"])
    print("photo:", photo)
    im = ImageEnhance.Color(fit(photo, W, H)).enhance(1.1).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = Image.linear_gradient("L").rotate(180).resize((W, 700)).point(lambda v: int(v * 0.88))
    bot = Image.linear_gradient("L").resize((W, 700)).point(lambda v: int(v * 0.85))
    shade.paste((10, 25, 55, 255), (0, 0, W, 700), top)      # deep-sky tint behind the greeting and temperature
    shade.paste((5, 12, 30, 255), (0, H - 700, W, H), bot)   # night-blue behind the panels
    im = Image.alpha_composite(im, shade)
    d = ImageDraw.Draw(im)

    # header
    bf = f("InterDisplay-Black.otf", 28)
    bw = d.textlength("MY BOMBAY", font=bf)
    d.rounded_rectangle([M, 52, M + bw + 32, 100], radius=10, fill=YEL)
    d.text((M + 16, 76), "MY BOMBAY", font=bf, fill=(18, 18, 18), anchor="lm")
    d.text((W - M, 76), w["date"], font=f("InterDisplay-Medium.otf", 32), fill=SOFT, anchor="rm")
    shadow_text(im, (M, 160), "Good Morning, Mumbai", f("InterDisplay-Bold.otf", 66), alpha=200)
    shadow_text(im, (M, 250), "Here's your weather for today", f("Inter-Medium.otf", 34), blur=8, alpha=220)

    # hero: thin temperature + icon
    shadow_text(im, (M - 8, 300), f"{w['high']}°", f("InterDisplay-ExtraLight.otf", 300))
    ic = icon(kind(w["cond"]), 330)
    im.alpha_composite(ic, (W - M - 330 + 10, 300))
    d = ImageDraw.Draw(im)
    shadow_text(im, (M, 660), w["cond"], f("InterDisplay-SemiBold.otf", 56), alpha=230)

    # stat panel
    glass(im, (M, 760, W - M, 940))
    d = ImageDraw.Draw(im)
    stats = [("High", f"{w['high']}°"), ("Low", f"{w['low']}°"), ("Rain", f"{w['rain']}%"), ("Wind", f"{w['wind']} km/h")]
    cw = (W - 2 * M) / 4
    for i, (lab, val) in enumerate(stats):
        cx = M + cw * (i + 0.5)
        d.text((cx, 805), lab, font=f("Inter-Medium.otf", 30), fill=SOFT, anchor="mm")
        d.text((cx, 878), val, font=f("InterDisplay-SemiBold.otf", 48 if len(val) < 6 else 40), fill=WHITE, anchor="mm")
        if i: d.line([M + cw * i, 790, M + cw * i, 910], fill=(255, 255, 255, 70), width=2)

    # 5-day strip
    glass(im, (M, 970, W - M, 1200))
    d = ImageDraw.Draw(im)
    week = w["week"][:5]
    cw = (W - 2 * M) / len(week)
    for i, day in enumerate(week):
        cx = M + cw * (i + 0.5)
        d.text((cx, 1010), day["day"], font=f("Inter-SemiBold.otf", 28), fill=SOFT, anchor="mm")
        im.alpha_composite(icon(kind(day["cond"]), 90), (int(cx - 45), 1035))
        d = ImageDraw.Draw(im)
        d.text((cx, 1160), f"{day['high']}°", font=f("InterDisplay-SemiBold.otf", 40), fill=WHITE, anchor="mm")

    tip = "".join(ch for ch in w.get("tip", "") if ord(ch) < 0x2000).strip()  # fonts have no emoji glyphs
    if tip:
        tf = f("Inter-Medium.otf", 34)
        assert d.textlength(tip, font=tf) <= W - 2 * M, "tip too long for one line"
        shadow_text(im, (W / 2, 1265), tip, tf, anchor="mm")
    im.convert("RGB").save(out)

if __name__ == "__main__":
    assert kind("Mostly Cloudy") == "cloud" and kind("Partly cloudy") == "partly" and kind("Light rain") == "rain"
    d0 = datetime.date(2026, 12, 17)
    assert pick_photo("Sunny", d0) != pick_photo("Sunny", d0 + datetime.timedelta(1)), "photo must change day to day"
    weather(*sys.argv[1:])
