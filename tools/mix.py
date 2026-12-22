"""Topic mix of the last 20 posted items (playbook rule 21). Usage: python3 tools/mix.py"""
import collections, os, re
TOPICS = ["CIVIC", "TRANSPORT", "WEATHER", "POLITICS", "CRIME", "COURT", "BUSINESS", "SPORTS", "CITY LIFE", "GOOD NEWS"]
SAME = {"TRAIN": "TRANSPORT", "TRAFFIC": "TRANSPORT", "METRO": "TRANSPORT", "AIR QUALITY": "WEATHER", "CITY": "CITY LIFE", "ENTERTAINMENT": "CITY LIFE"}


def topic(line):
    m = re.search(r"POSTED (?:REEL )?(?:STORY )?([A-Z][A-Z ]+?):", line)
    return SAME.get(m[1], m[1]) if m else None


assert topic("x | POSTED REEL STORY CIVIC: y") == "CIVIC" and topic("x | POSTED TRAIN: y") == "TRANSPORT" and topic("x | SKIPPED y: z") is None
log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../posts/news-log.txt"), encoding="utf-8").read().splitlines()
last = [t for t in map(topic, log) if t in TOPICS][-20:]
c = collections.Counter(last)
print("last posts, newest first:", ", ".join(last[::-1][:6]))
for t in sorted(TOPICS, key=lambda t: c[t]):
    print(f"{t:10} {c[t]:2}", "MISSING" if not c[t] else "TOO MUCH" if c[t] > .3 * len(last) else "")
