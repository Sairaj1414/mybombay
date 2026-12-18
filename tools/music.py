"""Original background music for Reels (made here, so no copyright claims and no credit needed).
Owner, 2026-12-18: music must fit the news, not the same track on every Reel -> one mood per kind of story, 3 versions each.
Usage: python3 music.py   -> writes tools/music/<mood>-{1,2,3}.m4a (~30 s, whole bars, loopable)
"""
import glob, os, subprocess, tempfile, wave
import numpy as np

SR = 44100
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music")
NOTE = lambda n: 440 * 2 ** ((n - 69) / 12)  # MIDI -> Hz
ARP, EIGHTHS, FOUR = "0.1.2.3.2.1.0.2.", "x.x.x.x.x.x.x.x.", "x...x...x...x..."
# mood: bpm, chords (MIDI root, minor/major), 16-step patterns per bar (kick, clap, hat, bass x = hit; lead 0-3 = chord note),
#       pad brightness, lead decay in s
MOODS = {
    "news":     dict(bpm=104, chords=[(57, "m"), (53, "M"), (48, "M"), (55, "M")], kick=FOUR, hat=EIGHTHS, bright=4),
    "politics": dict(bpm=92, chords=[(50, "m"), (50, "m"), (46, "M"), (45, "M")], kick="x.....x.x.......", clap="....x.......x...",
                     hat="..x...x...x...x.", bass="x.xxx.x.x.xxx.x.", lead="0...0.1.0...2.1.", bright=5, decay=0.10),
    "alert":    dict(bpm=126, chords=[(52, "m"), (52, "m"), (48, "M"), (50, "M")], kick=FOUR, clap="....x.......x...",
                     hat="x.xxx.xxx.xxx.xx", bass="xxxxxxxxxxxxxxxx", lead="3..3..3.....2...", bright=3, decay=0.07),
    "crime":    dict(bpm=84, chords=[(45, "m"), (45, "m"), (46, "M"), (45, "m")], kick="x.........x.....", clap="........x.......",
                     hat="..x...x...x..xx.", bass="x..x..x.x..x..x.", lead="0.....1.......0.", bright=3, decay=0.25),
    "sad":      dict(bpm=72, chords=[(57, "m"), (53, "M"), (48, "M"), (52, "m")], bass="x.......x.......", lead="0.1.2.3.2...1...", bright=2, decay=0.45),
    "sports":   dict(bpm=140, chords=[(52, "m"), (48, "M"), (55, "M"), (50, "M")], kick="x..x..x.x..x..x.", clap="....x.......x.xx",
                     hat=EIGHTHS, bass="x..x..x.x..x..x.", lead="0.0.2.0.3.0.2.1.", bright=7, decay=0.09),
    "party":    dict(bpm=128, chords=[(53, "m"), (49, "M"), (56, "M"), (51, "M")], kick=FOUR, clap="....x.......x...",
                     hat="..x...x...x...x.", bass="..xx..xx..xx..xx", lead="3..3..2..2..1.2.", bright=8, decay=0.16),
    "festive":  dict(bpm=112, chords=[(55, "M"), (55, "M"), (48, "M"), (50, "M")], kick="x..x..x...x.x...", clap="..x..x.x..x..x.x",
                     hat="xxxxxxxxxxxxxxxx", bass="x.....x...x.....", lead="0.1.2.2.3.2.1.1.", bright=4, decay=0.14),
    "upbeat":   dict(bpm=118, chords=[(48, "M"), (55, "M"), (57, "m"), (53, "M")], kick="x.....x.x.....x.", clap="....x.......x...",
                     hat="..x...x...x...x.", bass="x..x..x...x.x...", lead="0.2.3..2.3.2.1..", bright=2, decay=0.18),
    # owner liked the feel of a news-page "viral moment" Reel: warm, melodic, no vocals, ~86 bpm in F
    "trending": dict(bpm=86, chords=[(53, "M"), (48, "M"), (50, "m"), (46, "M")], kick=FOUR, hat=EIGHTHS, lead=ARP, bright=6),
}


def pick(mood, out):
    """Track for this Reel: the mood's 3 versions take turns (by number of videos in the folder), so neighbours differ."""
    folder, name = os.path.split(os.path.abspath(out))
    others = [f for f in glob.glob(f"{folder}/*.mp4") if os.path.basename(f) != name]  # a re-render keeps its track
    track = f"{DIR}/{mood}-{len(others) % 3 + 1}.m4a"
    assert os.path.exists(track), f"no music track {track}: run tools/music.py"
    return track


def tone(f, n, harm):
    t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, harm + 1))


def env(n, a=0.01, r=0.3):
    e = np.ones(n); ai, ri = int(a * SR), min(int(r * SR), n)
    e[:ai] = np.linspace(0, 1, ai); e[n - ri:] *= np.linspace(1, 0, ri)
    return e


def track(bpm, chords, kick="", clap="", hat="", bass=EIGHTHS, lead="", bright=4, decay=0.12, version=1, secs=30):
    step = int(SR * 15 / bpm); bar = step * 16
    key = (0, 3, -2)[version - 1]                      # versions: other key, other chord order, shifted melody
    chords = chords[version - 1:] + chords[:version - 1]
    lead = lead[4 * (version - 1):] + lead[:4 * (version - 1)]
    bars = round(SR * secs / bar / 4) * 4              # whole chord cycles, so the loop has no jump
    out = np.zeros((bars + 1) * bar); rng = np.random.default_rng(version)

    def hit(pos, x):
        out[pos:pos + len(x)] += x

    for b in range(bars):
        root, q = chords[b % 4]; root += key; s = b * bar; third = 3 if q == "m" else 4
        for iv in (0, third, 7, 12):  # pad chord
            hit(s, 0.06 * tone(NOTE(root + iv), bar, bright) * env(bar, 0.3, 0.4))
        for i in range(16):
            p = s + i * step; on = lambda pat: pat[i:i + 1] == "x"
            if on(bass):
                n = step * 2 if bass[(i + 1) % 16] == "." else step
                hit(p, 0.18 * tone(NOTE(root - 12), n, 3) * env(n, 0.005, 0.1))
            if lead[i:i + 1].isdigit():
                n = int(5 * decay * SR)
                hit(p, (0.07 if kick else 0.16) * tone(NOTE(root + (12, 12 + third, 19, 24)[int(lead[i])]), n, 2) * np.exp(-np.arange(n) / (decay * SR)) * env(n, 0.003, 0.02))
            if on(kick):  # falling sine
                n = int(0.25 * SR); f = 50 + 70 * np.exp(-np.arange(n) / (0.03 * SR))
                hit(p, 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (0.08 * SR)))
            if on(clap):
                n = int(0.15 * SR); hit(p, 0.14 * np.diff(rng.standard_normal(n + 1)) * np.exp(-np.arange(n) / (0.035 * SR)))
            if on(hat):
                n = int(0.04 * SR); hit(p, 0.05 * rng.standard_normal(n) * np.exp(-np.arange(n) / (0.01 * SR)))
    out[:bar] += out[bars * bar:]; out = out[:bars * bar]  # note tails wrap to the start
    return out / np.abs(out).max() * 0.8


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True)
    for name, args in MOODS.items():
        assert all(len(v) == 16 for k, v in args.items() if k in ("kick", "clap", "hat", "bass", "lead")), name
        for v in (1, 2, 3):
            x = track(**args, version=v); assert np.abs(x).max() <= 0.81 and 20 < len(x) / SR < 40
            w = os.path.join(tempfile.mkdtemp(), "t.wav")
            with wave.open(w, "wb") as f:
                f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype("<i2").tobytes())
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-ac", "2",
                            "-c:a", "aac", "-b:a", "96k", f"{DIR}/{name}-{v}.m4a"], check=True)
    print("wrote", len(MOODS) * 3, "tracks to", DIR)
