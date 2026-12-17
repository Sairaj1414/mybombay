"""Vertical Reel edit, 1080x1920: yellow MY BOMBAY tag, red tag + headline over a bottom fade,
optional big hook line for the first seconds and optional English subtitles of the speech.
All text stays in the Instagram Reels safe zone. No creator handle on the video (owner: credit in caption only).
Usage: python3 reel.py out.mp4 src.mp4 "VIRAL VIDEO" "White line 1|White line 2" [--sub "Yellow line"]
                       [--hook "Big first line?"] [--start 0] [--len 12] [--subs]
--subs: speech -> English subtitles (Whisper large-v3, ~3 GB download on first use, ~1.5 min per 30 s).
        The subtitle text is printed and saved next to out.mp4 as .srt.txt: read it, and drop --subs if it looks wrong.
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1080, 1920, 60
# Instagram Reels safe zone: no text in the top 250 px (Reels header, camera), the bottom 420 px
# (username, caption, audio) or the right 180 px (like/comment/share buttons).
TOP, BOTTOM, RIGHT = 250, H - 420, W - 180
IN = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(IN + n, s)
ROW = 82


def headline_top(n_rows):
    return BOTTOM - ROW * n_rows - 90  # top of the red tag


def overlay(path, tag, lines, sub=""):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(1000, H):  # bottom fade keeps text readable on any frame
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(235 * min(1, (y - 1000) / 300))))
    t = F("Inter-Black.otf", 44)
    d.rounded_rectangle([M, TOP, M + d.textlength("MY BOMBAY", font=t) + 40, TOP + 72], radius=12, fill=(255, 214, 0))
    d.text((M + 20, TOP + 36), "MY BOMBAY", font=t, fill=(0, 0, 0), anchor="lm")
    rows = [(l, F("Inter-ExtraBold.otf", 66), (255, 255, 255)) for l in lines] + ([(sub, F("Inter-ExtraBold.otf", 56), (255, 214, 0))] if sub else [])
    y = headline_top(len(rows)) + 90
    r = F("Inter-Bold.otf", 38)
    d.rounded_rectangle([M, y - 90, M + d.textlength(tag, font=r) + 36, y - 28], radius=10, fill=(220, 30, 40))
    d.text((M + 18, y - 59), tag, font=r, fill=(255, 255, 255), anchor="lm")
    for text, f, col in rows:
        assert M + d.textlength(text, font=f) <= RIGHT, f"line too long for the safe zone: {text}"
        d.text((M, y), text, font=f, fill=col)
        y += ROW
    im.save(path)


def hook_png(path, text):
    """Big centred hook, wrapped to the safe width, on a yellow box."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = F("Inter-Black.otf", 84)
    lines, cur = [], ""
    for w in text.split():
        if cur and M + 40 + d.textlength(cur + " " + w, font=f) > RIGHT - 40:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    assert len(lines) <= 3, "hook too long: max 3 lines"
    assert all(M + 40 + d.textlength(l, font=f) <= RIGHT - 40 for l in lines), "a hook word is too long"
    h = 104 * len(lines) + 50
    y0 = 760 - h // 2
    d.rounded_rectangle([M, y0, RIGHT, y0 + h], radius=24, fill=(255, 214, 0, 245))
    for i, l in enumerate(lines):
        d.text(((M + RIGHT) / 2, y0 + 25 + 52 + 104 * i), l, font=f, fill=(0, 0, 0), anchor="mm")
    im.save(path)


def speech_to_subs(src, start, length):
    """Whisper large-v3 -> English segments [(start, end, text)] for the trimmed part."""
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(length), "-i", src,
                          "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768  # PyAV in this image can't open files itself
    m = WhisperModel("large-v3", device="cpu", compute_type="int8")
    _, info = m.transcribe(audio[:16000 * 30], vad_filter=True)
    task = "transcribe" if info.language == "en" else "translate"
    segs, _ = m.transcribe(audio, task=task, vad_filter=True, language=info.language)
    return [(s.start, s.end, s.text.strip()) for s in segs if s.text.strip()]


def ass(path, segs, bottom_y):
    t = lambda s: f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
    with open(path, "w") as f:
        f.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter,56,&H00FFFFFF,&H00FFFFFF,&H90000000,&H90000000,1,0,0,0,100,100,0,0,3,12,0,2,{M},{W - RIGHT},{H - bottom_y},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
        for a, b, text in segs:
            f.write(f"Dialogue: 0,{t(a)},{t(b)},S,,0,0,0,,{text}\n")


MUSIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music")  # tools/music.py makes these


def tts(text, path, voice="en-IN-PrabhatNeural"):
    """Neural voiceover (Microsoft Edge TTS, Indian English male). Needs pip install edge-tts."""
    import asyncio, certifi
    if os.path.exists("/root/.ccr/ca-bundle.crt"):  # cloud proxy re-signs TLS; edge-tts reads certifi at import
        certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
    import edge_tts
    asyncio.run(edge_tts.Communicate(text, voice, rate="+8%").save(path))
    assert os.path.getsize(path) > 1000, "voiceover came back empty"


def render(out, src, tag, lines, sub="", hook="", start=0.0, length=30.0, subs=False, music="news", voice="", fill=None, audio="mix"):
    probe = lambda *a: subprocess.check_output(["ffprobe", "-v", "error", *a, src], text=True).strip()
    dur = float(probe("-show_entries", "format=duration", "-of", "csv=p=0")) - start
    end = min(dur, length)
    has_audio = bool(probe("-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0"))
    tmp = tempfile.mkdtemp()
    overlay(f"{tmp}/o.png", tag, lines, sub)
    inputs = ["-ss", str(start), "-t", str(end), "-i", src, "-i", f"{tmp}/o.png"]
    # whole frame kept for non-vertical sources, on a blurred fill of itself instead of black bars
    crop = f"crop=ih*4/5:ih:(iw-ih*4/5)*{fill}:0," if fill is not None else ""  # tight 4:5 zoom on the action
    v = (f"[0:v]{crop}split[s1][s2];[s1]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30,eq=brightness=-0.15[bg];"
         f"[s2]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=30[b];[b][1:v]overlay=0:0[v0]")
    last = "v0"
    if subs and has_audio:
        segs = speech_to_subs(src, start, end)
        with open(os.path.splitext(out)[0] + ".srt.txt", "w") as f:
            f.writelines(f"{a:.1f}-{b:.1f} {x}\n" for a, b, x in segs)
        print("SUBTITLES:", *[f"{a:.1f}-{b:.1f} {x}" for a, b, x in segs] or ["(no speech)"], sep="\n  ")
        if segs:
            n_rows = len(lines) + (1 if sub else 0)
            ass(f"{tmp}/s.ass", segs, headline_top(n_rows) - 30)
            v += f";[{last}]subtitles={tmp}/s.ass[v1]"; last = "v1"
    if hook:
        hook_png(f"{tmp}/h.png", hook)
        inputs += ["-i", f"{tmp}/h.png"]
        v += f";[{last}][2:v]overlay=0:0:enable='lt(t,2.5)'[v2]"; last = "v2"
    v += f";[{last}]fade=t=out:st={end - 0.7}:d=0.7[o]"
    # owner: every Reel has music; under real sound it stays low so speech is heard
    track = f"{MUSIC}/{music}.m4a"; assert os.path.exists(track), f"no music track {track}: run tools/music.py"
    mi = len([x for x in inputs if x == "-i"])
    inputs += ["-stream_loop", "-1", "-t", str(end), "-i", track]
    # voiceover on top: real sound and music duck under it
    # owner 2026-12-17: --audio natural = real sound only (when it is good), music = replace bad real sound, mix = both
    keep = has_audio and audio != "music"
    mvol = 0 if audio == "natural" and has_audio else 0.15 if voice else 0.35 if keep else 0.7
    mix = [f"[{mi}:a]volume={mvol},atrim=0:{end}[m]"]
    ins = (["[0:a]volume=0.25[r]"] if voice and keep else []) + mix
    labels = ("[r]" if voice and keep else "[0:a]" if keep else "") + "[m]"
    if voice:
        tts(voice, f"{tmp}/v.mp3")
        vlen = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{tmp}/v.mp3"], text=True))
        assert vlen + 0.3 <= end, f"voiceover {vlen:.1f}s is longer than the clip {end:.1f}s: shorten the text"
        inputs += ["-i", f"{tmp}/v.mp3"]
        ins.append(f"[{mi + 1}:a]adelay=300:all=1,volume=1.6[vo]"); labels += "[vo]"
    n = labels.count("[")
    v += ";" + ";".join(ins) + f";{labels}amix=inputs={n}:duration=longest:normalize=0,atrim=0:{end},alimiter=limit=0.9[mx]"
    v += f";[mx]afade=t=out:st={end - 1}:d=1[a]"; amap = "[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", v, "-map", "[o]", "-map", amap,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("out"); p.add_argument("src"); p.add_argument("tag"); p.add_argument("lines")
    p.add_argument("--sub", default=""); p.add_argument("--hook", default="")
    p.add_argument("--start", type=float, default=0); p.add_argument("--len", type=float, default=12)
    p.add_argument("--subs", action="store_true")
    p.add_argument("--music", default="news", choices=["news", "upbeat", "calm", "trending"])
    p.add_argument("--audio", default="mix", choices=["mix", "natural", "music"], help="natural: real sound only; music: replace real sound")
    p.add_argument("--fill", type=float, help="wide clip: zoom to a 4:5 crop; 0 = left edge, 0.5 = centre, 1 = right edge")
    p.add_argument("--voice", default="", help="voiceover script (facts only, from the 2 outlets)")
    a = p.parse_args()
    render(a.out, a.src, a.tag, a.lines.split("|"), a.sub, a.hook, a.start, a.len, a.subs, a.music, a.voice, a.fill, a.audio)
