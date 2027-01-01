"""STORY REEL (owner's standard style, playbook rule 20): voiceover + a new real shot every ~1 s + big pop-up words + word-by-word captions.
Usage: python3 tools/story.py spec.json out.mp4        Example spec: tools/story-example.json
spec: {"tag": "CIVIC", "music": "alert", "calm": false, "poll": ["METRO", "ROAD"], "beats": [beat, ...]}      beats and length: playbook rules 23 and 26, 30 s cap
"y": 1300 on a beat = centre of its cards (default 960): move them off the thing people should look at; the captions of that beat move down to 1500-1570
"send": "YOUR OFFICE GROUP" -> the last beat shows "SEND THIS TO / YOUR OFFICE GROUP" (rule 28; replaces "poll": 2 comments on 145 Reels)
"captions": false = no word captions (gchat scenes: the bubbles already show every word)
"flat": true ON A BEAT = no zoom, shake, flash or dark gradient, black captions: put it on each beat that shows a drawn scene (alert, check, proof ...), never on the first beat
"poll": two 1-word options -> the last beat shows "COMMENT 1 = METRO / 2 = ROAD" (comments were ~0 with yes/no questions); not with calm
The last shot repeats the first one so the replay loops seamlessly (rewatches add watch time); "loop": false turns it off
"voice": false = no AI voice and no word captions: big cards + music only (the "say" text still sets the timing, so put every fact on the cards)
"speed": 1.2 for alerts (default 1.08): the narrator's pace, pitch stays the same
"female": true = the female narrator (default male). Spell numbers and abbreviations as words in "say" ("twenty eight", "I P R S")
"calm": true for deaths, accidents, crimes with victims: same captions and voice, but slow shots, no punch-in, flash, shake or thumps
beat: "say":   one spoken sentence (numbers in words or digits; facts only)
      "shots": ["clip.mp4@12.5", "photo.jpg@0.6", ...]  video @ start second, photo @ crop position 0-1; one per ~1 s of speech
      "cards": [["", "250y:1 IN 3|84w:LITRES"], ["leaked", "190r:LEAKED"]]  [word that triggers it ("" = start of the beat), lines "size+colour:TEXT"]
               colours: w white, y yellow, r red. Lines are split by |
      "level": [0.0, 0.81]  optional: water-style fill that moves from the first to the second share of the screen (levels, percentages)
"""
import asyncio, json, os, re, subprocess, sys, tempfile
import certifi
if os.path.exists("/root/.ccr/ca-bundle.crt"):  # cloud proxy; must be set before edge_tts is imported
    certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import cv2, edge_tts
import numpy as np
from PIL import Image, ImageDraw
from music import MOODS, pick
from narrate import narrate
from reel import F, H, M, RIGHT, TOP, W

COL = {"w": r"\c&HFFFFFF&", "y": r"\c&H00D6FF&", "r": r"\c&H3C3CFF&"}
POP = r"{\fscx60\fscy60\t(0,110,\fscx108\fscy108)\t(110,180,\fscx100\fscy100)}"
norm = lambda w: re.sub(r"[^\w']", "", w.lower())
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
ts = lambda s: f"0:{int(s // 60):02d}:{s % 60:05.2f}"


def speak(says, tmp, voice=True, female=False, speed=1.08):
    """Returns words (start, end, text) and the start time of each beat. voice: the narrator (narrate.py); without it edge-tts only sets the timing."""
    if voice:
        words, starts = narrate(says, f"{tmp}/v.wav", female, speed)
        return words, starts
    words = []
    async def go():
        c = edge_tts.Communicate(" ".join(says), "en-IN-NeerjaExpressiveNeural", rate="+6%", boundary="WordBoundary")
        with open(f"{tmp}/v.mp3", "wb") as f:
            async for x in c.stream():
                if x["type"] == "audio":
                    f.write(x["data"])
                elif x["type"] == "WordBoundary":
                    words.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]))
    asyncio.run(go())
    keep, new, a, off = [], [], 0, 0
    for i, w in enumerate(words):
        if i and w[0] - words[i - 1][1] > .3:
            keep.append((a, words[i - 1][1] + .14)); a = w[0] - .08; off += a - keep[-1][1]
        new.append((w[0] - off, w[1] - off, w[2]))
    keep.append((a, words[-1][1] + .4))
    sel = "+".join(f"between(t,{x:.3f},{y:.3f})" for x, y in keep)
    ff("-i", f"{tmp}/v.mp3", "-af", f"aselect='{sel}',asetpts=N/SR/TB", f"{tmp}/v.wav")
    # beats start where the voice reaches their first characters
    full = "".join(norm(w[2]) for w in new); starts = []; pos = 0
    assert full == norm("".join(says).replace(" ", "")), "voice words differ from the text: write symbols like % or Rs as words"
    ends = np.cumsum([len(norm(s.replace(" ", ""))) for s in says])
    for w in new:
        if pos == (0 if not starts else ends[len(starts) - 1]) and len(starts) < len(says):
            starts.append(w[0])
        pos += len(norm(w[2]))
    assert len(starts) == len(says), "could not match the beats to the voice"
    return new, [0.0] + starts[1:]


def card(text):
    d = ImageDraw.Draw(Image.new("L", (1, 1))); out = []
    for l in text.split("|"):
        m = re.match(r"(\d+)([wyr]):(.+)", l); assert m, f"bad card line: {l}"
        size, col, t = int(m[1]), m[2], m[3]
        assert d.textlength(t, font=F("Inter-Black.otf", round(size * .83))) * 1.03 <= RIGHT - M, f"card line too wide for the safe zone: {t}"
        out.append(r"{\fs%d%s}%s" % (size, COL[col], t))
    return r"\N".join(out)


def build(spec, out):
    beats = spec["beats"]; calm = spec.get("calm", False); drawn = lambda b: b.get("flat", spec.get("flat", False)); assert spec["music"] in MOODS, f"music must be one of {list(MOODS)}"
    if spec.get("poll") and not calm:
        a, b = spec["poll"]; beats[-1]["cards"] = [["", f"70w:COMMENT|110y:1 = {a}|110y:2 = {b}"]]
    if spec.get("send"):
        beats[-1]["cards"] = [["", f"70w:SEND THIS TO|{min(120, int(1250 / len(spec['send'])))}y:{spec['send']}"]]  # shown below the picture, in place of the last captions
    if spec.get("loop", True) and beats[0]["shots"][0] != beats[-1]["shots"][-1]:
        beats[-1]["shots"] = beats[-1]["shots"] + beats[0]["shots"][:1]
    tmp = tempfile.mkdtemp()
    words, st = speak([b["say"] for b in beats], tmp, spec.get("voice", True), spec.get("female", False), spec.get("speed", 1.08))
    T = words[-1][1] + .35; nxt = st[1:] + [T]
    print(f"length {T:.1f} s, beats at", [round(x, 1) for x in st]); assert T <= 30, "too long: 30 s is the cap (length to aim for: playbook rules 23 and 26)"
    # shots -> frames, with punch-in, flash on each cut and a shake on each beat
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{tmp}/base.mp4"], stdin=subprocess.PIPE)
    shade = np.array([1 - 110 / 255 * min(1, max(0, y - 850) / 450) for y in range(H)], np.float32)[:, None, None]  # darker lower half under the captions
    n = 0; xs = np.arange(W); fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    for b, a, e in zip(beats, st, nxt):
        flat = drawn(b)
        assert (e - a) / len(b["shots"]) <= (3.6 if calm or flat else 2.2), f"add shots: {b['say']!r} holds each shot {(e - a) / len(b['shots']):.1f} s"
        for i, s in enumerate(b["shots"]):
            src, x = s.rsplit("@", 1); end = round((a + (e - a) * (i + 1) / len(b["shots"])) * 30); cnt = end - n
            if src.lower().endswith((".jpg", ".jpeg", ".png")):
                ff("-i", src, "-vf", f"scale=-2:'max({H},ceil(ih*{W}/iw/2)*2)',crop={W}:{H}:(iw-{W})*{x}:(ih-{H})/2", f"{tmp}/p.png")
                frames = [cv2.imread(f"{tmp}/p.png")] * cnt
            else:
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", x, "-i", src, "-vf", f"fps=30,{fit}", "-frames:v", str(cnt),
                                      "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
                frames = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)); assert frames, f"no video at {s}"
                frames += [frames[-1]] * (cnt - len(frames))
            for k, f in enumerate(frames):
                t = n / 30; q = 0 if calm else 14 * max(0, 1 - (t - a) * 30 / 9)
                z = 1 + .0025 * k + (0 if calm else .22 * max(0, 1 - k / 6) ** 2) + q * .003
                f = f.copy() if flat else cv2.warpAffine(f, np.float32([[z, 0, W / 2 * (1 - z) + q * np.sin(n * 2.9)], [0, z, H / 2 * (1 - z) + q * np.cos(n * 3.7)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
                if "level" in b:
                    u = min(1, (t - a) / .9); lv = b["level"][0] + (b["level"][1] - b["level"][0]) * u * u * (3 - 2 * u)
                    y = (H * (1 - lv) + 16 * np.sin(xs / 95 + t * 6) + 9 * np.sin(xs / 41 - t * 8)).astype(np.float32)
                    f = np.where((np.arange(H)[:, None] > y[None])[..., None], cv2.addWeighted(f, .42, np.full_like(f, (205, 120, 15)), .58, 0), f)
                    cv2.polylines(f, [np.stack([xs, y], 1).astype(np.int32)], False, (255, 240, 200), 9, cv2.LINE_AA)
                if k < 3 and n >= 3 and not calm and not flat:
                    f = cv2.addWeighted(f, 1, np.full_like(f, 255), (.35, .2, .08)[k], 0)
                if not flat: f = (f * shade).astype(np.uint8)
                enc.stdin.write(f.tobytes()); n += 1
    enc.stdin.close(); assert enc.wait() == 0
    # tag
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    x = M
    for text, bg, fg in (("MY BOMBAY", (255, 214, 0), (0, 0, 0)), (spec["tag"], (220, 30, 40), (255, 255, 255))):
        f = F("Inter-Black.otf", 40); w = d.textlength(text, font=f)
        d.rounded_rectangle([x, TOP, x + w + 40, TOP + 70], radius=12, fill=bg); d.text((x + 20, TOP + 35), text, font=f, fill=fg, anchor="lm"); x += w + 56
    im.save(f"{tmp}/o.png")
    ev = []
    say = lambda a, b, s, x: ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},{s},,0,0,0,,{x}")
    for b, a, e in zip(beats, st, nxt):
        at = [a if not w else next((x[0] for x in words if a - .01 <= x[0] < e and norm(x[2]) == norm(w)), None) for w, _ in b["cards"]]
        assert None not in at, f"card word not spoken in: {b['say']!r}"
        for (_, text), c0, c1 in zip(b["cards"], at, at[1:] + [e]):
            say(c0, c1 - .02, "B", ("" if c0 == 0 else r"{\fad(250,0)}" if calm else POP) + (r"{\pos(495,1450)}" if spec.get("send") and b is beats[-1] else r"{\an5\pos(495,%d)}" % b["y"] if "y" in b else "") + card(text))  # frame 0 shows the hook at full size
    groups = []
    for w in words:  # captions: up to 3 words, never across two beats
        if not groups or len(groups[-1]) == 3 or any(abs(w[0] - s) < .01 for s in st[1:]):
            groups.append([])
        groups[-1].append(w)
    nextw = [w[0] for w in words[1:]] + [T]; i = 0
    # drawn yellow scenes: black captions with a red word, lower down and without an outline
    for g in groups if spec.get("voice", True) and spec.get("captions", True) else []:
        gb = beats[max(k for k, x in enumerate(st) if x <= g[0][0] + .01)]; flat = drawn(gb)
        base, hot = (r"\c&H111111&", r"\c&H2F1EE0&") if flat else (COL["w"], COL["y"])
        pre = r"{\bord0\shad0\an2\pos(495,1550)%s}" % base if flat else r"{\an2\pos(495,1570)}" if "y" in gb else ""  # low cards push the captions down
        for j, w in enumerate(g):
            if (spec.get("send") or flat) and w[0] >= st[-1] - .01: break  # the send card says it
            say(w[0], nextw[i], "C", pre + " ".join("{%s}%s{%s}" % (hot, v[2], base) if q == j else v[2] for q, v in enumerate(g))); i += 1
    style = "&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1"
    open(f"{tmp}/s.ass", "w").write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: B,Inter Black,128,{style},9,4,5,{M},{W - RIGHT},0,1\nStyle: C,Inter ExtraBold,72,{style},7,2,2,{M},{W - RIGHT},470,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev))
    # voice + ducked music + a whoosh before and a thump on every beat
    # calm: neither
    ms = lambda t: int(max(0, t) * 1000)
    fx = [f"anoisesrc=d=0.45:c=pink:a=0.5,bandpass=f=1400:w=1400,afade=t=in:d=0.25,afade=t=out:st=0.25:d=0.2,adelay={ms(t - .25)}:all=1" for t in st[1:]]
    fx += [f"sine=f=52:d=0.5,volume=1.2,afade=t=out:d=0.5,adelay={ms(t)}:all=1" for t in st]
    fx = [] if calm else fx
    fc = f"[0:v][1:v]overlay,subtitles={tmp}/s.ass[v];[2:a]volume={1.7 if spec.get("voice", True) else 0},asplit[vo][k];[3:a]volume=0.95[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=5:release=250[m];"
    fc += "".join(f"{x}[x{i}];" for i, x in enumerate(fx)) + "[vo][m]" + "".join(f"[x{i}]" for i in range(len(fx)))
    fc += f"amix=inputs={len(fx) + 2}:duration=longest:normalize=0,atrim=0:{T},loudnorm=I=-15:TP=-1.5[a]"
    track = pick(spec["music"], out)
    ff("-i", f"{tmp}/base.mp4", "-i", f"{tmp}/o.png", "-i", f"{tmp}/v.wav", "-stream_loop", "-1", "-i", track, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
       "-t", str(T), "-ar", "48000", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out)
    ff("-i", out, "-vf", "fps=1.3,scale=270:-1,tile=8x3", "-frames:v", "1", os.path.splitext(out)[0] + ".check.jpg")
    print("done:", out, "| look at the .check.jpg grid, then delete it")


if __name__ == "__main__":
    build(json.load(open(sys.argv[1])), sys.argv[2])
