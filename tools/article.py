"""Print time, text and embedded reel/X links of news articles, read live from the shell.
Usage: python3 article.py <url> [<url> ...]      Text without punctuation (Mid-Day) can hide decimals: "15 crore" may be 1.5."""
import html, re, subprocess, sys
import sys; sys.stdout.reconfigure(errors='replace')  # emoji surrogates in JSON-LD crashed print


def parse(x):
    b = re.search(r'"articleBody"\s*:\s*"((?:[^"\\]|\\.)*)"', x, re.S)
    body = re.sub(r"<(script|style)\b.*?</\1>", "", x, flags=re.S)
    t = html.unescape(b[1]) if b else " ".join(html.unescape(p) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", body, re.S))
    t = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), t)  # Loksatta/Saamana escape Marathi as \\uXXXX
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
    dates = re.findall(r'"date(?:Published|Modified)"\s*:\s*"([^"]+)"', x)[:2]
    return dates, t, sorted(set(re.findall(r"https?://(?:www\.)?(?:instagram\.com/(?:reel|p)/[\w-]+|(?:x|twitter)\.com/\w+/status/\d+)", x)))


if __name__ == "__main__":
    assert parse('<style>p{}</style><p class="a">Hi <b>Mumbai</b></p>"datePublished":"2026-12-18"') == (["2026-12-18"], "Hi Mumbai", [])
    assert parse('"articleBody":"\\u092a BMC"')[1] == "\u092a BMC"
    for u in sys.argv[1:]:
        x = subprocess.run(["curl", "-sL", "-m", "30", "-A", "Mozilla/5.0 Chrome/120", u], capture_output=True).stdout.decode(errors="ignore")
        dates, text, embeds = parse(x)
        print(f"\n== {u}\n{dates}\n{text[:4000]}\nEMBEDS {embeds}")
