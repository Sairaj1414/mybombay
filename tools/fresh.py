"""Fast live check: Mumbai/Maharashtra headlines newer than N hours from outlet sitemaps/RSS, newest first (IST).
Usage: python3 fresh.py [hours=5] [topic regex, e.g. "choksi|चोक्सी": all India, not only Mumbai]      A headline here is only a lead: open the article and find a 2nd outlet."""
import html, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

IST = timezone(timedelta(hours=5, minutes=30))
FEEDS = {"TOI": "https://timesofindia.indiatimes.com/sitemap/today", "MidDay": "https://www.mid-day.com/news-sitemap.xml",
         "FPJ": "https://www.freepressjournal.in/news-sitemap.xml", "IE": "https://indianexpress.com/news-sitemap.xml",
         "HT": "https://www.hindustantimes.com/feeds/rss/cities/mumbai-news/rssfeed.xml", "Loksatta": "https://www.loksatta.com/news-sitemap.xml",
         "Prahaar": "https://www.prahaar.in/news-sitemap.xml", "TV9": "https://www.tv9marathi.com/news-sitemap.xml",
         "Mirror": "https://www.mumbaimirror.com/staticsitemap/news-sitemap.xml", "LokmatT": "https://www.lokmattimes.com/google-news-sitemap.xml"}
KEY = re.compile(r"mumbai|bmc|thane|maharashtra|मुंबई|ठाणे|पालिका|लोकल|मेट्रो|महाराष्ट्र", re.I)


def when(s):
    s = s.replace("<![CDATA[", "").replace("]]>", "").strip()
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        d = parsedate_to_datetime(s)
    return (d if d.tzinfo else d.replace(tzinfo=IST)).astimezone(IST)


def parse(xml):
    for b in re.findall(r"<(?:url|item)>(.*?)</(?:url|item)>", xml, re.S):
        g = lambda p: (m := re.search(p, b, re.S)) and " ".join(html.unescape(m[1].replace("<![CDATA[", "").replace("]]>", "")).split()) or ""
        d = g(r"(?:publication_date|pubDate)>(.*?)</")
        if d:
            yield when(d), g(r"title>(.*?)</"), g(r"<(?:loc|link)>(.*?)</")


if __name__ == "__main__":
    assert when("Fri, 18 Dec 2026 01:00:00 +0000") == when("2026-12-18T06:30:00+05:30")  # UTC feeds become IST
    now, hours, rows = datetime.now(IST), float((sys.argv + [5])[1]), []
    KEY = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 else KEY
    for name, url in FEEDS.items():
        x = subprocess.run(["curl", "-sL", "-m", "30", "-A", "Mozilla/5.0 Chrome/120", url], capture_output=True).stdout.decode(errors="ignore")
        got = list(parse(x))
        if not got:
            print(f"!! {name}: no dated items (feed blocked or changed)")
        rows += [(d, name, t, u) for d, t, u in got if timedelta(0) <= now - d <= timedelta(hours=hours) and KEY.search(t + u)]
    for d, name, t, u in sorted(rows, reverse=True):
        print(d.strftime("%H:%M"), name, "|", t, "|", u)
