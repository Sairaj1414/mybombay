"""What Maharashtra is searching for right now (Google Trends daily list). Usage: python3 tools/hot.py
A topic here is only a lead: confirm the news, find the Mumbai angle, find a real clip."""
import html, re, subprocess
x = subprocess.run(["curl", "-s", "-m", "20", "-A", "Mozilla/5.0", "https://trends.google.com/trending/rss?geo=IN-MH"], capture_output=True, text=True).stdout
items = re.findall(r"<item>(.*?)</item>", x, re.S)
if not items:
    print("!! no trends returned: use the topics carried by 3+ outlets in tools/fresh.py instead")
get = lambda tag, s: [html.unescape(html.unescape(t)) for t in re.findall(rf"<{tag}>(.*?)</{tag}>", s, re.S)]
for i in sorted(items, key=lambda i: -int(re.sub(r"\D", "", (get("ht:approx_traffic", i) or ["0"])[0]) or 0)):
    print((get("ht:approx_traffic", i) or ["?"])[0], "|", get("title", i)[0], "|", (get("ht:news_item_title", i) or [""])[0][:110])
