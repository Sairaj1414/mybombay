# FORMAT TEST flow (owner rule 28, 2-15 Jan 2027)
WHICH FORMAT: slots are 0 = morning, 1 = midday, 2 = evening. Run:
`python3 -c "import datetime as d,sys;n=d.datetime.now(d.timezone(d.timedelta(hours=5,minutes=30)));print(['ALERT','CHECK','BIG STORY'][((n.date()-d.date(2027,1,2)).days+int(sys.argv[1]))%3])" SLOT`
Never swap the format because another one is easier: the rotation stops posting time from deciding the winner.

REAL VIDEO FIRST (rule 28, corrected 1 Jan): build every Reel as tools/flows/story.md says, from real footage, with headline cards and word captions on it. First beat = the thing itself: the place, the person, the clip being checked, or hands using the object (a phone, an ATM, a tap). Find the footage BEFORE writing the script; none = choose another story.
  Drawn scenes are inserts: one or two beats of 2-5 s in the middle, for what footage cannot show (which stations, which hours, the proof), with `"flat": true` and `"cards": []` on those beats only. Never first, never more than 40%.
SPEC: `"voice": true, "loop": false, "send": "YOUR OFFICE GROUP"`, the same narrator, 15-20 s. ALERT adds `"speed": 1.2` (owner's choice), the others use the default; keep this the same all 14 days.
1. For a drawn insert: mkdir -p /tmp/w, write /tmp/w/data.json, then `python3 tools/scenes/render.py alert` (or check, gchat) -> /tmp/w/<name>.mp4, 24 s.
   Times need the voice first: run tools/narrate.py once (`--speed=1.2` for ALERT), read the line starts it prints, put them in "at" and "end", then render. The narrator blurs letters spoken one by one ("O T P"): say "code, password or pin" and show OTP on screen.
2. Shots play that file in order: give each beat the seconds it covers ("/tmp/w/alert.mp4@0", "@2.5" ...), so nothing jumps back. Leave "end" out: story.py's "send" ends the Reel over footage.
3. story.py, then `python3 tools/qc.py <mp4>` without --clip, then look at the grid. Something on screen must change at least every 3 s. Text cut off, overlapping or unreadable on a phone = rebuild.

ALERT: what changes, where, when, what to do instead. Trains, roads, water, power, banks, food safety, scams, new rules. Two outlets or the official notice. Freshness: first report under 12 h, or the event is in the next 48 h.
  {"alert": {"head": "No locals this Sunday", "stops": ["Dadar", "Kurla", "Mulund"], "shut": [1, 2], "when": "10:30 am|to|3:30 pm", "instead": "Metro or|BEST bus", "at": [3, 7, 12], "send": "Your Sunday plan group", "end": 20}}
  "at" = the seconds at which the line turns red, the time appears and the advice appears: match them to the beats. A beat may also cut to a real photo or official clip for 2-3 s.
  "stops" are 2-6 stations, roads or areas; "shut" = first and last affected. "|" breaks a line. Head says who loses what, in under 6 words.
  Words for the two panels: "labels": ["Never share", "Money gone? Call"] (default "Shut", "Instead"). Scam alerts can use the lure scene (the fake message itself) as an insert after real footage of someone holding a phone, then the alert scene for the steps and the help number:
  {"lure": {"head": "This card can|empty your bank", "art": ["Happy New", "Year 2027!"], "file": "New Year Card.apk", "ask": "It asks you to|install a file", "verdict": "It's an app,|not a card", "at": [4.3, 8.3]}}
CHECK: a clip, photo or message about Mumbai that people are sharing now. Find the first upload and two separate proofs. Not proven = do not post. Use "FALSE", "TRUE" or "OLD CLIP".
  {"check": {"claim": "The sea has vanished!!", "from": 2027, "to": 2023, "place": "Juhu, low tide", "stamp": "OLD CLIP", "at": [6, 12], "send": "Whoever forwarded it", "end": 20}}
  "at" = the seconds at which the year rolls back and the stamp lands. Between them cut to the two proofs (the clip being checked at most 5 s).
  "source": "Post on X, 1 Jan" replaces the label "Forwarded many times" when we cannot show it was forwarded. "at": [99, 99] keeps "Real?" on screen (TRUE / FALSE claims).
  TRUE / FALSE claims: after the real opening, the proof scene as an insert, cards that slide in at their second ("at" = seconds in the finished Reel, shots "/tmp/w/proof.mp4@<beat start>"):
  {"proof": {"cards": [{"at": 3.4, "kind": "phone", "sms": "Salary credited", "label": "Your balance", "value": "₹0", "at2": 5.6}, {"at": 6.7, "kind": "quote", "label": "Check 1", "text": "“exact words”", "who": "Who said it|where, date"}, {"at": 12.8, "kind": "verdict", "claim": "“...”", "stamp": "FALSE", "text": "“...”", "who": "source and its limits"}, {"at": 15.5, "kind": "todo", "head": "Still shows ₹0?", "steps": [["Ask your branch", 15.8], ["Get the answer in writing", 16.7]]}], "send": "...", "end": 17.9}}
  The year roll only fits old clips, right after the clip itself.
BIG STORY: the story Mumbai is talking about today, scored with rule 27a, made with story.md: face or action in frame 0, real footage, both sides, a reason to send it. This is also the comparison for the other two.
GROUP CHAT (parked, do not post): areas argue about something every Mumbaikar knows this week. Tease habits (rent, trains, distance, weather), never religion, caste, language, income or looks. Hinglish. 5-7 short messages, the first one is already a joke, the last one is the twist. Made-up characters: say so in the caption.
  {"gchat": {"title": "Flat hunting in Mumbai", "msgs": [["Bandra", "Sea view. If you lean out.", 0], ["Virar", "Mere yahan pura flat hai!", 3]], "send": "Your flat-hunt friend", "end": 20}}
  Each message's number is its second: match it to the start of that beat.

CAPTION: 3 lines (what happened, what to do, "Send this to ..."), then credits and sources, "AI voice", 3-5 hashtags.
LOG in posts/news-log.txt: "TEST <FORMAT> slot <n>: ..." with the link, or "TEST <FORMAT> slot <n> EMPTY: why".
MEASURE (evening run): for each test Reel now 72 h old or more with no TEST RESULT line, read views, reach, shares, saved, ig_reels_avg_watch_time and reels_skip_rate and add to posts/growth.txt:
  "TEST RESULT <post date> <FORMAT> slot <n>: views, reach, shares, shares/reach %, saves, watch s, watch % of length, skip %". On the same run write "FOLLOWERS <date>: n".
