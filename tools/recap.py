"""Daily 'Mumbai in 30 seconds' Reel from the day's already-posted cards (1080x1350 jpgs), 1080x1920.
Each card ~4 s with a crossfade, on a blurred copy of itself; title + counter stay in the Reels safe zone.
Usage: python3 recap.py out.mp4 "16 Dec" card1.jpg card2.jpg ...   (2-9 cards, most important first)
       python3 recap.py out.mp4 --morning "18 Dec" weather.jpg news1.jpg ...   (daily "Mumbai This Morning" Reel, flows/morning.md)
"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from reel import W, H, M, TOP, BOTTOM, RIGHT, F, hook_png
from music import pick

SEC, ZOOMS = 3.7, ((0.84, 0.45), (0.92, 0.8), (1.0, 0.45))  # rule 23: hard punch-in cuts every ~1.2 s, backdrop light pulses so qc.py's scdet sees each cut (>= 0.5 cuts/s)
CW = RIGHT - M  # card width inside the safe zone


def frame(card, title, n, total, path, z=1.0, light=0.45):
    c = Image.open(card).convert("RGB")
    bg = ImageEnhance.Brightness(c.resize((W, H)).filter(ImageFilter.GaussianBlur(40))).enhance(light)  # stretch is hidden by the blur
    ch = int(c.height * CW / c.width)
    y0 = BOTTOM - ch - 10
    assert y0 >= TOP + 110, "card too tall for the safe zone"
    cw, chz = int(CW * z), int(ch * z)  # z < 1 shrinks the card around its centre, so it never leaves the safe zone
    bg.paste(c.resize((cw, chz), Image.LANCZOS), (M + (CW - cw) // 2, y0 + (ch - chz) // 2))
    d = ImageDraw.Draw(bg)
    f = F("Inter-Black.otf", 50)
    d.text((M, TOP + 40), title, font=f, fill=(255, 214, 0), anchor="lm")
    cnt = f"{n}/{total}"
    fc = F("Inter-Bold.otf", 40)
    assert M + d.textlength(title, font=f) + 40 + d.textlength(cnt, font=fc) <= RIGHT, "title too long"
    d.text((RIGHT, TOP + 40), cnt, font=fc, fill=(255, 255, 255), anchor="rm")
    bg.save(path)


def render(out, date, cards, title="MUMBAI TODAY", hook=None, music="upbeat"):
    assert 2 <= len(cards) <= 9, "2-9 cards"
    tmp = tempfile.mkdtemp()
    ins, chain = [], ""
    for i, c in enumerate(cards):
        for j, (z, light) in enumerate(ZOOMS):
            frame(c, f"{title} · {date}", i + 1, len(cards), f"{tmp}/{i}_{j}.png", z, light)
            ins += ["-loop", "1", "-t", str(SEC / len(ZOOMS)), "-i", f"{tmp}/{i}_{j}.png"]
    n = len(cards) * len(ZOOMS)
    total = len(cards) * SEC
    hook_png(f"{tmp}/h.png", hook or f"Mumbai in {round(total)} seconds")
    ins += ["-i", f"{tmp}/h.png", "-stream_loop", "-1", "-i", pick(music, out)]  # owner: every Reel has music
    for i in range(n):
        chain += f"[{i}:v]fps=30,format=yuv420p,setsar=1[c{i}];"
    chain += "".join(f"[c{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[x];"
    chain += f"[x][{n}:v]overlay=0:0:enable='lt(t,2)',fade=t=out:st={total - 0.6}:d=0.6[o];[{n + 1}:a]loudnorm=I=-14:TP=-1.5,afade=t=out:st={total - 1}:d=1[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", chain, "-map", "[o]", "-map", "[a]",
                    "-t", str(total), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    if sys.argv[2] == "--morning":
        render(sys.argv[1], sys.argv[3], sys.argv[4:], "THIS MORNING", "Your Mumbai morning update", "news")
    else:
        render(sys.argv[1], sys.argv[2], sys.argv[3:])
