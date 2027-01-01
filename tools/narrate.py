"""AI narrator (owner, 31 Dec 2026: the edge-tts voice is bad, but Reels need a voice): Chatterbox Multilingual (MIT licence), Indian English.
Usage: python3 tools/narrate.py out.wav "First line." "Second line." [--female] [--speed=1.2]      also used by story.py and reel.py --voice
narrator-m/f.flac are synthetic voices made with Svara-TTS (Apache 2.0), not a real person. Never swap in a recording of a real person without their consent.
First use installs about 5 GB into /root/tts (~5 min); then about 10 s of work per second of speech on 2 cores.
Owner, 1 Jan 2027: the voice felt slow. It was the silence (21% of the track, gaps up to 1.35 s), not the speaking. So gaps are cut, delivery is more
expressive and the track is sped up with the pitch kept: speed 1.2 for alerts, 1.08 for clip checks, group chats and everything else.
Every line is transcribed and compared with the script; a misread line is spoken again. Names can still be off: read the "heard:" lines."""
import ctypes, difflib, gc, json, os, re, subprocess, sys
VENV = "/root/tts/v"; HERE = os.path.dirname(os.path.abspath(__file__)); GAP = .07; KEEP = .06  # seconds of silence between lines, inside a line
norm = lambda w: re.sub(r"[^\w']", "", w.lower())


def align(text, heard):
    """Script words with times: matched words take the heard time, words between them share the gap. heard = [(start, end, word)]"""
    said = text.split(); a = [norm(w) for w in said]; b = [norm(h[2]) for h in heard]; t = [None] * len(said)
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size):
            t[m.a + k] = heard[m.b + k][:2]
    i = 0
    while i < len(t):
        if t[i]:
            i += 1; continue
        j = next((k for k in range(i, len(t)) if t[k]), len(t))
        s = t[i - 1][1] if i else heard[0][0]; e = t[j][0] if j < len(t) else max(s, heard[-1][1]); d = (e - s) / (j - i)
        for k in range(i, j):
            t[k] = (s + d * (k - i), s + d * (k - i + 1))
        i = j
    return [(s, e, w) for (s, e), w in zip(t, said)]


def squeeze(iv, n, keep):
    """Cuts every silence between the spoken samples iv = [(start, end)] to at most keep. Returns the kept pieces and a function old sample -> new sample."""
    cut = [(a, min(b + keep, iv[k + 1][0]) if k + 1 < len(iv) else n) for k, (a, b) in enumerate(iv)]
    cut[0] = (0, cut[0][1])
    def new(x):
        p = 0
        for a, b in cut:
            if x < a: return p
            if x <= b: return p + x - a
            p += b - a
        return p
    return cut, new


def narrate(lines, out, female=False, speed=1.08):
    """Writes out (wav). Returns words [(start, end, word)] and the start time of each line."""
    if not os.path.exists(f"{VENV}/ok"):
        sh = lambda c: subprocess.run(c, shell=True, check=True)
        sh(f"pip install -q --break-system-packages uv; uv venv -q --clear -p 3.11 {VENV}")
        sh(f"uv pip install -q --python {VENV}/bin/python chatterbox-tts faster-whisper 'setuptools<80'; touch {VENV}/ok")
    r = subprocess.run([f"{VENV}/bin/python", os.path.abspath(__file__), "--worker", json.dumps([lines, os.path.abspath(out), female])], stdout=subprocess.PIPE, text=True,
                       env={**os.environ, "MALLOC_ARENA_MAX": "1", "MALLOC_TRIM_THRESHOLD_": "0"})  # memory grew per line until an 8 GB machine killed it
    assert r.returncode == 0, "narrator failed (see the error above)"
    res = json.loads(r.stdout.strip().split("\n")[-1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-af", f"rubberband=tempo={speed}:formant=preserved,highpass=f=80,equalizer=f=3200:t=q:w=1:g=3,"
                    "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-18:TP=-1.5", "-ar", "44100", f"{out}.tmp.wav"], check=True)
    os.replace(f"{out}.tmp.wav", out)
    return [(a / speed, b / speed, w) for a, b, w in res["words"]], [x / speed for x in res["starts"]]


def worker(lines, out, female):
    import librosa, numpy as np, soundfile as sf, torch
    load = torch.load; torch.load = lambda *a, **k: load(*a, **{**k, "map_location": "cpu"})  # chatterbox forgets this on machines without a GPU
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    tts = ChatterboxMultilingualTTS.from_pretrained(torch.device("cpu")); ear = WhisperModel("small.en", device="cpu", compute_type="int8")
    digits = [-1] + [i for t, i in ear.hf_tokenizer.get_vocab().items() if re.search(r"\d", t) and not t.startswith("<|")]  # hear "twelve", not "12": number lines failed the match
    tts.prepare_conditionals(f"{HERE}/narrator-{'f' if female else 'm'}.flac", exaggeration=.9)
    audio, words, starts, pos = [], [], [], 0.0
    for line in lines:
        best = None
        for seed in (7, 8, 9):
            gc.collect(); ctypes.CDLL("libc.so.6").malloc_trim(0); torch.manual_seed(seed)
            y = tts.generate(line, language_id="en", exaggeration=.9, cfg_weight=.3, temperature=.8)[0].numpy()
            y = librosa.effects.trim(y, top_db=38)[0]
            segs = ear.transcribe(librosa.resample(y, orig_sr=tts.sr, target_sr=16000), language="en", word_timestamps=True, suppress_tokens=digits)[0]
            heard = [(float(w.start), float(w.end), w.word.strip()) for s in segs for w in s.words]
            score = difflib.SequenceMatcher(None, "".join(map(norm, line.split())), "".join(norm(h[2]) for h in heard)).ratio()
            if heard and (best is None or score > best[0]):
                best = (score, y, heard)
            if score >= .93:
                break
        assert best and best[0] >= .75, f"the narrator cannot say this line clearly, reword it: {line!r}"
        score, y, heard = best
        print(f"heard ({score:.2f}):", " ".join(h[2] for h in heard), file=sys.stderr, flush=True)
        pad = int(.03 * tts.sr); iv = [(max(0, int(a) - pad), min(len(y), int(b) + pad)) for a, b in librosa.effects.split(y, top_db=34, frame_length=1024, hop_length=256)]
        cut, new = squeeze(iv, len(y), int(KEEP * tts.sr)); at = lambda x: new(x * tts.sr) / tts.sr
        heard = [(at(a), at(b), w) for a, b, w in heard]; y = np.concatenate([y[a:b] for a, b in cut])
        starts.append(pos); words += [(pos + s, pos + e, w) for s, e, w in align(line, heard)]
        audio += [y, np.zeros(int(GAP * tts.sr), np.float32)]; pos += len(y) / tts.sr + GAP
    sf.write(out, np.concatenate(audio), tts.sr)
    print(json.dumps({"words": words, "starts": starts}))


if __name__ == "__main__":
    w = align("Not a big rupee here", [(0, 1, "not"), (2, 3, "rupee"), (3, 4, "hear")])  # self-check
    assert [x[2] for x in w] == ["Not", "a", "big", "rupee", "here"] and w[1][0] == 1 and w[2][:2] == (1.5, 2) and w[4][1] == 4
    cut, new = squeeze([(0, 10), (40, 50)], 55, 5)
    assert cut == [(0, 15), (40, 55)] and [new(x) for x in (0, 10, 30, 40, 50, 55)] == [0, 10, 15, 15, 25, 30]
    if sys.argv[1] == "--worker":
        worker(*json.loads(sys.argv[2]))
    else:
        a = [x for x in sys.argv[1:] if not x.startswith("--")]; sp = [float(x[8:]) for x in sys.argv if x.startswith("--speed=")]
        print(narrate(a[1:], a[0], "--female" in sys.argv, *sp)[1])
