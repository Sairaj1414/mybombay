"""Vertical Reel edit, 1080x1920: yellow MY BOMBAY tag top-left, red tag + headline over a bottom fade.
No creator handle on the video (owner: credit goes in the caption only).
Usage: python3 reel.py out.mp4 src.mp4 "VIRAL VIDEO" "White line 1|White line 2" ["Yellow line"] [max_seconds]
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1080, 1920, 60
# Instagram Reels safe zone: no text in the top 250 px (Reels header, camera), the bottom 420 px
# (username, caption, audio) or the right 180 px (like/comment/share buttons).
TOP, BOTTOM, RIGHT = 250, H - 420, W - 180
IN = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(IN + n, s)


def overlay(path, tag, lines, sub=""):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(1000, H):  # bottom fade keeps text readable on any frame
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(235 * min(1, (y - 1000) / 300))))
    t = F("Inter-Black.otf", 44)
    d.rounded_rectangle([M, TOP, M + d.textlength("MY BOMBAY", font=t) + 40, TOP + 72], radius=12, fill=(255, 214, 0))
    d.text((M + 20, TOP + 36), "MY BOMBAY", font=t, fill=(0, 0, 0), anchor="lm")
    rows = [(l, F("Inter-ExtraBold.otf", 66), (255, 255, 255)) for l in lines] + ([(sub, F("Inter-ExtraBold.otf", 56), (255, 214, 0))] if sub else [])
    y = BOTTOM - 82 * len(rows)
    r = F("Inter-Bold.otf", 38)
    d.rounded_rectangle([M, y - 90, M + d.textlength(tag, font=r) + 36, y - 28], radius=10, fill=(220, 30, 40))
    d.text((M + 18, y - 59), tag, font=r, fill=(255, 255, 255), anchor="lm")
    for text, f, col in rows:
        assert M + d.textlength(text, font=f) <= RIGHT, f"line too long for the safe zone: {text}"
        d.text((M, y), text, font=f, fill=col)
        y += 82
    im.save(path)


def render(out, src, tag, lines, sub="", max_s=60):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    end = min(dur, max_s)
    png = os.path.join(tempfile.mkdtemp(), "o.png")
    overlay(png, tag, lines, sub)
    # shortcut: assumes the clip has an audio track; a silent clip makes ffmpeg fail, add anullsrc if that happens
    # scale+pad keeps the whole frame for non-vertical sources
    v = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps=30[v];[v][1:v]overlay=0:0,fade=t=out:st={end - 0.7}:d=0.7[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(end), "-i", src, "-i", png, "-filter_complex",
                    v + f";[0:a]afade=t=out:st={end - 1}:d=1[a]", "-map", "[o]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    render(a[0], a[1], a[2], a[3].split("|"), a[4] if len(a) > 4 else "", float(a[5]) if len(a) > 5 else 60)
