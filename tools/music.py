"""Original background music for Reels (made here, so no copyright claims and no credit needed).
Usage: python3 music.py   -> writes tools/music/{news,upbeat,calm}.m4a (60 s, loopable)
"""
import os, subprocess, tempfile, wave
import numpy as np

SR = 44100
NOTE = lambda n: 440 * 2 ** ((n - 69) / 12)  # MIDI -> Hz
# mood: bpm, chords (MIDI roots, minor/major), drums on?, pad brightness
MOODS = {
    "news":   (104, [(57, "m"), (53, "M"), (48, "M"), (55, "M")], True, 4),   # Am F C G, steady pulse
    "upbeat": (118, [(48, "M"), (55, "M"), (57, "m"), (53, "M")], True, 5),   # C G Am F
    "calm":   (80,  [(50, "m"), (46, "M"), (53, "M"), (48, "M")], False, 3),  # Dm Bb F C
    # owner liked the feel of a news-page "viral moment" Reel: warm, melodic, no vocals, ~86 bpm in F
    "trending": (86, [(53, "M"), (48, "M"), (50, "m"), (46, "M")], True, 6),  # F C Dm Bb
}


def tone(f, n, harm):
    t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, harm + 1))


def env(n, a=0.01, r=0.3):
    e = np.ones(n); ai, ri = int(a * SR), min(int(r * SR), n)
    e[:ai] = np.linspace(0, 1, ai); e[n - ri:] *= np.linspace(1, 0, ri)
    return e


def track(bpm, chords, drums, bright, secs=60):
    beat = int(SR * 60 / bpm); bar = beat * 4
    out = np.zeros(int(SR * secs) + bar)
    rng = np.random.default_rng(7)
    for b in range(len(out) // bar):
        root, q = chords[b % len(chords)]
        s = b * bar
        for iv in (0, 3 if q == "m" else 4, 7, 12):  # pad chord
            out[s:s + bar] += 0.06 * tone(NOTE(root + iv), bar, bright) * env(bar, 0.3, 0.4)
        for i in range(8):  # bass eighths
            n = beat // 2; p = s + i * n
            out[p:p + n] += 0.18 * tone(NOTE(root - 12), n, 3) * env(n, 0.005, 0.1)
        if bright >= 6:  # melodic pluck arpeggio on top (gives the "trending" track its hook)
            for i, iv in enumerate((12, 16 if q == "M" else 15, 19, 24, 19, 16 if q == "M" else 15, 12, 19)):
                n = beat // 2; p = s + i * n
                out[p:p + n] += 0.07 * tone(NOTE(root + iv), n, 2) * np.exp(-np.arange(n) / (0.12 * SR))
        if drums:
            for i in range(4):
                p = s + i * beat; n = int(0.25 * SR)
                f = 50 + 70 * np.exp(-np.arange(n) / (0.03 * SR))  # kick: falling sine
                out[p:p + n] += 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (0.08 * SR))
                for h in (0, beat // 2):  # hats
                    m = int(0.04 * SR); q2 = p + h
                    out[q2:q2 + m] += 0.05 * rng.standard_normal(m) * np.exp(-np.arange(m) / (0.01 * SR))
    out = out[:int(SR * secs)]
    return out / np.abs(out).max() * 0.8


if __name__ == "__main__":
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music"); os.makedirs(d, exist_ok=True)
    for name, args in MOODS.items():
        x = track(*args); assert np.abs(x).max() <= 0.81 and len(x) == SR * 60
        w = os.path.join(tempfile.mkdtemp(), "t.wav")
        with wave.open(w, "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-ac", "2", "-c:a", "aac", "-b:a", "128k",
                        f"{d}/{name}.m4a"], check=True)
        print("wrote", f"{d}/{name}.m4a")
