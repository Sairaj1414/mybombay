"""Find real videos on official/news X accounts. Usage: python3 tools/xvideos.py "water|pipeline|पाणी" [handle ...]
Prints: time | handle | size, length | post URL | text | direct mp4 URL (download with: curl -A Mozilla/5.0 -o clip.mp4 "<url>")"""
import json, re, subprocess, sys, urllib.parse
HANDLES = "mybmc MumbaiPolice Central_Railway WesternRly MMRDAOfficial MumbaiMetro3 CSMIA_Official CMOMaharashtra Dev_Fadnavis mid_day fpjindia TOIMumbai htTweets lokmattimeseng".split()
kw = re.compile(sys.argv[1], re.I)
for h in sys.argv[2:] or HANDLES:
    cur, seen = "", 0
    for _ in range(4):  # ~20 posts per page
        u = f"https://api.fxtwitter.com/2/profile/{h}/statuses" + (f"?cursor={urllib.parse.quote(cur)}" if cur else "")
        try:  # the default curl user agent gets 404
            d = json.loads(subprocess.run(["curl", "-s", "-m", "20", "-A", "Mozilla/5.0", u], capture_output=True, text=True).stdout)
        except ValueError:
            break
        for s in d.get("results", []):
            seen += 1; v = (s.get("media") or {}).get("videos")
            if v and kw.search(s.get("text") or ""):
                print(s["created_at"], h, f"{v[0].get('width')}x{v[0].get('height')} {v[0].get('duration')}s", s["url"], s["text"][:140].replace("\n", " "), v[0]["url"], sep=" | ")
        cur = (d.get("cursor") or {}).get("bottom")
        if not cur:
            break
    if not seen:
        print(f"# {h}: no posts returned", file=sys.stderr)
