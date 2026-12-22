"""Background music for Reels: original tracks on real sampled instruments (made here, so no copyright claims).
Owner 2026-12-18: music must fit the news. Owner 2026-12-22: "change bgm, it's same in every reel" -> 4 different arrangements per mood, least recently used first.
pick(mood, out) also uses ANY extra file named tools/music/<mood>-<anything>.m4a or .mp3 (e.g. the owner's own Suno tracks).
Rebuild (only to change the compositions): apt-get install fluidsynth fluid-soundfont-gm; pip install mido; python3 tools/music.py
Sounds: FluidR3 GM soundfont (MIT license).
"""
import glob, os, random, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR, LOG = os.path.join(ROOT, "tools/music"), os.path.join(ROOT, "posts/music-log.txt")
MOODS = ("news", "politics", "alert", "crime", "sad", "sports", "party", "festive", "upbeat", "trending")


def pick(mood, out):
    """The mood's least recently used track. Logged in posts/music-log.txt (commit it); a re-render keeps its track."""
    name = os.path.basename(out)
    log = [l.rstrip("\n").split(" | ") for l in open(LOG)] if os.path.exists(LOG) else []
    tracks = sorted(os.path.basename(f) for f in glob.glob(f"{DIR}/{mood}-*.m*"))
    assert tracks, f"no music for {mood}"
    for n, t in log:
        if n == name and t in tracks:
            return f"{DIR}/{t}"
    last = {t: i for i, (_, t) in enumerate(log)}
    t = min(tracks, key=lambda x: last.get(x, -1))
    with open(LOG, "a") as f:
        f.write(f"{name} | {t}\n")
    return f"{DIR}/{t}"


# drums: General MIDI note -> 16 steps (x hit, o soft)
DRUMS = {
    "none": {},
    "pop": {36: "x.....x.x.......", 38: "....x.......x...", 42: "x.o.x.o.x.o.x.o."},
    "house": {36: "x...x...x...x...", 39: "....x.......x...", 46: "..x...x...x...x.", 42: "o.o.o.o.o.o.o.o."},
    "hiphop": {36: "x..x......x.....", 38: "....x.......x...", 42: "x.xox.xxx.xox.x."},
    "trap": {36: "x......x..x.....", 39: "........x.......", 42: "x.x.x.xxx.x.xxxx"},
    "rock": {36: "x...x.x.x...x.x.", 38: "....x.......x...", 49: "x...............", 42: "x.x.x.x.x.x.x.x."},
    "dhol": {36: "x..x..x...x.x...", 64: "..x..x.x.x...x.x", 63: "x..o..x..o.x..o.", 39: "....x.......x...", 54: "x.x.x.x.x.x.x.x."},
    "lezim": {41: "x.xx..x.x.xx..x.", 65: "x..x..x...x..xx.", 54: "..x...x...x...x.", 80: "x.......x......."},
    "tabla": {64: "x..x..x.x..x....", 60: "..x..x.x..x.x.x.", 61: "....o.......o..o"},
    "taiko": {41: "x.....x.x.......", 43: "...x........x.xx", 36: "x.......x......."},
    "tick": {76: "x...o...x...o...", 36: "x..............."},
    "clock": {37: "x.o.x.o.x.o.x.o.", 36: "x.......x.......", 45: "..............x."},
    "bossa": {36: "x..xx..xx..xx..x", 37: "x..x..x...x..x..", 70: "xoxoxoxoxoxoxoxo"},
    "march": {38: "x.xxx.x.x.xxxxxx", 36: "x...x...x...x...", 49: "x..............."},
    "shaker": {70: "xoxoxoxoxoxoxoxo", 36: "x.......x......."},
    "samba": {36: "x..xx..xx..xx..x", 62: "x.x..x.x.x..x.xx", 70: "xoxoxoxoxoxoxoxo", 39: "....x.......x..."},
}
MAJ, MIN = (0, 4, 7), (0, 3, 7)
# chord progressions: (semitones above the key, chord)
P = {
    "epic": [(0, MIN), (8, MAJ), (3, MAJ), (10, MAJ)], "dark": [(0, MIN), (0, MIN), (1, MAJ), (0, MIN)], "tense": [(0, MIN), (5, MIN), (8, MAJ), (7, MAJ)],
    "pop": [(0, MAJ), (7, MAJ), (9, MIN), (5, MAJ)], "warm": [(0, MAJ), (9, MIN), (5, MAJ), (7, MAJ)], "folk": [(0, MAJ), (0, MAJ), (5, MAJ), (7, MAJ)],
    "raga": [(0, MIN), (0, MIN), (10, MAJ), (0, MIN)], "hope": [(5, MAJ), (7, MAJ), (0, MAJ), (9, MIN)], "blues": [(0, MIN), (3, MAJ), (5, MAJ), (0, MIN)],
    "drone": [(0, MIN), (0, MIN), (0, MIN), (0, MIN)],
}
# bpm, key (MIDI), progression, drums, bass (instrument, steps), chords (instrument, steps), lead (instrument, steps)  - instruments: GM program numbers from 0
T = {
    "news": [(100, 57, "epic", "pop", (38, "x..x..x.x..x..x."), (45, "x.x.x.x.x.x.x.x."), (0, "x...x..x....x...")),
             (112, 62, "warm", "house", (33, "x.....x.x.....x."), (4, "..x..x....x..x.."), (12, "x.x..x.x..x.x...")),
             (92, 55, "tense", "tick", (43, "x.......x......."), (48, "x..............."), (46, "x.x.x.x.x.x.x.x.")),
             (120, 60, "blues", "bossa", (32, "x..x..x.x..x..x."), (27, "x..x..x...x..x.."), (11, "x...x.x...x....."))],
    "politics": [(88, 50, "tense", "march", (43, "x...x...x...x..."), (61, "x.......x..x...."), (56, "x.....x.x.......")),
                 (96, 52, "blues", "hiphop", (33, "x..x......x..x.."), (16, "....x.......x..."), (28, "x.xx..x.x.xx..x.")),
                 (104, 57, "epic", "clock", (45, "x.x.x.x.x.x.x.x."), (44, "x..............."), (6, "x..x..x.x..x..x.")),
                 (84, 48, "raga", "tabla", (32, "x.......x..x...."), (20, "x..............."), (104, "x..x.x..x...x..."))],
    "alert": [(128, 52, "tense", "house", (38, "xxxxxxxxxxxxxxxx"), (62, "x.......x......."), (81, "x..x..x...x.....")),
              (140, 50, "epic", "trap", (39, "x......x..x....."), (52, "x..............."), (14, "x.......x.......")),
              (116, 57, "dark", "taiko", (43, "x.x.x.x.x.x.x.x."), (44, "x..............."), (45, "x.xxx.x.x.xxx.x.")),
              (132, 55, "blues", "rock", (34, "x.x.x.x.x.x.x.x."), (30, "x.....x.x......."), (29, "x.x...x.x.x....."))],
    "crime": [(76, 45, "dark", "clock", (32, "x.....x.....x..."), (48, "x..............."), (0, "x.....x.........")),
              (90, 48, "blues", "hiphop", (36, "x..x..x...x....."), (4, "..x.....x......."), (59, "x...x.......x...")),
              (70, 50, "drone", "trap", (38, "x..............x"), (89, "x..............."), (108, "x..x..x.........")),
              (82, 52, "tense", "taiko", (42, "x.......x......."), (45, "..x.x.x...x.x.x."), (71, "x.......x..x...."))],
    "sad": [(66, 57, "epic", "none", (42, "x..............."), (0, "x.x.x.x.x.x.x.x."), (40, "x.......x.......")),
            (72, 52, "hope", "none", (32, "x.......x......."), (24, "x.x.x.x.x.x.x.x."), (73, "x.......x...x...")),
            (60, 50, "raga", "none", (89, "x..............."), (20, "x..............."), (77, "x.......x.....x.")),
            (68, 55, "warm", "shaker", (32, "x.......x......."), (48, "x..............."), (46, "x...x...x...x..."))],
    "sports": [(144, 52, "epic", "rock", (34, "x.x.x.x.x.x.x.x."), (30, "x..x..x.x..x...."), (61, "x...x.x.x.......")),
               (128, 57, "pop", "samba", (33, "x..x..x.x..x..x."), (61, "..x..x....x..x.."), (56, "x.x.x..x..x.....")),
               (150, 50, "tense", "trap", (39, "x......x..x....."), (62, "x.......x......."), (80, "x.x.x.x...x.x...")),
               (120, 55, "folk", "dhol", (33, "x..x..x.x..x..x."), (48, "x.......x......."), (111, "x..x.x..x.x....."))],
    "party": [(126, 53, "epic", "house", (38, "..x...x...x...x."), (81, "x..x..x...x..x.."), (80, "x.x..x.x..x.....")),
              (110, 57, "pop", "samba", (36, "x..x..x.x..x..x."), (27, "..x..x....x..x.."), (12, "x.xx.x.x.xx.x...")),
              (100, 50, "blues", "dhol", (38, "x..x..x...x....."), (62, "..x...x...x...x."), (104, "x.xx.x..x.xx....")),
              (120, 60, "warm", "pop", (36, "x.xx..x.x.xx..x."), (7, "x..x..x..x..x..."), (61, "x.....x.x......."))],
    "festive": [(116, 55, "folk", "lezim", (32, "x.....x.x.....x."), (20, "x..............."), (111, "x..x.x..x.x.x...")),
                (104, 57, "raga", "tabla", (32, "x.......x..x...."), (15, "x.x.x.x.x.x.x.x."), (73, "x.x..x..x...x...")),
                (128, 50, "folk", "dhol", (33, "x..x..x.x..x..x."), (21, "x.x.x.x.x.x.x.x."), (104, "x.xx.x.xx.x.....")),
                (96, 60, "warm", "shaker", (32, "x.......x......."), (46, "x.x.x.x.x.x.x.x."), (14, "x.......x...x..."))],
    "upbeat": [(118, 60, "pop", "pop", (33, "x.....x.x.....x."), (25, "x.xx.xxxx.xx.xxx"), (78, "x...x.x...x.....")),
               (108, 55, "warm", "bossa", (32, "x..x..x.x..x..x."), (24, "x..x..x...x..x.."), (12, "x.x...x.x.......")),
               (124, 57, "hope", "house", (38, "..x...x...x...x."), (0, "x..x..x.x..x..x."), (10, "x.x.x.x.x.x.x...")),
               (100, 62, "folk", "hiphop", (36, "x..x......x..x.."), (45, "x.x.x.x.x.x.x.x."), (11, "x..x..x...x....."))],
    "trending": [(86, 53, "warm", "hiphop", (33, "x.....x...x....."), (4, "x.......x......."), (0, "x.x..x..x...x...")),
                 (94, 57, "hope", "none", (32, "x.......x......."), (25, "x.xx.x.xx.xx.x.x"), (40, "x.......x...x...")),
                 (80, 52, "epic", "trap", (38, "x......x........"), (89, "x..............."), (108, "x.x.x..x..x.....")),
                 (102, 59, "pop", "shaker", (32, "x.....x.x......."), (46, "x.x.x.x.x.x.x.x."), (73, "x...x...x.x....."))],
}


def compose(row, seed, path, secs=30):
    import mido
    bpm, key, prog, drums, bass, comp, lead = row
    rng = random.Random(seed); mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm))); st = 120; ev = []
    note = lambda ch, n, s, l, v: ev.extend([(s, 1, "note_on", ch, n, min(120, v + rng.randint(-6, 6))), (s + l - 6, 0, "note_off", ch, n, 0)])
    for ch, (p, vol, pan) in enumerate(((bass[0], 100, 64), (comp[0], 78, 44), (lead[0], 96, 80))):
        tr.append(mido.Message("program_change", channel=ch, program=p)); tr.append(mido.Message("control_change", channel=ch, control=7, value=vol))
        tr.append(mido.Message("control_change", channel=ch, control=10, value=pan)); tr.append(mido.Message("control_change", channel=ch, control=91, value=70))
    bars = max(8, round(secs * bpm / 240 / 4) * 4); chords = P[prog]
    minor = chords[0][1] == MIN or prog == "raga"; scale = (0, 3, 5, 7, 10) if minor else (0, 2, 4, 7, 9)
    hits = [i for i, c in enumerate(lead[1]) if c == "x"]
    motif = [[rng.randrange(0, 8) for _ in hits] for _ in range(2)]  # A and B phrase: played A B A B', so the tune is recognisable
    gaps = lambda pat: [(i, next((j for j in range(i + 1, 16) if pat[j] != "."), 16) - i) for i, c in enumerate(pat) if c != "."]
    lo = lambda n, a: a + (n - a) % 12
    for b in range(bars):
        off, ch = chords[b % 4]; r = key + off; s = b * 16 * st
        for i, l in gaps(bass[1]):
            note(0, lo(r, 33) + (12 if i % 8 == 6 and rng.random() < .3 else 0), s + i * st, l * st, 92)
        arp = comp[1].count("x") >= 8 and comp[0] not in (21, 25)
        for k, (i, l) in enumerate(gaps(comp[1])):
            tones = [lo(r + x, 52) for x in ch]
            for n in ([sorted(tones)[k % 3] + (12 if k % 4 == 3 else 0)] if arp else tones):
                note(1, n, s + i * st, l * st, 74)
        if b >= 2 or secs < 20:  # two bars of groove first
            for (i, l), d in zip(gaps(lead[1]), motif[b % 2]):
                n = lo(key, 64) + scale[d % 5] + 12 * (d // 5)
                if i % 8 == 0:  # strong beats land on the chord
                    n = min((lo(r + x, 60) + 12 * o for x in ch for o in (0, 1)), key=lambda q: abs(q - n))
                note(2, n, s + i * st, min(l, 6) * st, 88)
        for n, pat in DRUMS[drums].items():
            for i, c in enumerate(pat):
                if c != ".":
                    note(9, n, s + i * st, st, 100 if c == "x" else 55)
        if drums != "none" and b % 4 == 3:  # small fill
            for i in (13, 14, 15):
                note(9, (50, 47, 45)[i - 13], s + i * st, st, 88)
    now = 0
    for t, _, kind, ch, n, v in sorted(ev):
        tr.append(mido.Message(kind, channel=ch, note=n, velocity=v, time=t - now)); now = t
    mid.save(path); return bars * 240 / bpm


if __name__ == "__main__":
    assert set(T) == set(MOODS)
    for f in glob.glob(f"{DIR}/*-[0-9].m4a"):
        os.remove(f)
    tmp = tempfile.mkdtemp()
    for m, rows in T.items():
        for v, row in enumerate(rows, 1):
            assert all(len(x[1]) == 16 for x in row[4:]) and all(len(p) == 16 for p in DRUMS[row[3]].values()), (m, v)
            length = compose(row, f"{m}{v}", f"{tmp}/t.mid")
            subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-r", "44100", "-F", f"{tmp}/t.wav", "/usr/share/sounds/sf2/FluidR3_GM.sf2", f"{tmp}/t.mid"], check=True, stdout=subprocess.DEVNULL)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/t.wav", "-t", f"{length:.3f}", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-ac", "2", "-c:a", "aac", "-b:a", "128k", f"{DIR}/{m}-{v}.m4a"], check=True)
    print("wrote", sum(map(len, T.values())), "tracks to", DIR)
