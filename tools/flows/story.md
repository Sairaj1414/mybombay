# STORY REEL flow (owner rule 20): the page's standard Reel
Why (22 Reels measured 22 Dec 2026): Instagram showed each to ~115 accounts and stopped. Average watch 4-6 s, almost no shares, video or photo alike.
The first 2 s and a reason to share/comment decide whether it goes further.
PICK LIKE THE BIG PAGES (public Reel views of Aamchi Mumbai, Free Press Journal, Mid-Day, Brut India read on 22 Dec 2026, ~65 Reels):
   WINS: "this happens to ME" (bike-taxi crackdown 367K, chemist overcharging complaint 222K); a visible moment on video (coral snake 40K, monkey in a flat 67K, tunnel firecrackers 290K, office-firing CCTV 61K);
         people clash or are called out (comedian vs dancers 375K FPJ / 1.7M Brut, Hayabusa influencer 67K); a live local dispute with a face talking (Mahim Mela 114K, 2,401 sends); new things to see in the city (drones 134K).
   FLOPS on the same pages: AQI/fog (4-10K), leader or panel soundbites (5-10K), plain policy (AC trains 4K), interviews (1K), an accident with no strong clip (5K).
   So score each story 0-2 on: affects the viewer's money/commute/home; something visible happens on video; people will disagree or send it to a friend. Post 4+ first. 0-1 = skip unless it is a safety or travel alert.
   LOOK: the real clip fills the frame from second 0; ONE headline of 6-10 plain words that already tells the story (who did what, where), with 1-2 words highlighted; it stays on screen. Quote people's real words. Name the exact area (Malad West, Ghatkopar).
   CARE: the 290K tunnel clip was later fact-checked. Viral is not verified: our checks stay. Copy ideas, never their clips, captions or audio.
0. BALANCE (rule 21): python3 tools/mix.py -> pick from the topics it lists as missing or low before anything else.
1. FOOTAGE FIRST: python3 tools/xvideos.py "<English|Marathi keywords>" -> download, make a frame grid, note the best seconds. Older official footage of the same
   subject (same pipeline, station, road) is fine if the caption says "File video". Then real place/person photos (Wikimedia). No stock for story Reels.
   Never pass file footage off as today's event. No other page's watermark or news-channel graphics (an official logo such as BMC's is fine, don't crop it).
2. SCRIPT, 4-6 short beats, 12-20 s, spoken English, talk to "you". Every line must be in the sources:
   a) HOOK: the most surprising true fact or number, never a greeting, never "Mumbai news". b) what it means for the viewer. c) the change (before -> now).
   d) what happens next. e) a fair either/or question that people want to answer; it should lead back into the hook.
   Never exaggerate, blame or make a possibility sound certain. Numbers that differ between outlets: "about", range in the caption.
3. python3 tools/story.py spec.json posts/<date>-reel-<slug>.mp4 (copy tools/story-example.json; pip install edge-tts). One shot per ~1 s, strongest shot first.
   "level" only for levels/percentages. Music by story (rule 16).
4. CHECK the .check.jpg grid: text readable, no face covered, shots match the words. Delete it before committing.
5. CAPTION: hook fact in CAPS, the question on line 2, 2-4 facts, "Send this to someone who ...", 🎥/📷 credits with "File" where true, Source, hashtags.
6. LOG with the word STORY and the topic: "POSTED STORY <TOPIC>: ..." (topics: see tools/mix.py). EVERY story gets this edit (owner 2026-12-22: "whatever news but we need edit"). Deaths, accidents, sexual crime, victims, religion/caste: same tool with
   "calm": true, music sad/news, plain factual hook, no shock words, no question, no graphic detail.
   A clip whose own sound is the story (speech, rescue) -> reel.py --audio natural, with the strongest 2 s first.
