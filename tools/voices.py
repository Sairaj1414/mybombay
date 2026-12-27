"""Remove background music from a clip, keep the real voices: python3 tools/voices.py src.mp4 voices.wav
Needs: pip install --break-system-packages torch torchaudio demucs soundfile (about 50 s for a 60 s clip).
shortcut: a sung song counts as voice and stays, so use it only over instrumental music (check a music-only second is silent)."""
import subprocess, sys, tempfile
import soundfile as sf, torch
from demucs.apply import apply_model
from demucs.pretrained import get_model

src, out = sys.argv[1:3]
wav = tempfile.mkdtemp() + "/a.wav"
subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ar", "44100", "-ac", "2", wav], check=True)
a, sr = sf.read(wav, dtype="float32")
w = torch.tensor(a.T)
r = w.mean(0)
m = get_model("htdemucs").eval()
with torch.no_grad():
    o = apply_model(m, ((w - r.mean()) / r.std())[None], device="cpu", split=True, overlap=0.25)[0] * r.std() + r.mean()
sf.write(out, o[m.sources.index("vocals")].T.numpy(), sr)
