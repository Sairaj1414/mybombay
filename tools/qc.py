"""Editing QC gate (owner rule 23): python3 tools/qc.py reel.mp4 [--clip] -> prints metrics and FAIL lines. Run before every post."""
import re, subprocess, sys
f = sys.argv[1]
raw = "--clip" in sys.argv  # story.md style A: a real event clip left raw needs no cut rate
run = lambda *a: subprocess.run(a, capture_output=True, text=True).stderr
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
cuts = len(re.findall(r"lavfi.scd.time", run("ffmpeg", "-i", f, "-vf", "scdet=t=8,metadata=print", "-an", "-f", "null", "-")))
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", run("ffmpeg", "-i", f, "-af", "ebur128", "-vn", "-f", "null", "-"))
lufs = float(lufs[-1]) if lufs else -99  # last match = the summary
# frame 0 brightness: a near-black first frame loses the scroll
b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-frames:v", "1", "-vf", "scale=1:1,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout[0]
print(f"duration {dur:.1f}s | cuts {cuts} ({cuts/dur:.2f}/s) | loudness {lufs:.1f} LUFS | frame0 brightness {b}/255")
fail = []
if not 9 <= dur <= 30.5: fail.append("length must be 9-30 s")
if cuts / dur < 0.5 and not raw: fail.append("too static: need a new shot about every 1-2 s (>= 0.5 cuts/s)")
if not -18 <= lufs <= -11: fail.append("loudness off: aim -16 to -13 LUFS")
if b < 35: fail.append("first frame too dark")
# every 1,000+ view Reel opened on a face (Nikam, MC Stan, Salman); place/stock openers stayed ~130
import cv2, numpy as np
cap = cv2.VideoCapture(f); _, fr = cap.read()
if abs(fr.shape[1] / fr.shape[0] - 9 / 16) > .01: fail.append(f"not 9:16 ({fr.shape[1]}x{fr.shape[0]})")  # 31 Dec: a 4:5 file went out with stretched text
fr = cv2.resize(fr, (540, 960)); det = cv2.FaceDetectorYN.create(__file__.replace("qc.py", "models/face_yunet.onnx"), "", (540, 960), 0.8)
faces = det.detect(fr)[1]  # YuNet (opencv_zoo, MIT); OpenCV 5 dropped the Haar files
if faces is None or not any(w * h > 50 * 50 for _, _, w, h in faces[:, :4]): print("NOTE no face in frame 0: open on the person in the story if a real photo of them exists")
# 1 Jan 2027: three Reels that opened on a flat drawn board got a 90% skip rate and under 50 views. Older Reels have at most 43% of the screen in one colour, those had 66-89%.
def flat(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, x = cap.read()
    if not ok: return 0
    q = cv2.resize(x, (270, 480)).astype(int) // 16; n = np.bincount((q[..., 0] * 256 + q[..., 1] * 16 + q[..., 2]).ravel()); return n.max() / n.sum()
board = [flat(t) > .5 for t in range(int(dur))]
if any(board[:4]): fail.append("opens on a flat drawn board: the first 4 s must be real video or a real photo of the story")
if sum(board) > .4 * len(board): fail.append(f"{sum(board)} of {len(board)} s are flat drawn boards: 40% at most")
print("\n".join("FAIL " + x for x in fail) or "QC OK")
sys.exit(1 if fail else 0)
