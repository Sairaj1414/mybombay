"""Download a free stock video from a Pexels video page.
Usage: python3 get_clip.py https://www.pexels.com/video/<slug>-<id>/ out.mp4
Needs www.pexels.com and videos.pexels.com reachable (works on a normal computer;
in the cloud workspace both must be allowed in Settings > Capabilities)."""
import re, sys, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def mp4_url(html):
    # the page has no plain mp4 link; it sits URL-encoded in the "Edit in Canva" button
    m = re.search(r"file-url=(https%3A%2F%2Fvideos\.pexels\.com[^&\"']+?\.mp4)", html)
    return urllib.parse.unquote(m.group(1)) if m else None


def get_clip(page, out):
    html = urllib.request.urlopen(urllib.request.Request(page, headers=UA), timeout=30).read().decode("utf-8", "ignore")
    url = mp4_url(html)
    if not url:
        sys.exit("no mp4 link found on " + page)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(out, "wb") as f:
        f.write(r.read())
    print(out, url)


assert mp4_url('a href="x?file-url=https%3A%2F%2Fvideos.pexels.com%2Fvideo-files%2F1%2F1-hd_1080_1920_25fps.mp4&y=2"') \
    == "https://videos.pexels.com/video-files/1/1-hd_1080_1920_25fps.mp4"

if __name__ == "__main__":
    get_clip(sys.argv[1], sys.argv[2])
