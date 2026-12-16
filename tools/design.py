"""My Bombay viral-style news visuals: a 4:5 feed card and a 9:16 Reel.
Headline words wrapped in *stars* get the yellow highlight.
Usage:
  python3 design.py card out.png "TAG" "Headline with *key words*" "Subline" "Source"
  python3 design.py reel out.mp4 "TAG" "Headline with *key words*" "Line 1|Line 2|Line 3" "Source"
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

INK, WHITE, YEL, RED, MUTE = (10, 12, 20), (255, 255, 255), (255, 214, 0), (226, 30, 45), (150, 156, 170)
F = "/usr/share/fonts/opentype/inter/"
font = lambda n, s: ImageFont.truetype(F + n, s)

def skyline(w, h):
    """Generic Mumbai skyline with the Sea Link, drawn 2x then downscaled for smooth edges."""
    s = 2
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (44, 54, 92, 255)
    base = h * s
    # towers
    x = 0
    heights = [0.35, 0.55, 0.42, 0.8, 0.5, 0.65, 0.38, 0.9, 0.6, 0.45, 0.7, 0.4, 0.58, 0.33]
    for i, hh in enumerate(heights):
        bw = int(w * s * (0.05 + 0.02 * (i % 3)))
        d.rectangle([x, base - int(base * hh * 0.6), x + bw, base], fill=c)
        x += bw + int(w * s * 0.012)
        if x > w * s * 0.55:
            break
    # sea link: deck, two pylons, fanned cables
    deck_y = base - int(base * 0.12)
    d.rectangle([int(w * s * 0.5), deck_y, w * s, deck_y + 6 * s], fill=c)
    for px in (0.68, 0.88):
        X = int(w * s * px)
        top = base - int(base * 0.62)
        d.polygon([(X - 10 * s, deck_y), (X, top), (X + 10 * s, deck_y)], fill=c)
        for k in range(1, 8):
            off = int(w * s * 0.012 * k)
            for sx in (-1, 1):
                d.line([(X, top + 20 * s + k * 6 * s), (X + sx * off * 1.4, deck_y)], fill=c, width=2 * s)
    return im.resize((w, h), Image.LANCZOS)

def tokens(text):
    """Words with a highlight flag; *a multi word phrase* highlights every word inside."""
    out, on = [], False
    for w in text.split():
        start = w.startswith("*")
        out.append((w.strip("*"), on or start))
        on = (on or start) and not w.endswith("*")
    return out

assert [h for _, h in tokens("a *b c d* e *f*")] == [False, True, True, True, False, True]

def layout_headline(d, text, width, max_h, start=104):
    size = start
    while True:
        f = font("InterDisplay-Black.otf", size)
        lines, line, lw = [], [], 0
        space = d.textlength(" ", font=f)
        for word, hi in tokens(text):
            ww = d.textlength(word.upper(), font=f) + (24 if hi else 0)
            if line and lw + space + ww > width:
                lines.append(line); line, lw = [], 0
            line.append((word.upper(), hi, ww)); lw += (space if lw else 0) + ww
        lines.append(line)
        lh = int(size * 1.18)
        if len(lines) * lh <= max_h or size <= 56:
            return f, lines, lh
        size -= 4

def draw_headline(d, f, lines, lh, x, y, reveal=1.0):
    """reveal 0..1 controls how many words are shown (for animation)."""
    total = sum(len(l) for l in lines)
    shown = int(round(total * reveal))
    n = 0
    space = d.textlength(" ", font=f)
    for line in lines:
        cx = x
        for word, hi, ww in line:
            if n >= shown:
                return
            if hi:
                d.rectangle([cx, y + lh * 0.08, cx + ww, y + lh * 0.94], fill=YEL)
                d.text((cx + 12, y), word, font=f, fill=INK)
            else:
                d.text((cx, y), word, font=f, fill=WHITE)
            cx += ww + space
            n += 1
        y += lh

def base(w, h, pad=0):
    im = Image.new("RGB", (w, h), INK)
    # soft vertical glow
    g = Image.linear_gradient("L").resize((w, h)).point(lambda v: int(v * 0.35))
    im.paste((26, 32, 60), (0, 0), g)
    sk = skyline(w, int(h * 0.24))
    im.paste(sk, (0, h - pad - sk.height), sk)
    return im

def strip(d, x, y, tag, size=34):
    f = font("Inter-Black.otf", size)
    d.rectangle([x, y, x + d.textlength("BREAKING", font=f) + 36, y + size * 1.7], fill=RED)
    d.text((x + 18, y + size * 0.85), "BREAKING", font=f, fill=WHITE, anchor="lm")
    x2 = x + d.textlength("BREAKING", font=f) + 36
    tf = font("Inter-Bold.otf", size)
    d.rectangle([x2, y, x2 + d.textlength(tag.upper(), font=tf) + 36, y + size * 1.7], fill=WHITE)
    d.text((x2 + 18, y + size * 0.85), tag.upper(), font=tf, fill=INK, anchor="lm")

def brand(d, w, y, m):
    d.text((m, y), "MY BOMBAY", font=font("InterDisplay-Black.otf", 46), fill=WHITE)
    d.rectangle([m, y + 62, m + 90, y + 68], fill=YEL)
    d.text((w - m, y + 12), "@mybombay.in", font=font("Inter-SemiBold.otf", 30), fill=MUTE, anchor="ra")

def wrap(d, text, f, width):
    out, line = [], ""
    for w_ in text.split():
        t = (line + " " + w_).strip()
        if d.textlength(t, font=f) <= width: line = t
        else: out.append(line); line = w_
    return out + [line]

def card(out, tag, headline, sub, source):
    W, H, m = 1080, 1350, 72
    im = base(W, H, pad=96); d = ImageDraw.Draw(im)
    brand(d, W, 64, m)
    strip(d, m, 190, tag)
    f, lines, lh = layout_headline(d, headline, W - 2 * m, 520)
    draw_headline(d, f, lines, lh, m, 290)
    y = 290 + len(lines) * lh + 36
    sf = font("Inter-Medium.otf", 38)
    for ln in wrap(d, sub, sf, W - 2 * m):
        d.text((m, y), ln, font=sf, fill=(215, 220, 232)); y += 52
    d.text((m, y + 20), source, font=font("Inter-Medium.otf", 26), fill=MUTE)
    assert y < H - 400, "text overflows card"
    d.rectangle([0, H - 96, W, H], fill=YEL)
    d.text((m, H - 48), "FOLLOW @MYBOMBAY.IN FOR MUMBAI NEWS", font=font("Inter-Black.otf", 30), fill=INK, anchor="lm")
    im.save(out)

def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def reel(out, tag, headline, points, source, fps=30):
    W, H, m = 1080, 1920, 80
    pts = points.split("|")
    bg = base(W, H)
    probe = ImageDraw.Draw(bg)
    f, lines, lh = layout_headline(probe, headline, W - 2 * m, 640, start=120)
    pf = font("Inter-SemiBold.otf", 46)
    # timeline (seconds): strip 0-0.5, headline 0.4-2.4, hold, each point 1.8s, end card
    t_pts = 3.4
    dur = t_pts + 1.8 * len(pts) + 2.2
    tmp = tempfile.mkdtemp()
    for i in range(int(dur * fps)):
        t = i / fps
        im = bg.copy(); d = ImageDraw.Draw(im)
        brand(d, W, 110, m)
        # strip slides in from the left
        strip(d, int(m - 700 * (1 - ease(t / 0.5))), 300, tag, size=40)
        # headline words pop in
        draw_headline(d, f, lines, lh, m, 420, reveal=ease((t - 0.4) / 2.0))
        y = 420 + len(lines) * lh + 60
        for k, p in enumerate(pts):
            a = ease((t - t_pts - 1.8 * k) / 0.4)
            if a <= 0: break
            dx = int(60 * (1 - a))
            for j, ln in enumerate(wrap(d, p, pf, W - 2 * m - 50)):
                if j == 0:
                    d.rectangle([m + dx, y + 14, m + dx + 14, y + 44], fill=YEL)
                d.text((m + 40 + dx, y), ln, font=pf, fill=WHITE); y += 62
            y += 26
        d.text((m, H - 120), source, font=font("Inter-Medium.otf", 30), fill=MUTE)
        # end CTA
        if t > dur - 2.0:
            a = ease((t - (dur - 2.0)) / 0.4)
            d.rectangle([0, int(H - 420 * a), W, H], fill=YEL)
            d.text((W // 2, int(H - 260 * a)), "FOLLOW @MYBOMBAY.IN", font=font("InterDisplay-Black.otf", 72), fill=INK, anchor="mm")
            d.text((W // 2, int(H - 170 * a)), "Mumbai news, fast & fact-checked", font=font("Inter-SemiBold.otf", 40), fill=INK, anchor="mm")
        im.save(f"{tmp}/{i:05d}.jpg", quality=92)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{tmp}/%05d.jpg",
                    "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], check=True)



# ---- Photo template (layout from the user's reference) ----
def fit(path, w, h):
    """Cover-crop an image to w x h; a labelled grey placeholder when no photo is given."""
    if path and os.path.exists(path):
        im = Image.open(path).convert("RGB")
        s = max(w / im.width, h / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        l, t = (im.width - w) // 2, (im.height - h) // 3
        return im.crop((l, t, l + w, t + h))
    im = Image.new("RGB", (w, h), (58, 64, 82))
    ImageDraw.Draw(im).text((w // 2, h // 2), "PHOTO", font=font("Inter-Bold.otf", max(24, w // 10)), fill=(120, 128, 150), anchor="mm")
    return im

def show(path, w, h, keep=0.82):
    """Like fit(), but never hides much of the photo: if cover-crop would keep < `keep` of it,
    the whole photo is shown on a blurred, darkened copy of itself (owner: no half-hidden photos)."""
    if not (path and os.path.exists(path)):
        return fit(path, w, h)
    im = Image.open(path).convert("RGB")
    r, R = im.width / im.height, w / h
    if min(r / R, R / r) >= keep:
        return fit(path, w, h)
    bg = fit(path, w, h).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.45))
    s = min(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bg.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    return bg

def circle(im, path, cx, cy, r, ring=10):
    ph = fit(path, 2 * r, 2 * r)
    mask = Image.new("L", (8 * r, 8 * r), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 8 * r - 1, 8 * r - 1], fill=255)
    mask = mask.resize((2 * r, 2 * r), Image.LANCZOS)  # smooth edge
    ImageDraw.Draw(im).ellipse([cx - r - ring, cy - r - ring, cx + r + ring, cy + r + ring], fill=WHITE)
    im.paste(ph, (cx - r, cy - r), mask)

def photo_card(out, main, inset1, inset2, headline, sub, label="", hl="red"):
    box, hl_ink = (YEL, INK) if hl == "yellow" else (RED, WHITE)
    W, H, m = 1080, 1350, 40
    im = fit(main, W, 1000).crop((0, 0, W, 1000))
    canvas = Image.new("RGB", (W, H), (0, 0, 0)); canvas.paste(im, (0, 0))
    # fade photo into the black band
    fade = Image.linear_gradient("L").resize((W, 620))
    canvas.paste(Image.new("RGB", (W, 620), (0, 0, 0)), (0, 1000 - 620), fade)
    if label:  # e.g. "Representative image · Photo: X / CC BY-SA"
        lf = font("Inter-SemiBold.otf", 22)
        lw = ImageDraw.Draw(canvas).textlength(label, font=lf)
        ImageDraw.Draw(canvas).rectangle([W - m - lw - 24, m, W - m, m + 40], fill=(0, 0, 0))
        ImageDraw.Draw(canvas).text((W - m - 12, m + 20), label, font=lf, fill=WHITE, anchor="rm")
    if inset1: circle(canvas, inset1, 190, 300, 170)
    if inset2: circle(canvas, inset2, W - 190, 300, 170)
    d = ImageDraw.Draw(canvas)
    # brand pill
    bf = font("InterDisplay-Black.otf", 30)
    d.rectangle([m, m, m + d.textlength("MY BOMBAY", font=bf) + 36, m + 54], fill=YEL)
    d.text((m + 18, m + 27), "MY BOMBAY", font=bf, fill=INK, anchor="lm")
    # headline: centred lines, *phrase* on red
    size = 100
    while True:
        f = font("InterDisplay-Bold.otf", size)
        sp = d.textlength(" ", font=f)
        lines, line, lw = [], [], 0
        for word, hi in tokens(headline):
            ww = d.textlength(word, font=f)
            if line and lw + sp + ww > W - 2 * m:
                lines.append((line, lw)); line, lw = [], 0
            line.append((word, hi, ww)); lw += (sp if lw else 0) + ww
        lines.append((line, lw))
        lh = int(size * 1.2)
        if len(lines) <= 3 or size <= 60: break
        size -= 4
    sf = font("Inter-Bold.otf", 38)
    sub_lines = wrap(d, sub, sf, W - 2 * m)
    y = H - 44 - len(sub_lines) * 50 - 24 - len(lines) * lh
    for line, lw in lines:
        x = (W - lw) / 2
        for i, (word, hi, ww) in enumerate(line):
            if hi:  # red box spans the gap to the next highlighted word
                nxt = i + 1 < len(line) and line[i + 1][1]
                d.rectangle([x - 6, y + lh * 0.06, x + ww + (sp if nxt else 6), y + lh * 0.98], fill=box)
            d.text((x, y), word, font=f, fill=hl_ink if hi else WHITE)
            x += ww + sp
        y += lh
    y += 24
    for ln in sub_lines:
        d.text((W / 2, y), ln, font=sf, fill=WHITE, anchor="ma"); y += 50
    canvas.save(out)

if __name__ == "__main__":
    # photo: out main inset1 inset2 headline sub  (pass "" for a missing photo)
    {"card": card, "reel": reel, "photo": photo_card}[sys.argv[1]](*sys.argv[2:])
